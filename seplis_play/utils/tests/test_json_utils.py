from datetime import UTC, datetime

import pytest
from pydantic import BaseModel, JsonValue

from seplis_play.utils.json_utils import (
    json_dumps,
    json_loads,
    zstd_json_dumps_bytes,
    zstd_json_loads,
)


class SampleModel(BaseModel):
    name: str
    created_at: datetime


def test_json_dumps_and_loads_round_trip() -> None:
    model = SampleModel(
        name='日本語',
        created_at=datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC),
    )
    dumped = json_dumps({'model': model, 'items': [1, True, None]})
    assert dumped == (
        '{"model":{"name":"日本語","created_at":"2026-01-02T03:04:05Z"},'
        '"items":[1,true,null]}'
    )
    assert json_loads(dumped) == {
        'model': {'name': '日本語', 'created_at': '2026-01-02T03:04:05Z'},
        'items': [1, True, None],
    }
    assert json_loads(dumped.encode('utf-8')) == {
        'model': {'name': '日本語', 'created_at': '2026-01-02T03:04:05Z'},
        'items': [1, True, None],
    }


def test_json_loads_invalid_raises_value_error() -> None:
    with pytest.raises(ValueError):
        json_loads(b'{invalid')


def test_zstd_json_round_trip() -> None:
    payload: JsonValue = {
        'title': 'Tokyo Revengers',
        'streams': [{'language': '日本語'}],
    }
    compressed = zstd_json_dumps_bytes(payload)
    assert isinstance(compressed, bytes)
    assert zstd_json_loads(compressed) == payload
    assert zstd_json_loads(bytearray(compressed)) == payload
    assert zstd_json_loads(memoryview(compressed)) == payload
