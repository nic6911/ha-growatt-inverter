"""Binary sensor platform for the Growatt Inverter integration."""

from __future__ import annotations

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, KIND_BINARY
from .coordinator import GrowattCoordinator
from .entity import GrowattEntity, GrowattPointEntity
from .models import GrowattPoint


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: GrowattCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([GrowattOnlineBinarySensor(coordinator), GrowattFaultBinarySensor(coordinator)])
    coordinator.register_platform("binary_sensor", async_add_entities, _point_binary_sensors)


def _point_binary_sensors(coordinator: GrowattCoordinator, point: GrowattPoint) -> list:
    if point.kind != KIND_BINARY:
        return []
    return [GrowattBinarySensor(coordinator, point)]


class GrowattBinarySensor(GrowattPointEntity, BinarySensorEntity):
    """A read-only boolean point."""

    @property
    def is_on(self) -> bool | None:
        value = self.coordinator.values.get(self.point.key)
        if value is None:
            return None
        return value >= 1


class GrowattOnlineBinarySensor(GrowattEntity, BinarySensorEntity):
    """Whether the inverter answers Modbus polls."""

    _attr_name = "Online"
    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY

    def __init__(self, coordinator: GrowattCoordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.mac}_online"

    @property
    def available(self) -> bool:
        return CoordinatorEntity.available.fget(self)  # type: ignore[attr-defined]

    @property
    def is_on(self) -> bool:
        return self.coordinator.online


class GrowattFaultBinarySensor(GrowattEntity, BinarySensorEntity):
    """Whether the inverter reports an active fault."""

    _attr_name = "Fault"
    _attr_device_class = BinarySensorDeviceClass.PROBLEM

    def __init__(self, coordinator: GrowattCoordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.mac}_fault"

    @property
    def available(self) -> bool:
        return CoordinatorEntity.available.fget(self)  # type: ignore[attr-defined]

    @property
    def is_on(self) -> bool:
        return self.coordinator.fault