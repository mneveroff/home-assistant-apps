# Demo dashboard

[Dashboard YAML](dashboard.yaml) · [Optional Bluetooth sensors](bluetooth.yaml)

The four tabs use built-in Home Assistant cards.
The sample shows four packs with 16 cells each.
The two Seplos readers observe the same stack, so the Unified view takes battery readings from just one primary reader.

| USB | BLE |
| --- | --- |
| ![USB pack gauges, cells and trends](usb.png) | ![Bluetooth pack gauges and cells](bluetooth.png) |

| E-Linter | Unified |
| --- | --- |
| ![Inverter measurements and charts](inverter.png) | ![Home, solar, grid and four packs](unified.png) |

## Setup

1. Set up [Seplos USB](https://github.com/mneveroff/seplos-v3-rs485#installation) and [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local#installation).
2. Run [Bluetooth](https://github.com/mneveroff/seplos-v3-ble#installation) in shadow mode and [add its MQTT sensors](#bluetooth-shadow-sensors).
3. [Copy the demo YAML](https://raw.githubusercontent.com/mneveroff/home-assistant-apps/main/examples/demo/dashboard.yaml) and [install it in a new dashboard](../README.md#install-a-dashboard).
   Check entity IDs against your installation.
   Drop any views for readers you don't use.

If Bluetooth is your only battery reader, use primary mode with a fixed pack count.
Keep the USB view and rename it Bluetooth, then remove the shadow view.
The primary readers use the same entity IDs.
The Unified view works with either primary reader.

## Bluetooth shadow sensors

These sensors work with the Bluetooth shadow dashboard alone or the BLE tab of the demo.

1. [Copy the nine sensor definitions](https://raw.githubusercontent.com/mneveroff/home-assistant-apps/main/examples/demo/bluetooth.yaml).
   Merge the entries under `mqtt` → `sensor` into the existing MQTT sensor list in Home Assistant's YAML configuration.
   Keep one `mqtt:` section.
2. Skip any sensors already present.
   The first five entries are shared with the [Sources example](../README.md#compare-three-readings).
   The remaining four carry pack readings and cell voltages as attributes.
3. Check the configuration and reload the MQTT sensors.
   Check for a fresh value on `sensor.ble_shadow_soc` before opening the dashboard.

The shadow sensors expire after 90 seconds without updates.
The inverter and battery readings are sampled at different times.
Statistics charts fill in as Home Assistant records measurements.
