# Growatt Inverter for Home Assistant

Local Home Assistant integration for Growatt RS485 inverters through the
**[ESP32 Modbus Module](https://github.com/nic6911/ESP32_Modbus_Module)** and the
`auto_growatt` ESPHome component.

No cloud, no ShineServer, no Modbus port on the Home Assistant host.

**For wiring look here:** [Wiring Growatt to Modbus](https://github.com/nic6911/ESP32_Modbus_Module/blob/main/docs/growatt-connection-guide.md)

[![Open in Marketplace](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=nic6911&repository=ha-growatt-inverter&category=integration)

> **Status:** `0.1.0-beta.2`. The SPH3600 (SPH 3000-6000TL BL-UP) path is the
> first hardware validation target. Other Growatt profiles are included as beta.

## Supported

- Growatt SPH 3000-6000TL BL / BL-UP
- Growatt SPH 4000-10000TL3 BH-UP
- SPA variants using the SPH-family register map
- Profile auto-detection from the Growatt DTC

## Install

1. Flash the ESP32 module with
   [growatt_sph_auto.yaml](https://github.com/nic6911/ESP32_Modbus_Module/blob/main/esphome_example_code/rev2/growatt_sph_auto.yaml).
2. Wire it using the
   [Growatt connection guide](https://github.com/nic6911/ESP32_Modbus_Module/blob/main/docs/growatt-connection-guide.md).
3. Install this integration:
   - HACS -> Custom repositories -> `https://github.com/nic6911/ha-growatt-inverter`
     -> category **Integration**
   - Or copy `custom_components/auto_growatt` to `config/custom_components/`.
4. Restart Home Assistant.
5. Add **Growatt Inverter**; the ESPHome device is normally discovered
   automatically.

## Entities

The integration creates entities from the firmware topology:

- PV voltage, current and power
- Grid voltage, current, frequency and import/export power
- Battery SOC, voltage, current, charge/discharge power and temperature
- Load/EPS power
- Energy today/total counters
- Inverter status, mode, temperature, fault words
- Diagnostic Modbus counters
- Writable controls: priority mode, AC charge, rates, SOC limits, export limit,
  Battery First / Grid First windows

Time windows are written atomically as `[start, stop, enable]`; a rejected or
reverted write is reported.

## Requirements

- ESPHome 2026.10 or newer
- `auto_growatt` 0.1.0-beta.1 or newer
- Home Assistant 2026.11 or newer
- The ESPHome integration must be available (it is a dependency)

## Notes

- The inverter RS485 setting must be **VPP** on SPH models.
- Use `485-1` if `485-2` is occupied by the battery BMS.
- Do not run another Modbus master on the same bus.
- SPF off-grid is not supported by this RS485 path.
- The register maps are based on Growatt protocol documents and the public
  reference integrations; always verify controls on the actual inverter.

## License

MIT
