# E-Linter Local

Check the [logger compatibility and network guide](https://github.com/mneveroff/elinter-local) first.
This app handles local E-Linter traffic on TCP 51100 only.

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
   Allow a full reporting interval and check the MQTT devices in Home Assistant.
   To roll back, stop the app, restore DNS and restart the old service.

No cloud relay is enabled in app mode.
If diagnostics are needed, a positive retention period enables sensitive recordings under `/data/telemetry/frames`.
Returning to zero stops recording and rotation and leaves existing files untouched.
Treat app backups as private.

## Monitoring

The Log tab reports when MQTT connects, which stream arrived first and when both streams are current. A running process can still be waiting for logger traffic.

The reader publishes separate [MQTT availability and UTC receipt times](https://github.com/mneveroff/elinter-local#monitoring-the-feed) for measurements and settings.
Use the diagnostic timestamp sensors or subscribe directly.
After reconnecting, wait for the next report on each stream.
Configure alerts outside the app.
