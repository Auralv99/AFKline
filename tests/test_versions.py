from AFKline import supported_versions
from AFKline.bot import find_protocol
from AFKline.versions import PROTOCOLS


def test_every_version_has_core_packets():
    for entry in PROTOCOLS.values():
        packets = entry["packets"]
        assert "login_start" in packets["login"]["out"]
        assert "success" in packets["login"]["in"]
        assert "keep_alive" in packets["play"]["in"]
        assert "keep_alive" in packets["play"]["out"]
        assert "teleport_confirm" in packets["play"]["out"]
        if entry["configuration"]:
            assert "login_acknowledged" in packets["login"]["out"]
            assert "finish_configuration" in packets["configuration"]["out"]


def test_find_protocol():
    assert find_protocol("1.20.4")["protocol"] == 765
    assert "1.12.2" in supported_versions()
