"""Start CampusFlow with Gunicorn using Railway's PORT environment variable.

This launcher reads PORT in Python rather than relying on shell expansion,
so it works both as a Docker CMD and as a Railway custom start command.
"""

import os
import sys


def main() -> None:
    raw_port = os.environ.get("PORT", "5000")
    try:
        port = int(raw_port)
    except (TypeError, ValueError):
        raise SystemExit(f"Invalid PORT value: {raw_port!r}. PORT must be an integer.")

    if not 1 <= port <= 65535:
        raise SystemExit(f"Invalid PORT value: {port}. Expected a port from 1 to 65535.")

    command = [
        "gunicorn",
        "--bind", f"0.0.0.0:{port}",
        "--workers", "2",
        "--threads", "4",
        "--timeout", "120",
        "run:app",
    ]

    # Replace this process with Gunicorn so the server receives signals directly.
    os.execvp(command[0], command)


if __name__ == "__main__":
    main()
