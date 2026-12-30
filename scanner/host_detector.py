import socket


def resolve_target(target: str) -> tuple[str, int]:
    """Resolve a hostname and return (numeric address, address family)."""
    results = socket.getaddrinfo(target, None, type=socket.SOCK_STREAM)
    if not results:
        raise OSError(f"Unable to resolve target: {target}")
    family, _, _, _, sockaddr = results[0]
    return sockaddr[0], family
