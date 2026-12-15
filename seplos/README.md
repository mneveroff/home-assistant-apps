# Seplos V3 USB (RS485)

[Step-by-step installation with screenshots](https://github.com/mneveroff/home-assistant-apps/blob/main/docs/installation/seplos.md)

Read a Seplos V3 battery stack through one USB-to-RS485 cable.
The app listens to existing link traffic and sends readings to Home Assistant through MQTT discovery.
Check cell voltages, temperatures and alarms without sending commands to the battery.

Select the battery adapter in Configuration before starting.
Use a fixed pack count if you need to detect a missing battery from startup.

Tested on four Fogstar Energy Stackable 5.12 kWh batteries.
The reader requires existing traffic between packs.
