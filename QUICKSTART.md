# Growatt Inverter quick start

1. Flash the ESP32 module with `growatt_sph_auto.yaml` (Rev2: GPIO3, Rev1: GPIO10).
2. Wire Growatt `485-1`/`485-2`: pin 1 B, pin 2 GND, pin 5 A; module pins 3 B, 1/2 GND, 6 A.
3. Set the inverter RS485 menu to **VPP**, address 1, 9600 8N1.
4. Power the module with USB-C.
5. Install this integration and let Home Assistant discover the ESPHome device.
6. Check that the detected profile is `sph` and the DTC is `3502` for an SPH3600.
7. Run **Dump registers** if values are missing; include the log in a report.
