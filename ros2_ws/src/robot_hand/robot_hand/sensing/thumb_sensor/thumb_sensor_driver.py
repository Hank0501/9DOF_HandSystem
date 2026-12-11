from robot_hand.sensing.thumb_sensor.sensor_mode_client import SensorModeClient
from robot_hand.sensing.thumb_sensor.sensor_output_receiver import (
    SensorOutputReceiver,
    TransparentData,
)
from typing import Optional


class ThumbSensorDriver:
    def __init__(
        self,
        sensor_mode_host: str = "127.0.0.1",  # sensor  client 的 IP
        sensor_mode_port: int = 6000,
        sensor_mode_timeout_sec: float = 2.0,
        sensor_output_host: str = "0.0.0.0",  # 監聽全部通道
        sensor_output_port: int = 7000,
    ):
        self._mode_client = SensorModeClient(
            host=sensor_mode_host,
            port=sensor_mode_port,
            timeout_sec=sensor_mode_timeout_sec,
        )
        self._receiver = SensorOutputReceiver(
            host=sensor_output_host,
            port=sensor_output_port,
        )

    def start(self):
        """啟動接收 server, 節點初始化時呼叫一次"""
        self._receiver.start()

    def stop(self):
        """節點 shutdown 時呼叫"""
        try:
            self._mode_client.set_standby()
        except Exception:
            pass
        self._receiver.stop()

    def set_mode_idle(self) -> bool:
        try:
            self._mode_client.set_standby()
            return True
        except Exception:
            return False

    def set_mode_transparent(self) -> bool:
        try:
            self._mode_client.set_transparent()
            return True
        except Exception:
            return False

    def get_sensor_data_raw(self) -> Optional[TransparentData]:
        # return self._receiver.get_latest_transparent_filtered()
        return self._receiver.get_latest_transparent_raw()

    def get_sensor_data_filter(self) -> Optional[TransparentData]:
        return self._receiver.get_latest_transparent_filtered()
        # return self._receiver.get_latest_transparent_raw()

    def clear_data(self):
        self._receiver.clear_latest_data()

    def is_connected(self) -> bool:
        return self._receiver.is_connected()
