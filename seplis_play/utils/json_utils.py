from compression import zstd
from typing import Any

from pydantic import JsonValue
from pydantic_core import from_json, to_json


def json_dumps(obj: Any) -> str:
    return to_json(obj).decode('utf-8')


def json_loads(s: str | bytes | bytearray) -> Any:
    return from_json(s)


def zstd_json_dumps_bytes(value: JsonValue) -> bytes:
    return zstd.compress(to_json(value))


def zstd_json_loads(value: bytes | bytearray | memoryview) -> JsonValue:
    return from_json(zstd.decompress(bytes(value)))
