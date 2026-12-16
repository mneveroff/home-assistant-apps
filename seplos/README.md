# Seplos V3 USB (RS485)

[Step-by-step installation with screenshots](https://github.com/mneveroff/seplos-v3-rs485/blob/main/docs/install/README.md)

Read a Seplos V3 battery stack through one USB-to-RS485 cable.
The app listens to existing link traffic and sends readings to Home Assistant through MQTT discovery.
Check cell voltages, temperatures and alarms without sending commands to the battery.

Set up MQTT and select the battery adapter in **Configuration** before starting.
Use a fixed pack count if you need to detect a missing battery from startup.

Tested on four Fogstar Energy Stackable 5.12 kWh batteries.
The reader requires existing traffic between packs.

[Check compatibility](https://github.com/mneveroff/seplos-v3-rs485#battery-compatibility) · [Choose a dashboard](https://github.com/mneveroff/seplos-v3-rs485#home-assistant-dashboard)
