import ipaddress
import socket

from utils.constants import MAX_PORTS_PER_SCAN


def validate_target(target: str) -> str:
    value = target.strip()
    if not value:
        raise ValueError("Enter a hostname or IP address.")
    if any(ch.isspace() for ch in value):
        raise ValueError("The target cannot contain spaces.")
    try:
        ipaddress.ip_address(value)
        return value
    except ValueError:
        try:
            socket.getaddrinfo(value, None)
            return value
        except socket.gaierror as exc:
            raise ValueError("The hostname could not be resolved.") from exc


def validate_ports(start: int, end: int) -> tuple[int, int]:
    if not (1 <= start <= 65535 and 1 <= end <= 65535):
        raise ValueError("Ports must be between 1 and 65535.")
    if start > end:
        raise ValueError("Starting port must not exceed ending port.")
    if end - start + 1 > MAX_PORTS_PER_SCAN:
        raise ValueError(f"A scan can contain at most {MAX_PORTS_PER_SCAN} ports.")
    return start, end


def validate_timeout(timeout: float) -> float:
    if not 0.1 <= timeout <= 5.0:
        raise ValueError("Timeout must be between 0.1 and 5 seconds.")
    return timeout
