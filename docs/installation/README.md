# Installing Home Assistant apps

These screenshots show Home Assistant OS local apps, version 0.1.2.
The app names in the store have since been shortened or clarified.
The first three views come from repeat installs with temporary app slugs.
The last view shows each running app.
Serial numbers are examples and the Bluetooth name is masked.

[Add the repository](../../README.md#installation), then open the app under **Home Assistant Apps**. The screenshots use the [local development build](../../DEVELOPMENT.md#test-a-local-build).
Select any screenshot to enlarge it.

| Step | [USB](../../seplos/DOCS.md) | [Bluetooth](../../seplos_ble/DOCS.md) | [E-Linter](../../elinter/DOCS.md) |
| --- | --- | --- | --- |
| Choose Install | ![USB install](usb-1.png) | ![BLE install](ble-1.png) | ![Logger install](logger-1.png) |
| Wait for Stopped | ![USB installed](usb-2.png) | ![BLE installed](ble-2.png) | ![Logger installed](logger-2.png) |
| Configure and save | ![USB options](usb-3.png) | ![BLE options](ble-3.png) | ![Logger options](logger-3.png) |
| Start and verify | ![USB running](usb-4.png) | ![BLE running](ble-4.png) | ![Logger running](logger-4.png) |

## Check the feed

- **USB** — Select the battery adapter. In this example it is the middle entry, USB Serial (1a86). The other two are Zigbee radios. Auto detects pack addresses on the selected port. Check **Settings → Devices & services → MQTT** for Battery and each reporting pack.
- **Bluetooth** — Disconnect the phone and enter the exact name of the master. In shadow mode listen to `seplos_ble_shadow/stack/state` in MQTT and check `packs_reporting`. Shadow mode deliberately creates no HA devices. Stop the USB publisher before choosing primary.
- **E-Linter** — Check the time zone and [logger routing](../../elinter/DOCS.md). Stop any previous publisher before handover. Wait for both `sunsynk/settings/availability` and `sunsynk/realtime/availability` to show `online`. Check that measurement timestamps advance.

Enable Start on boot and Watchdog for the apps you intend to keep running once the live checks pass.

## Bluetooth scanner in 0.1.3

Start with an empty name for scan-only setup, or use **Open Web UI** while the reader runs.
Select **Scan nearby devices**, verify the name against the manufacturer's app and choose **Copy name**.
Paste into Configuration, save and restart only if you want to change the target.
The scan does not change the saved device. A connected stack may stop advertising.

![Candidate list with an example name](bluetooth-picker.png)
