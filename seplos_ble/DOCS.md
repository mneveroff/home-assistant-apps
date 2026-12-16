# Seplos V3 Bluetooth

[Step-by-step installation with screenshots](https://github.com/mneveroff/seplos-v3-ble/blob/main/docs/install/README.md)

One local Bluetooth adapter can monitor a stack without a USB cable.
Tested with a four-pack Fogstar Energy Stackable 5.12 kWh installation.
This app uses the host BlueZ service through D-Bus. Remote Bluetooth proxies are unsupported.
Only Modbus read requests are sent to the BMS. There are no battery control entities.

## First run

1. Enable the MQTT integration and start a broker. Install this app and leave automatic start off.
2. Disconnect the phone. Start with a blank name and choose **Open Web UI → Scan nearby devices**. Confirm the master against the Seplos app. FFF0 can match unrelated devices. Use **Copy name**, paste into Configuration, save and restart. You can also scan while configured without clearing the name. Connected stacks may stop advertising. If necessary, enter the exact name manually. It can contain a serial number. Keep it out of screenshots and backups shared with others.
3. Choose **Publishing mode**. For Bluetooth alone, stop any existing USB publisher and its restart hooks, select **primary** and set the physical pack count. To compare with USB, keep **shadow**. Leave the update interval at 15 seconds and the timeout at 90 seconds.
4. Leave external broker settings empty for Supervisor discovery. Only use a trusted local network for unencrypted MQTT.
5. Save, restart and check **Log** for fresh reports. In primary mode, open **Settings → Devices & services → MQTT** and check the stack and each pack. In shadow mode, listen to `seplos_ble_shadow/stack/state` and check `packs_reporting`. Shadow mode creates no devices.

The app holds one BLE connection. Stop it before using the phone app or another Bluetooth diagnostic tool.
Automatic detection learns the first complete pack count per run. A fixed count prevents a missing pack being accepted at startup.
The reader retries a failed connection with increasing delays of 3–30 seconds. A new connection can take additional time for discovery.
A missing block invalidates the entire sample. The global status goes offline after the timeout or on broker reconnect until fresh data arrives.
Monitor both status and the age of stack/state oldest_block_at. Shadow subscribers must use their own timeout if no new messages arrive.

## Take over an existing USB feed

Use one primary publisher per broker. Primary mode writes retained `seplos/#` and Home Assistant discovery topics with the USB reader's device and entity identifiers.
The app does not stop other publishers. Stop the previous publisher and disable any automatic restart or replug hooks before changing to primary.
Use the same MQTT broker, select a fixed pack count, save and restart.
Confirm fresh reports, pack count, availability and existing history before enabling start on boot.
On a new installation, primary creates the stack and pack devices in the MQTT integration.

The stack state includes a nested `bms` object with the master's measured values, recommended currents and masks.
Pack states include cell voltages, temperatures, switch states, alarms and Seplos balancing flags.
These flags cannot establish whether a separate JK balancer is transferring energy.

## Rollback

Stop the Bluetooth app before restarting USB. Restore the USB restart policy and check fresh, complete reports.
Return the Bluetooth app to shadow before starting it again alongside USB.
There is no need to delete devices or history.

## Configuration example

The app needs host D-Bus access to reach the local BlueZ Bluetooth service.
The scan only lists advertised candidates and never changes the saved name.
For example, use a verified Bluetooth name, shadow mode, four packs and the display model **Fogstar Energy 5.12 kWh**.
Read every 15 seconds and mark data unavailable after 90 seconds without a complete sample.
Use at least twice the update interval and at least two seconds per expected pack for the timeout.
Allow at least 32 seconds with automatic detection.

## Dashboard

[Install Battery Stack Card or use the full YAML dashboard](https://github.com/mneveroff/seplos-v3-ble#home-assistant-dashboard).
For shadow mode, [add the Bluetooth MQTT sensors and view](https://github.com/mneveroff/seplos-v3-ble/tree/main/examples#shadow-dashboard).

## MQTT and support

Leave the external host, username and password blank to use Supervisor MQTT.
For a separate broker, enter its host (for example `mqtt.example.org`), port (normally 1883) and credentials for a dedicated MQTT user.
The app uses unencrypted MQTT on a trusted local network.
If no entities appear, check the MQTT integration, broker and app log.
Shadow mode intentionally skips discovery.

Released under the MIT License.
[Report an issue](https://github.com/mneveroff/home-assistant-apps/issues) with the app version and redacted logs.
Remove device names, serial numbers, addresses and credentials before sharing.

[Report hardware compatibility](https://github.com/mneveroff/home-assistant-apps/issues/new?template=seplos-ble.yml) · [Reader and examples](https://github.com/mneveroff/seplos-v3-ble)
