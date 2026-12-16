# Apps by @mneveroff

[![HA apps release](https://img.shields.io/github/v/release/mneveroff/home-assistant-apps?include_prereleases&label=HA%20apps)](https://github.com/mneveroff/home-assistant-apps/releases)
[![App image builds](https://img.shields.io/github/actions/workflow/status/mneveroff/home-assistant-apps/images.yml?event=push&label=app%20images)](https://github.com/mneveroff/home-assistant-apps/actions/workflows/images.yml)
[![MIT licence](https://img.shields.io/badge/licence-MIT-blue)](LICENSE)
[![Sponsor on GitHub](https://img.shields.io/badge/Sponsor-mneveroff-ea4aaa)](https://github.com/sponsors/mneveroff)

## Home Assistant Apps

[![Add the app repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmneveroff%2Fhome-assistant-apps)

| App repository | Description | Installation |
| --- | --- | --- |
| [Seplos V3 Bluetooth](https://github.com/mneveroff/seplos-v3-ble) | Read a battery stack over Bluetooth. | [![Open Seplos V3 Bluetooth in Home Assistant](https://my.home-assistant.io/badges/supervisor_app.svg)](https://my.home-assistant.io/redirect/supervisor_app/?app=b7fb3282_seplos_v3_ble&repository_url=https%3A%2F%2Fgithub.com%2Fmneveroff%2Fhome-assistant-apps)<br>[Guide with screenshots](docs/installation/seplos_ble.md) |
| [Seplos V3 USB (RS485)](https://github.com/mneveroff/seplos-v3-rs485) | Monitor a battery stack through a USB-to-RS485 cable. | [![Open Seplos V3 USB (RS485) in Home Assistant](https://my.home-assistant.io/badges/supervisor_app.svg)](https://my.home-assistant.io/redirect/supervisor_app/?app=b7fb3282_seplos_v3_passive_mqtt&repository_url=https%3A%2F%2Fgithub.com%2Fmneveroff%2Fhome-assistant-apps)<br>[Guide with screenshots](docs/installation/seplos.md) |

[App setup](#installation) · [Integrations](#home-assistant-integrations) · [Dashboard cards](#dashboard-cards) · [Screenshots](#apps-and-integration-in-home-assistant) · [Hardware compatibility](#hardware-compatibility)

If this helped you, you can [sponsor me on GitHub](https://github.com/sponsors/mneveroff) or [buy me a pint](https://donate.stripe.com/dR6fZJ5Tu4yA2pq145).

## Home Assistant integrations

[**E-Linter Direct**](https://github.com/mneveroff/sunsynk-elinter-local) monitors a Sunsynk inverter through its stock logger.
You can also choose which settings to control, including charging times, power limits and target SOC.
It needs no extra wiring, MQTT broker or DNS changes.
[Python and Docker](https://github.com/mneveroff/sunsynk-elinter-local/blob/main/docs/standalone.md) use the same driver outside Home Assistant.

[![Open E-Linter Direct in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=mneveroff&repository=sunsynk-elinter-local&category=integration)

[Installation guide](https://github.com/mneveroff/sunsynk-elinter-local#installation)

Already using the E-Linter Local app?
[Move to Direct](docs/installation/elinter.md).

## Dashboard cards

| Card | Description |
| --- | --- |
| [Battery Stack Card](https://github.com/mneveroff/battery-stack-card) | Compare charge, power, temperature and cell voltages across battery packs. |

[![Open Battery Stack Card in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=mneveroff&repository=battery-stack-card&category=plugin)

The card finds the default pack sensors from Seplos USB or Seplos Bluetooth in primary mode.
For other battery integrations, select your sensors in the card editor.

[<img src="https://raw.githubusercontent.com/mneveroff/battery-stack-card/v0.1.1/docs/overview.png" alt="Battery Stack Card comparing four packs with sample readings" width="650">](https://github.com/mneveroff/battery-stack-card)

## Apps and integration in Home Assistant

Select a screenshot to see the full example with simulated readings.

| [Seplos Bluetooth](https://github.com/mneveroff/seplos-v3-ble) | [Seplos USB](https://github.com/mneveroff/seplos-v3-rs485) | [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local) |
| --- | --- | --- |
| [<img src="https://raw.githubusercontent.com/mneveroff/seplos-v3-ble/1f4d4f387ccf3aba2d848fa8a06253b38e806f7b/docs/picker.png" width="210" alt="Find a battery stack over Bluetooth">](https://github.com/mneveroff/seplos-v3-ble#from-scan-to-pack-readings) | [<img src="https://raw.githubusercontent.com/mneveroff/seplos-v3-rs485/bb4f88434040112b859fc0bfd5306d2615b76ea2/docs/stack-sensors.png" width="210" alt="View all four packs as one battery over USB">](https://github.com/mneveroff/seplos-v3-rs485#stack-and-pack-readings) | [<img src="https://raw.githubusercontent.com/mneveroff/sunsynk-elinter-local/df02203766d81e63bfd624c126083529c2ca1bf6/docs/install/device-controls.png" width="210" alt="Choose which Sunsynk timer settings to control">](https://github.com/mneveroff/sunsynk-elinter-local#optional-controls) |

## Installation

These steps apply to the Seplos apps.
For the card, follow the [Marketplace installation guide](https://github.com/mneveroff/battery-stack-card#installation).

Use **Home Assistant OS** with a running MQTT broker and the [MQTT integration](https://www.home-assistant.io/integrations/mqtt/).
If you need a broker, install **Mosquitto broker** from **Settings → Apps → Install app**, start it and confirm MQTT under **Settings → Devices & services**.

1. Choose USB or Bluetooth in the [apps table](#home-assistant-apps) and open the app with its button.
2. If Home Assistant asks to add the repository, select **Add**.
3. Select **Install** and follow the guide next to the button.

### Manual installation

Open **Settings → Apps → Install app → ⋮ → Repositories**.
Paste `https://github.com/mneveroff/home-assistant-apps` and select **Add**.
Return to **Install app** and choose your app under **Apps by @mneveroff**.

## Hardware compatibility

| App | Tested hardware | Community | Share a result |
| --- | --- | --- | --- |
| [Seplos V3 USB (RS485)](https://github.com/mneveroff/seplos-v3-rs485#community-reports) | Four Fogstar Energy Stackable 5.12 kWh packs | [Discussion](https://community.home-assistant.io/t/1039835) | [Report hardware](https://github.com/mneveroff/home-assistant-apps/issues/new?template=seplos-usb.yml) |
| [Seplos V3 Bluetooth](https://github.com/mneveroff/seplos-v3-ble#community-reports) | Four Fogstar Energy Stackable 5.12 kWh packs | [Discussion](https://community.home-assistant.io/t/1039835) | [Report hardware](https://github.com/mneveroff/home-assistant-apps/issues/new?template=seplos-ble.yml) |
| [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local#community-reports) | Sunsynk SYNK-5K-SG04LP1 with AEMT-0005-01 over Ethernet | [Discussion](https://community.home-assistant.io/t/1039837) | [Report hardware](https://github.com/mneveroff/home-assistant-apps/issues/new?template=elinter.yml) |

[All hardware reports](https://github.com/mneveroff/home-assistant-apps/issues?q=is%3Aissue%20label%3Acompatibility) go into one queue, including standalone installations.
Select an app above to see its reviewed results.
Partial results help too.

[Examples](examples/README.md) · [Docker and development](DEVELOPMENT.md) · [Support](SUPPORT.md)
