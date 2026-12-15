# E-Linter Local for Sunsynk (deprecated)

This MQTT receiver is deprecated.
For a new installation, use [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local#installation).
Existing users can [switch to Direct](https://github.com/mneveroff/sunsynk-elinter-local/blob/main/docs/migration.md) or keep using the [original app](https://github.com/mneveroff/home-assistant-apps/blob/c6ae6c8f1db91258a002997537410cfa44d00a56/docs/installation/elinter.md).

Read Sunsynk data locally over Ethernet or Wi-Fi with an E-Linter logger. No Modbus adapter is needed.
The app publishes inverter sensors through MQTT discovery and answers the logger's clock requests.

Use this app if you can direct the logger to Home Assistant through local DNS.
Review the network instructions before installation.
Redirecting the logger can interrupt cloud reporting.

Tested on one Sunsynk SYNK-5K-SG04LP1 in the UK.
Power readings arrived about every five minutes.
