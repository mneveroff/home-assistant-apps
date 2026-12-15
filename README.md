# Home Assistant Apps

| App | Description |
| --- | --- |
| [E-Linter Local for Sunsynk](elinter/DOCS.md) | Monitor Sunsynk through an E-Linter Ethernet logger without a Modbus adapter. |
| [Seplos V3 Bluetooth](seplos_ble/DOCS.md) | Read a battery stack over Bluetooth. |
| [Seplos V3 USB (RS485)](seplos/DOCS.md) | Monitor a battery stack through a USB-to-RS485 cable. |

## Installation

Use **Home Assistant OS** with a running MQTT broker and the [MQTT integration](https://www.home-assistant.io/integrations/mqtt/).
If you need a broker, install **Mosquitto broker** from **Settings → Apps → Install app**, start it and confirm MQTT under **Settings → Devices & services**.

[![Add the app repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmneveroff%2Fhome-assistant-apps)

1. Click the button and confirm **Add**. To add it manually, open **Settings → Apps → Install app → ⋮ → Repositories**, paste `https://github.com/mneveroff/home-assistant-apps` and select **Add**.
2. In **Settings → Apps → Install app**, find **Home Assistant Apps**. Choose an app from the table above and select **Install**.
3. Follow its linked configuration guide, then check the **Log** tab for fresh readings.

[Installation screenshots](docs/installation/README.md) · [Examples](examples/README.md) · [Docker and development](DEVELOPMENT.md) · [Support](SUPPORT.md)
