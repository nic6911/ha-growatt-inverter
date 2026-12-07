"""Time platform for Growatt Battery First / Grid First windows."""

from __future__ import annotations

from datetime import time

from homeassistant.components.time import TimeEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN, KIND_TIME
from .coordinator import GrowattCoordinator
from .entity import GrowattPointEntity
from .models import GrowattPoint


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: GrowattCoordinator = hass.data[DOMAIN][entry.entry_id]
    coordinator.register_platform("time", async_add_entities, _point_times)


def _point_times(coordinator: GrowattCoordinator, point: GrowattPoint) -> list:
    if point.kind != KIND_TIME or not point.writable:
        return []
    return [GrowattTime(coordinator, point)]


def _decode_time(raw: float | None) -> time | None:
    if raw is None:
        return None
    value = int(round(raw))
    hour, minute = value >> 8, value & 0xFF
    if hour > 23 or minute > 59:
        return None
    return time(hour=hour, minute=minute)


def _encode_time(value: time) -> int:
    return (value.hour << 8) | value.minute


class GrowattTime(GrowattPointEntity, TimeEntity):
    """A start/stop register belonging to an atomic time window."""

    @property
    def native_value(self) -> time | None:
        return _decode_time(self.coordinator.values.get(self.point.key))

    async def async_set_value(self, value: time) -> None:
        window = self.point.key.removesuffix("_start").removesuffix("_stop")
        start_key = f"{window}_start"
        stop_key = f"{window}_stop"
        enable_key = f"{window}_enable"
        values = self.coordinator.values
        start = int(round(values.get(start_key, 0) or 0))
        stop = int(round(values.get(stop_key, 0) or 0))
        enable = int(round(values.get(enable_key, 0) or 0))
        if self.point.key == start_key:
            start = _encode_time(value)
        else:
            stop = _encode_time(value)
        await self.coordinator.async_write_window(window, start, stop, enable)
