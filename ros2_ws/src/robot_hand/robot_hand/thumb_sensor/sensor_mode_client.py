import socket


class SensorMode:
    STANDBY = "0"
    MARKER = "1"
    TRANSPARENT = "2"
    FUSION = "3"


class SensorModeClient:
    def __init__(
        self,
        host: str = "127.0.0.1",
        port: int = 6000,
        timeout_sec: float = 2.0,
    ):
        self.host = host
        self.port = port
        self.timeout_sec = timeout_sec

    def send_mode(self, mode: str) -> str:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(self.timeout_sec)

            s.connect((self.host, self.port))

            s.sendall((mode + "\n").encode("utf-8"))

            try:
                response = s.recv(1024).decode("utf-8", errors="ignore").strip()
            except socket.timeout:
                response = ""

        return response

    def set_standby(self):
        return self.send_mode(SensorMode.STANDBY)

    def set_marker(self):
        return self.send_mode(SensorMode.MARKER)

    def set_transparent(self):
        return self.send_mode(SensorMode.TRANSPARENT)

    def set_fusion(self):
        return self.send_mode(SensorMode.FUSION)
