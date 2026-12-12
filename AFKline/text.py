import json

from .buffer import Reader


def read_nbt(reader):
    tag = reader.unpack(">b")
    return _read_tag(reader, tag)


def _read_tag(reader, tag):
    if tag == 0:
        return None
    if tag == 1:
        return reader.unpack(">b")
    if tag == 2:
        return reader.unpack(">h")
    if tag == 3:
        return reader.unpack(">i")
    if tag == 4:
        return reader.unpack(">q")
    if tag == 5:
        return reader.unpack(">f")
    if tag == 6:
        return reader.unpack(">d")
    if tag == 7:
        return reader.read(reader.unpack(">i"))
    if tag == 8:
        return reader.read(reader.unpack(">H")).decode("utf-8", errors="replace")
    if tag == 9:
        item_tag = reader.unpack(">b")
        return [_read_tag(reader, item_tag) for _ in range(reader.unpack(">i"))]
    if tag == 10:
        result = {}
        while True:
            child = reader.unpack(">b")
            if child == 0:
                return result
            name = reader.read(reader.unpack(">H")).decode("utf-8", errors="replace")
            result[name] = _read_tag(reader, child)
    if tag == 11:
        return [reader.unpack(">i") for _ in range(reader.unpack(">i"))]
    if tag == 12:
        return [reader.unpack(">q") for _ in range(reader.unpack(">i"))]
    raise ValueError(f"알 수 없는 NBT 태그: {tag}")


def to_text(component):
    if isinstance(component, str):
        return component
    if isinstance(component, list):
        return "".join(to_text(part) for part in component)
    if isinstance(component, dict):
        text = component.get("text", "") or component.get("", "")
        if not text and "translate" in component:
            text = component["translate"]
        return to_text(text) + to_text(component.get("extra", []))
    return ""


def parse_reason(payload, is_nbt):
    try:
        reader = Reader(payload)
        if is_nbt:
            return to_text(read_nbt(reader))
        raw = reader.string()
        try:
            return to_text(json.loads(raw))
        except ValueError:
            return raw
    except Exception:
        return "(사유를 읽지 못함)"
