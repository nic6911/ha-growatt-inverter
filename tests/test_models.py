"""Unit tests for the Growatt payload models."""

from custom_components.auto_growatt.models import parse_topology, parse_values


def test_parse_topology():
    topology = parse_topology(
        '{"version":1,"profile":"sph","model":"SPH 3600","dtc":3502,'
        '"points":[{"key":"battery_soc","name":"Battery SOC","kind":"sensor",'
        '"reg":"input","addr":1014,"words":1,"type":"u16","scale":0,'
        '"signed":false,"min":null,"max":null,"unit":"%","options":null,'
        '"writable":false,"diagnostic":false,"disabled":false,'
        '"device_class":"battery","state_class":"measurement"}]}'
    )
    assert topology.profile == "sph"
    assert topology.dtc == 3502
    point = topology.points["battery_soc"]
    assert point.addr == 1014
    assert point.unit == "%"
    assert point.device_class == "battery"


def test_parse_values():
    values, online = parse_values('{"online":true,"values":{"battery_soc":68}}')
    assert online is True
    assert values["battery_soc"] == 68.0
