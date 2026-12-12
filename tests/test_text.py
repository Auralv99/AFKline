import struct

from AFKline import buffer
from AFKline.text import parse_reason


def nbt_string(value):
    data = value.encode()
    return b"\x08" + struct.pack(">H", len(data)) + data


def nbt_compound(**fields):
    body = b""
    for name, value in fields.items():
        data = value.encode()
        key = name.encode()
        body += b"\x08" + struct.pack(">H", len(key)) + key + struct.pack(">H", len(data)) + data
    return b"\x0a" + body + b"\x00"


def test_json_reason():
    payload = buffer.string('{"text":"서버 ","extra":[{"text":"점검 중"}]}')
    assert parse_reason(payload, is_nbt=False) == "서버 점검 중"


def test_plain_string_reason():
    assert parse_reason(buffer.string("그냥 문자열"), is_nbt=False) == "그냥 문자열"


def test_nbt_string_reason():
    assert parse_reason(nbt_string("bye"), is_nbt=True) == "bye"


def test_nbt_compound_reason():
    assert parse_reason(nbt_compound(text="밴 되었습니다"), is_nbt=True) == "밴 되었습니다"


def test_broken_reason_does_not_raise():
    assert parse_reason(b"\xff\xff", is_nbt=True)
