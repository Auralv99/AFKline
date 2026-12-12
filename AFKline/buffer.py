import struct


def varint(value):
    value &= 0xFFFFFFFF
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def string(value):
    data = value.encode("utf-8")
    return varint(len(data)) + data


def boolean(value):
    return b"\x01" if value else b"\x00"


def u8(value):
    return struct.pack(">B", value)


def i8(value):
    return struct.pack(">b", value)


def u16(value):
    return struct.pack(">H", value)


class Reader:
    __slots__ = ("data", "pos")

    def __init__(self, data):
        self.data = data
        self.pos = 0

    def read(self, size):
        if self.pos + size > len(self.data):
            raise ValueError("패킷이 예상보다 짧습니다")
        chunk = self.data[self.pos:self.pos + size]
        self.pos += size
        return chunk

    def skip(self, size):
        self.read(size)

    def rest(self):
        chunk = self.data[self.pos:]
        self.pos = len(self.data)
        return chunk

    def varint(self):
        result = 0
        for shift in range(0, 35, 7):
            byte = self.read(1)[0]
            result |= (byte & 0x7F) << shift
            if not byte & 0x80:
                return result - (1 << 32) if result & (1 << 31) else result
        raise ValueError("VarInt가 너무 깁니다")

    def string(self):
        return self.read(self.varint()).decode("utf-8")

    def unpack(self, fmt):
        size = struct.calcsize(fmt)
        return struct.unpack(fmt, self.read(size))[0]
