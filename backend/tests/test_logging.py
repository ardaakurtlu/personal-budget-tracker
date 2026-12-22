import json
import logging
import sys

from app.logging_config import JsonFormatter


def format_line(name, message, args, exc_info=None) -> str:
    record = logging.LogRecord(name, logging.INFO, __file__, 1, message, args, exc_info)
    return JsonFormatter().format(record)


def test_access_log_has_method_path_and_status() -> None:
    args = ("127.0.0.1:5000", "GET", "/healthz", "1.1", 200)

    entry = json.loads(format_line("uvicorn.access", '%s - "%s %s HTTP/%s" %d', args))

    assert (entry["method"], entry["path"], entry["status"]) == ("GET", "/healthz", 200)


def test_stack_trace_stays_on_one_line() -> None:
    try:
        raise ValueError("boom")
    except ValueError:
        line = format_line("app", "failed", (), sys.exc_info())

    assert "\n" not in line
    assert "ValueError: boom" in json.loads(line)["exception"]