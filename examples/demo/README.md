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

1. Install [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local#installation) and set up the USB reader as the primary battery source.
   Run Bluetooth in shadow mode for an independent wireless view.
2. For the BLE tab, merge the sensor list from [bluetooth.yaml](bluetooth.yaml) into your MQTT configuration.
   Skip any sensors already present via discovery or the comparison example.
   The first five entries are shared with the comparison example.
   The remaining four carry pack readings and cell voltages as attributes.
   Check your configuration and reload the MQTT sensors.
3. Create a new dashboard and use its raw configuration editor to paste [dashboard.yaml](dashboard.yaml).
   Check entity IDs against your installation.
   Drop any views for readers you don't use.

If Bluetooth is your only battery reader, use primary mode with a fixed pack count.
Keep the USB view and rename it Bluetooth, then remove the shadow view.
The primary readers use the same entity IDs.
The Unified view works with either primary reader.

The shadow sensors expire after 90 seconds without updates.
The inverter and battery readings are sampled at different times.
Statistics charts fill in as Home Assistant records measurements.
