import asyncio
import zlib

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

try:
    from cryptography.hazmat.decrepit.ciphers.modes import CFB8
except ImportError:
    from cryptography.hazmat.primitives.ciphers.modes import CFB8

from . import buffer
from .buffer import Reader


class Connection:
    __slots__ = ("reader", "writer", "threshold", "_encryptor", "_decryptor")

    def __init__(self, reader, writer):
        self.reader = reader
        self.writer = writer
        self.threshold = -1
        self._encryptor = None
        self._decryptor = None

    @classmethod
    async def open(cls, host, port, timeout=10):
        reader, writer = await asyncio.wait_for(asyncio.open_connection(host, port), timeout)
        return cls(reader, writer)

    async def _read_varint(self):
        result = 0
        for shift in range(0, 35, 7):
            data = await self.reader.readexactly(1)
            if self._decryptor:
                data = self._decryptor.update(data)
            byte = data[0]
            result |= (byte & 0x7F) << shift
            if not byte & 0x80:
                return result
        raise ValueError("VarInt가 너무 깁니다")

    async def read_packet(self, wanted):
        length = await self._read_varint()
        encrypted = await self.reader.readexactly(length)
        if self._decryptor:
            encrypted = self._decryptor.update(encrypted)
        data = Reader(encrypted)

        if self.threshold >= 0:
            uncompressed_size = data.varint()
            if uncompressed_size:
                compressed = data.rest()
                head = zlib.decompressobj().decompress(compressed, 5)
                packet_id = Reader(head).varint()
                if packet_id not in wanted:
                    return packet_id, None
                data = Reader(zlib.decompress(compressed))

        packet_id = data.varint()
        if packet_id not in wanted:
            return packet_id, None
        return packet_id, data.rest()

    async def send(self, packet_id, payload=b""):
        body = buffer.varint(packet_id) + payload

        if self.threshold >= 0:
            if len(body) >= self.threshold:
                body = buffer.varint(len(body)) + zlib.compress(body)
            else:
                body = buffer.varint(0) + body

        framed = buffer.varint(len(body)) + body
        if self._encryptor:
            framed = self._encryptor.update(framed)
        self.writer.write(framed)
        await self.writer.drain()

    def enable_encryption(self, key):
        cipher = Cipher(algorithms.AES(key), CFB8(key))
        self._encryptor = cipher.encryptor()
        self._decryptor = cipher.decryptor()

    def close(self):
        self.writer.close()
