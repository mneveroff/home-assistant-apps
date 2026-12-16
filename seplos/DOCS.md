# Seplos V3 USB (RS485)

[Step-by-step installation with screenshots](https://github.com/mneveroff/seplos-v3-rs485/blob/main/docs/install/README.md)

A USB-to-RS485 cable was supplied with the four Fogstar packs used for testing.
One spare RS485 link port was enough to read the whole stack.
See the [hardware and compatibility guide](https://github.com/mneveroff/seplos-v3-rs485#hardware) before connecting a cable.

## First run

1. Select the serial adapter connected to the battery stack, preferably by its stable by-id path.
   The selector lists serial devices, including adapters used for other purposes.
   Compare the list before and after plugging in the battery USB cable. CH340 and 1a86 identify a common adapter family. They cannot identify the attached equipment.
   If the adapter names are cut off, rotate your phone or compare the full paths on a wider screen.
   Leave any Zigbee, Z-Wave or inverter adapters alone.
2. Choose **auto** to discover reporting addresses or a count from 1 to 16 to expect consecutive addresses starting at 1.
   The model name is a display label.
3. Keep the default 10-second update interval and 60-second stale timeout initially.
   Leave the external broker host blank for Supervisor MQTT.
4. Start the app and check the logs for a connection and the detected addresses.
   Under **Settings → Devices & services → MQTT**, look for **Battery** and **Battery pack N**.

The reader only opens the selected port and never transmits.
Discovery requires fresh, checksum-valid reports for all three blocks from each pack.
A silent bus cannot be discovered.
Auto starts over on restart, so compare the reporting count with the physical stack.
A fixed count makes absent packs visible even at startup.
Use one reader per adapter and one Seplos stack per broker.

## Monitoring

Check [the reporting count, availability and UTC block timestamps](https://github.com/mneveroff/seplos-v3-rs485/blob/main/docs/reader.md#monitoring-the-feed) using MQTT or Home Assistant.
The optional timestamp entities are disabled by default.
Set the expected count in your monitoring system, including when automatic discovery is enabled.

## Configuration example

Use the selected USB serial path for **Battery USB adapter**, **4** for **Number of battery packs** and **Fogstar Energy 5.12 kWh** as the display model.
The update interval controls publication frequency in seconds.
For example, publish every 10 seconds and mark a pack unavailable after 60 seconds without fresh reports.
Keep the timeout longer than the update interval.

## Dashboard

[Install Battery Stack Card or use the full YAML dashboard](https://github.com/mneveroff/seplos-v3-rs485#home-assistant-dashboard).

## MQTT and support

Leave the external host, username and password blank to use Supervisor MQTT.
For a separate broker, enter its host (for example `mqtt.example.org`), port (normally 1883) and credentials for a dedicated MQTT user.
The app uses unencrypted MQTT on a trusted local network.
If no entities appear, check the MQTT integration, broker and app log.

Released under the MIT License.
[Report an issue](https://github.com/mneveroff/home-assistant-apps/issues) with the app version and redacted logs.
Remove device names, serial numbers, addresses and credentials before sharing.

[Report hardware compatibility](https://github.com/mneveroff/home-assistant-apps/issues/new?template=seplos-usb.yml) · [Reader and examples](https://github.com/mneveroff/seplos-v3-rs485)
