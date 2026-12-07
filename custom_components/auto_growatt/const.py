"""Constants for the Growatt Inverter integration."""

from __future__ import annotations

DOMAIN = "auto_growatt"
DEFAULT_PORT = 6053
ENTRY_NAME = "Growatt Inverter"

CONF_PASSWORD = "password"
CONF_NOISE_PSK = "noise_psk"

TEXT_TOPOLOGY = "topology"
TEXT_VALUES = "values"
TEXT_STATUS = "status"

TEXT_SENSOR_SUFFIXES: dict[str, str] = {
    TEXT_TOPOLOGY: "_topology",
    TEXT_VALUES: "_values",
    TEXT_STATUS: "_status",
}

# User services exposed by the auto_growatt ESPHome component.
SERVICE_WRITE_POINT = "growatt_write_point"
SERVICE_WRITE_WINDOW = "growatt_write_window"
SERVICE_COMMISSION = "growatt_commission"
SERVICE_REQUEST_TOPOLOGY = "growatt_request_topology"
SERVICE_DUMP_REGISTERS = "growatt_dump_registers"

MANUFACTURER = "Growatt"

KIND_SENSOR = "sensor"
KIND_BINARY = "binary"
KIND_NUMBER = "number"
KIND_SELECT = "select"
KIND_SWITCH = "switch"
KIND_TIME = "time"
KIND_BUTTON = "button"
