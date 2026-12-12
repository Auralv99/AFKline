import json
import re
import urllib.request
from pathlib import Path
from pprint import pformat

BASE = "https://raw.githubusercontent.com/PrismarineJS/minecraft-data/master/data/"
OLDEST = (1, 12, 2)
OUTPUT = Path(__file__).resolve().parent.parent / "AFKline" / "versions.py"

NEEDED = {
    "login": {
        "in": ["disconnect", "encryption_begin", "success", "compress",
               "login_plugin_request", "cookie_request"],
        "out": ["login_start", "login_plugin_response", "login_acknowledged",
                "cookie_response"],
    },
    "configuration": {
        "in": ["disconnect", "finish_configuration", "keep_alive", "ping",
               "select_known_packs", "add_resource_pack", "cookie_request",
               "code_of_conduct"],
        "out": ["finish_configuration", "keep_alive", "pong", "select_known_packs",
                "settings", "resource_pack_receive", "cookie_response",
                "accept_code_of_conduct"],
    },
    "play": {
        "in": ["login", "kick_disconnect", "keep_alive", "ping", "position",
               "start_configuration", "add_resource_pack", "resource_pack_send",
               "cookie_request"],
        "out": ["keep_alive", "pong", "teleport_confirm", "configuration_acknowledged",
                "settings", "resource_pack_receive", "player_loaded", "cookie_response"],
    },
}

FIXED_SIZES = {"f64": 8, "f32": 4, "i8": 1, "u8": 1, "i32": 4, "u32": 4}
PRIMITIVES = {"string", "varint", "bool", "UUID", *FIXED_SIZES}


def fetch_json(path):
    with urllib.request.urlopen(BASE + path) as response:
        return json.load(response)


def release_versions(data_paths):
    versions = []
    for name, paths in data_paths.items():
        if "protocol" not in paths or not re.fullmatch(r"\d+(\.\d+)+", name):
            continue
        if tuple(int(n) for n in name.split(".")) >= OLDEST:
            versions.append(name)
    return versions


class Protocol:
    def __init__(self, raw):
        self.raw = raw

    def has_state(self, state):
        return state in self.raw

    def _switch(self, state, direction):
        packet = self.raw[state][direction]["types"]["packet"][1]
        mappings = packet[0]["type"][1]["mappings"]
        fields = packet[1]["type"][1]["fields"]
        return mappings, fields

    def ids(self, state, direction):
        mappings, _ = self._switch(state, direction)
        return {name: int(hex_id, 16) for hex_id, name in mappings.items()}

    def resolve(self, state, direction, type_name):
        local = self.raw[state][direction]["types"]
        if type_name in local:
            return local[type_name]
        return self.raw["types"].get(type_name)

    def fields(self, state, direction, packet_name):
        _, switch_fields = self._switch(state, direction)
        type_name = switch_fields.get(packet_name)
        if type_name is None:
            return None
        return self.resolve(state, direction, type_name)[1]


def base_type(protocol, state, direction, type_def):
    while True:
        if isinstance(type_def, list) and type_def[0] in ("mapper", "bitflags"):
            type_def = type_def[1]["type"]
        elif type_def in PRIMITIVES:
            return type_def
        elif isinstance(type_def, str):
            resolved = protocol.resolve(state, direction, type_def)
            if resolved is None or resolved == "native":
                return type_def
            type_def = resolved
        else:
            return type_def


def login_start_layout(protocol):
    layout = []
    for field in protocol.fields("login", "toServer", "login_start"):
        kind = field["type"]
        if kind == "string":
            layout.append("username")
        elif kind == "UUID":
            layout.append("uuid")
        elif isinstance(kind, list) and kind[0] == "option":
            layout.append("absent")
        else:
            raise ValueError(f"login_start에 모르는 필드: {field}")
    return layout


def settings_layout(protocol, state):
    fields = protocol.fields(state, "toServer", "settings")
    return [[f["name"], base_type(protocol, state, "toServer", f["type"])] for f in fields]


def teleport_offset(protocol):
    fields = protocol.fields("play", "toClient", "position")
    offset = 0
    for field in fields:
        if field["name"] == "teleportId":
            return offset
        kind = base_type(protocol, "play", "toClient", field["type"])
        if kind not in FIXED_SIZES:
            raise ValueError(f"teleportId 앞에 가변 길이 필드가 있음: {field}")
        offset += FIXED_SIZES[kind]
    return None


def build(protocol, protocol_number):
    config_state = "configuration" if protocol.has_state("configuration") else "play"
    entry = {
        "protocol": protocol_number,
        "configuration": protocol.has_state("configuration"),
        "login_start": login_start_layout(protocol),
        "settings": settings_layout(protocol, config_state),
        "teleport_offset": teleport_offset(protocol),
        "nbt_reason": protocol.fields("play", "toClient", "kick_disconnect")[0]["type"] != "string",
        "pack_uuid": any(f["name"] == "uuid" for f in
                         protocol.fields(config_state, "toServer", "resource_pack_receive")),
        "packets": {},
    }
    for state, directions in NEEDED.items():
        if not protocol.has_state(state):
            continue
        entry["packets"][state] = {}
        for direction, names in directions.items():
            ids = protocol.ids(state, "toClient" if direction == "in" else "toServer")
            entry["packets"][state][direction] = {n: ids[n] for n in names if n in ids}
    return entry


def main():
    data_paths = fetch_json("dataPaths.json")["pc"]
    by_protocol = {}

    for name in release_versions(data_paths):
        paths = data_paths[name]
        number = fetch_json(paths["version"] + "/version.json")["version"]
        protocol = Protocol(fetch_json(paths["protocol"] + "/protocol.json"))
        entry = build(protocol, number)

        if number in by_protocol:
            by_protocol[number]["names"].append(name)
        else:
            by_protocol[number] = {"names": [name], **entry}
        print(f"{name:>8}  protocol {number}")

    lines = [
        "",
        "PROTOCOLS = {",
    ]
    for number, entry in by_protocol.items():
        lines.append(f"    {number}: {{")
        for key, value in entry.items():
            if key == "packets":
                lines.append('        "packets": {')
                for state, directions in value.items():
                    lines.append(f'            "{state}": {{')
                    for direction, ids in directions.items():
                        lines.append(f'                "{direction}": {json.dumps(ids)},')
                    lines.append("            },")
                lines.append("        },")
            else:
                lines.append(f'        "{key}": {json.dumps(value)},')
        lines.append("    },")
    lines.append("}")

    text = "\n".join(lines) + "\n"
    text = text.replace(": true", ": True").replace(": false", ": False").replace(": null", ": None")
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"\n{len(by_protocol)}개 프로토콜 → {OUTPUT}")


if __name__ == "__main__":
    main()
