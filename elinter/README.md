# E-Linter Local for Sunsynk

Receive Sunsynk inverter readings locally from an E-Linter Ethernet logger.
The app publishes inverter sensors through MQTT discovery and answers the logger's clock requests.

Use this app if you can direct the logger to Home Assistant through local DNS.
Review the network instructions before installation.
Redirecting the logger can interrupt cloud reporting.

Tested on one Sunsynk SYNK-5K-SG04LP1 in the UK.
Power readings arrived about every five minutes.
