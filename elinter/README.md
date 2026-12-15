# E-Linter Local for Sunsynk

[Step-by-step installation with screenshots](https://github.com/mneveroff/home-assistant-apps/blob/main/docs/installation/elinter.md)

Read Sunsynk data locally over Ethernet or Wi-Fi with an E-Linter logger. No Modbus adapter is needed.
The app publishes inverter sensors through MQTT discovery and answers the logger's clock requests.

Use this app if you can direct the logger to Home Assistant through local DNS.
Review the network instructions before installation.
Redirecting the logger can interrupt cloud reporting.

Tested on one Sunsynk SYNK-5K-SG04LP1 in the UK.
Power readings arrived about every five minutes.
