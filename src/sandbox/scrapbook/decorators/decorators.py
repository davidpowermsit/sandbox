"""Class work on decorators."""

from collections.abc import Callable
from typing import Any

SERVICE_PORTS = {
    "ftp": 21,
    "ssh": 22,
    "telnet": 23,
    "smtp": 25,
    "dns": 53,
    "http": 80,
    "pop3": 110,
    "imap": 143,
    "https": 443,
    "smb": 445,
    "mysql": 3306,
    "rdp": 3389,
}


def probe_config(
    ports: dict[str, int],
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:  # layer 1: receives the setting
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:  # layer 2: receives the function
        def wrapper(*args: Any, **kwargs: Any) -> Any:  # layer 3: runs on every call
            service = func.__name__.split("__")[0].lower()
            kwargs["port"] = ports[service]  # uses `ports` from layer 1 (closure)
            return func(*args, **kwargs)

        return wrapper

    return decorator


@probe_config(SERVICE_PORTS)  # parentheses -> 3 layers
def pop3__probe(port: int) -> None:
    print(f"probing pop3 on port {port}")


# A different table, e.g. a test lab where services run on non-standard ports
LAB_PORTS = {"ssh": 2222, "http": 8080}


@probe_config(LAB_PORTS)
def ssh__probe(port: int) -> None:
    print(f"probing ssh on port {port}")


def main() -> None:
    pop3__probe()  # probing pop3 on port 110
    ssh__probe()  # probing ssh on port 2222


if __name__ == "__main__":
    main()
