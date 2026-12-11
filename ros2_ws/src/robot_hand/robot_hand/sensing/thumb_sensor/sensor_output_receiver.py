#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math
import socket
import struct
import threading
import time
from dataclasses import dataclass
from typing import Optional, List


STRUCT_FORMAT = "<10f"
PACKET_SIZE = struct.calcsize(STRUCT_FORMAT)

SYSTEM_MODE_MAP = {
    0: "unknown",
    1: "marker",
    2: "transparent",
    3: "fusion",
}


@dataclass
class SensorPacket:
    system_mode: Optional[str]
    normal_force: Optional[float]
    marker_tracking_status: Optional[bool]
    transparent_tracking_status: Optional[bool]
    bottom_edge_center: Optional[List[float]]
    rotation_angle: Optional[float]
    contact_area: Optional[float]
    contact_centroid: Optional[List[float]]
    timestamp: float


@dataclass
class MarkerData:
    tracking_status: bool
    normal_force: Optional[float]
    timestamp: float


@dataclass
class TransparentData:
    tracking_status: bool
    bottom_edge_center: Optional[List[float]]
    rotation_angle: Optional[float]
    contact_area: Optional[float]
    contact_centroid: Optional[List[float]]
    timestamp: float


class SensorOutputReceiver:
    """
    接收 PC 回傳的 sensor output。

    設計原則：
    1. raw data 永遠更新，用於 debug。
    2. filtered data 只在資料有效時更新。
    3. filtered data 會過濾極端跳動值，避免單筆異常影響上層控制。
    4. 不在這裡決定 Action success / fail；這裡只提供乾淨的底層資料。
    """

    def __init__(
        self,
        host: str = "0.0.0.0",
        port: int = 7000,
        max_force_jump: float = 5.0,  # N，單次力量跳動超過此值就不更新 filtered force
        max_xy_jump: float = 5.0,  # mm，單次座標跳動超過此值就不更新 filtered pose
        max_angle_jump: float = 10.0,  # deg，單次角度跳動超過此值就不更新 filtered pose
    ):
        self.host = host
        self.port = port

        self.max_force_jump = max_force_jump
        self.max_xy_jump = max_xy_jump
        self.max_angle_jump = max_angle_jump

        self._server_socket = None
        self._thread = None
        self._stop_event = threading.Event()
        self._lock = threading.Lock()

        self._connected = False

        self._latest_packet: Optional[SensorPacket] = None

        self._latest_marker_raw: Optional[MarkerData] = None
        self._latest_marker_filtered: Optional[MarkerData] = None

        self._latest_transparent_raw: Optional[TransparentData] = None
        self._latest_transparent_filtered: Optional[TransparentData] = None

    # =========================================================
    # Public API
    # =========================================================
    def start(self):
        if self._thread is not None and self._thread.is_alive():
            return

        self._stop_event.clear()
        self._thread = threading.Thread(target=self._server_loop, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop_event.set()

        try:
            if self._server_socket is not None:
                self._server_socket.close()
        except Exception:
            pass

        self._server_socket = None

    def is_connected(self) -> bool:
        with self._lock:
            return self._connected

    def get_latest_packet(self) -> Optional[SensorPacket]:
        with self._lock:
            return self._latest_packet

    def clear_latest_data(self):
        """
        Clear all cached sensor data.

        用途：
        1. 新任務開始前清除上一筆資料。
        2. 避免 ROS2 flow 或 tf2 使用到上一個動作留下的 force / pose。
        3. 不會停止 TCP server，也不會斷線，只清除 latest data。
        """
        with self._lock:
            self._latest_packet = None

            self._latest_marker_raw = None
            self._latest_marker_filtered = None

            self._latest_transparent_raw = None
            self._latest_transparent_filtered = None

    def get_latest_marker_raw(self) -> Optional[MarkerData]:
        with self._lock:
            return self._latest_marker_raw

    def get_latest_marker_filtered(self) -> Optional[MarkerData]:
        with self._lock:
            return self._latest_marker_filtered

    def get_latest_transparent_raw(self) -> Optional[TransparentData]:
        with self._lock:
            return self._latest_transparent_raw

    def get_latest_transparent_filtered(self) -> Optional[TransparentData]:
        with self._lock:
            return self._latest_transparent_filtered

    def get_latest_force(self) -> Optional[float]:
        marker = self.get_latest_marker_filtered()
        if marker is None:
            return None
        return marker.normal_force

    def get_latest_pose(self) -> Optional[TransparentData]:
        return self.get_latest_transparent_filtered()

    # =========================================================
    # Decode
    # =========================================================
    @staticmethod
    def _nan_to_none(x: float):
        return None if math.isnan(x) else float(x)

    @staticmethod
    def _decode_mode(x: float):
        if math.isnan(x):
            return None
        return SYSTEM_MODE_MAP.get(int(round(x)), f"unknown({x})")

    @staticmethod
    def _decode_status(x: float):
        if math.isnan(x):
            return None
        return bool(int(round(x)))

    @staticmethod
    def _decode_point(x: float, y: float):
        if math.isnan(x) or math.isnan(y):
            return None
        return [float(x), float(y)]

    def decode_packet(self, raw: bytes) -> SensorPacket:
        if len(raw) != PACKET_SIZE:
            raise ValueError(
                f"Sensor output packet must be {PACKET_SIZE} bytes, got {len(raw)}"
            )

        values = struct.unpack(STRUCT_FORMAT, raw)

        (
            system_mode_raw,
            normal_force_raw,
            marker_tracking_status_raw,
            transparent_tracking_status_raw,
            bottom_x_raw,
            bottom_y_raw,
            rotation_angle_raw,
            contact_area_raw,
            centroid_x_raw,
            centroid_y_raw,
        ) = values

        return SensorPacket(
            system_mode=self._decode_mode(system_mode_raw),
            normal_force=self._nan_to_none(normal_force_raw),
            marker_tracking_status=self._decode_status(marker_tracking_status_raw),
            transparent_tracking_status=self._decode_status(
                transparent_tracking_status_raw
            ),
            bottom_edge_center=self._decode_point(bottom_x_raw, bottom_y_raw),
            rotation_angle=self._nan_to_none(rotation_angle_raw),
            contact_area=self._nan_to_none(contact_area_raw),
            contact_centroid=self._decode_point(centroid_x_raw, centroid_y_raw),
            timestamp=time.time(),
        )

    # =========================================================
    # Filter update
    # =========================================================
    def _update_marker(self, packet: SensorPacket):
        status = packet.marker_tracking_status

        if status is None:
            return

        raw = MarkerData(
            tracking_status=status,
            normal_force=packet.normal_force,
            timestamp=packet.timestamp,
        )

        self._latest_marker_raw = raw

        # 過濾規則：
        # 1. tracking_status 必須為 True，才允許更新 filtered。
        # 2. normal_force 不可為 None。
        # 3. 如果已經有上一筆 filtered force，
        #    且新 force 與上一筆差距超過 max_force_jump，
        #    視為極端跳動值，不更新 filtered。
        if not raw.tracking_status:
            return

        if raw.normal_force is None:
            return

        if self._latest_marker_filtered is not None:
            prev_force = self._latest_marker_filtered.normal_force
            if prev_force is not None:
                if abs(raw.normal_force - prev_force) > self.max_force_jump:
                    return

        self._latest_marker_filtered = raw

    def _update_transparent(self, packet: SensorPacket):
        status = packet.transparent_tracking_status

        if status is None:
            return

        raw = TransparentData(
            tracking_status=status,
            bottom_edge_center=packet.bottom_edge_center,
            rotation_angle=packet.rotation_angle,
            contact_area=packet.contact_area,
            contact_centroid=packet.contact_centroid,
            timestamp=packet.timestamp,
        )

        self._latest_transparent_raw = raw

        # 過濾規則：
        # 1. tracking_status 必須為 True，才允許更新 filtered。
        # 2. bottom_edge_center 和 rotation_angle 必須有效。
        # 3. 如果已有上一筆 filtered pose，
        #    x/y 跳動超過 max_xy_jump，或 angle 跳動超過 max_angle_jump，
        #    視為極端跳動值，不更新 filtered。
        if not raw.tracking_status:
            return

        if raw.bottom_edge_center is None:
            return

        if raw.rotation_angle is None:
            return

        if self._latest_transparent_filtered is not None:
            prev = self._latest_transparent_filtered

            if prev.bottom_edge_center is not None:
                dx = abs(raw.bottom_edge_center[0] - prev.bottom_edge_center[0])
                dy = abs(raw.bottom_edge_center[1] - prev.bottom_edge_center[1])

                if dx > self.max_xy_jump or dy > self.max_xy_jump:
                    return

            if prev.rotation_angle is not None:
                da = abs(raw.rotation_angle - prev.rotation_angle)

                if da > self.max_angle_jump:
                    return

        self._latest_transparent_filtered = raw

    def _update_data(self, packet: SensorPacket):
        with self._lock:
            self._latest_packet = packet

            self._update_marker(packet)
            self._update_transparent(packet)

    # =========================================================
    # TCP server
    # =========================================================
    def _recv_exact(self, conn: socket.socket, size: int) -> Optional[bytes]:
        data = b""

        while len(data) < size and not self._stop_event.is_set():
            chunk = conn.recv(size - len(data))
            if not chunk:
                return None
            data += chunk

        if len(data) != size:
            return None

        return data

    def _server_loop(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            self._server_socket = server
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((self.host, self.port))
            server.listen(5)

            print(f"[SensorOutputReceiver] listening on {self.host}:{self.port}")

            while not self._stop_event.is_set():
                try:
                    conn, addr = server.accept()
                except OSError:
                    break

                print(f"[SensorOutputReceiver] connected from {addr}")

                with self._lock:
                    self._connected = True

                try:
                    self._handle_client(conn)
                finally:
                    with self._lock:
                        self._connected = False

                    try:
                        conn.close()
                    except Exception:
                        pass

                    print(f"[SensorOutputReceiver] disconnected from {addr}")

    def _handle_client(self, conn: socket.socket):
        while not self._stop_event.is_set():
            raw = self._recv_exact(conn, PACKET_SIZE)

            if raw is None:
                break

            try:
                packet = self.decode_packet(raw)
            except Exception as e:
                print(f"[SensorOutputReceiver] decode error: {e}")
                continue

            self._update_data(packet)
