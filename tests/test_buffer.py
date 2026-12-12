import pytest

from AFKline import buffer
from AFKline.buffer import Reader


@pytest.mark.parametrize("value, encoded", [
    (0, b"\x00"),
    (1, b"\x01"),
    (127, b"\x7f"),
    (128, b"\x80\x01"),
    (25565, b"\xdd\xc7\x01"),
    (2147483647, b"\xff\xff\xff\xff\x07"),
    (-1, b"\xff\xff\xff\xff\x0f"),
])
def test_varint(value, encoded):
    assert buffer.varint(value) == encoded
    assert Reader(encoded).varint() == value


def test_string_round_trip():
    assert Reader(buffer.string("안녕 hello")).string() == "안녕 hello"


def test_reader_rejects_short_data():
    with pytest.raises(ValueError):
        Reader(b"\x05ab").string()
