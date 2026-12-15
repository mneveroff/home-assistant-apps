# E-Linter Local for Sunsynk (deprecated)

This MQTT receiver is deprecated.
For a new installation, use [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local#installation).
Existing users can [switch to Direct](https://github.com/mneveroff/sunsynk-elinter-local/blob/main/docs/migration.md) or keep using the [original app](https://github.com/mneveroff/home-assistant-apps/blob/c6ae6c8f1db91258a002997537410cfa44d00a56/docs/installation/elinter.md).

Check the [logger compatibility and network guide](https://github.com/mneveroff/sunsynk-elinter-local/tree/39c9bfef3c0ec43455da0758a8d6908f89b3bef3) first.
This app receives E-Linter reports on TCP 51100 without a Modbus adapter.

The AEMT-0005-01 was tested over Ethernet and 2.4 GHz Wi-Fi. The Wi-Fi-only stick is unverified.

Choose Ethernet or Wi-Fi on the logger. The app uses the same settings for both. If you switch, check the new connection’s MAC and IP addresses and update any DNS or firewall rules tied to the old ones.

## First run

1. Set the inverter’s IANA time zone, for example `Europe/London`.
   The service replies to the logger’s clock requests.
   The model name is a display label.
2. Leave the external broker host blank for Supervisor MQTT.
   Leave recording at zero to avoid writing raw traffic.
3. Start the app and check for a listener and MQTT connection.
   Allow the logger to reach the HA host on TCP 51100 only from the trusted local network.
   Keep this unencrypted port off the internet.
4. Save the old DNS settings before pointing the logger at the HA host.
   Stop the previous E-Linter service first.
   For the tested UK logger, create local DNS A records for both `ukiot.sunsynk.net` and `iot.e-linter.com` with the Home Assistant host’s LAN address. Check the destinations for your region and scope the overrides to the logger where possible.
   This interrupts updates to Sunsynk Connect.
5. Wait about five minutes for a power report. Check **Log** for both measurements and settings, then open **Settings → Devices & services → MQTT** and compare the inverter readings with its display.
   To roll back, stop the app, restore DNS and restart the old service.

No cloud relay is enabled in app mode.
If diagnostics are needed, a positive retention period enables sensitive recordings under `/data/telemetry/frames`.
Returning to zero stops recording and rotation and leaves existing files untouched.
Treat app backups as private.

## Monitoring

The Log tab reports when MQTT connects, which stream arrived first and when both streams are current. A running process can still be waiting for logger traffic.

The reader publishes separate [MQTT availability and UTC receipt times](https://github.com/mneveroff/sunsynk-elinter-local/tree/39c9bfef3c0ec43455da0758a8d6908f89b3bef3#monitoring-the-feed) for measurements and settings.
Use the diagnostic timestamp sensors or subscribe directly.
After reconnecting, wait for the next report on each stream.
Configure alerts outside the app.

## Configuration example

For a UK installation use **Europe/London**, the display label **Sunsynk hybrid**, zero raw recording days and a 900-second stale timeout.
The timeout applies separately to settings and measurements.
If only one stream is online, check the Log tab for the missing report and verify local routing before restarting.

## MQTT and support

Leave the external host, username and password blank to use Supervisor MQTT.
For a separate broker, enter its host (for example `mqtt.example.org`), port (normally 1883) and credentials for a dedicated MQTT user.
The app uses unencrypted MQTT on a trusted local network.
If no entities appear, check the MQTT integration, broker and app log.

Released under the MIT License.
[Report an issue](https://github.com/mneveroff/home-assistant-apps/issues) with the app version and redacted logs.
Remove device names, serial numbers, addresses and credentials before sharing.
