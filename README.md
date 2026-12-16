# Apps by @mneveroff

[![HA apps release](https://img.shields.io/github/v/release/mneveroff/home-assistant-apps?include_prereleases&label=HA%20apps)](https://github.com/mneveroff/home-assistant-apps/releases)
[![App image builds](https://img.shields.io/github/actions/workflow/status/mneveroff/home-assistant-apps/images.yml?event=push&label=app%20images)](https://github.com/mneveroff/home-assistant-apps/actions/workflows/images.yml)
[![MIT licence](https://img.shields.io/badge/licence-MIT-blue)](LICENSE)
[![Sponsor on GitHub](https://img.shields.io/badge/Sponsor-mneveroff-ea4aaa)](https://github.com/sponsors/mneveroff)

Install a Seplos reader from the app store, or open E-Linter Direct and Battery Stack Card in Marketplace.
Each button opens the project in your Home Assistant instance.

| Project | What you need | Installation |
| --- | --- | --- |
| [Seplos V3 USB (RS485)](https://github.com/mneveroff/seplos-v3-rs485) | A USB-to-RS485 cable, pack traffic and MQTT. | [![Open Seplos V3 USB (RS485) in Home Assistant](https://my.home-assistant.io/badges/supervisor_app.svg)](https://my.home-assistant.io/redirect/supervisor_app/?app=b7fb3282_seplos_v3_passive_mqtt&repository_url=https%3A%2F%2Fgithub.com%2Fmneveroff%2Fhome-assistant-apps)<br>[Setup guide](https://github.com/mneveroff/seplos-v3-rs485/blob/main/docs/install/README.md) |
| [Seplos V3 Bluetooth](https://github.com/mneveroff/seplos-v3-ble) | Bluetooth on the HA host and MQTT. | [![Open Seplos V3 Bluetooth in Home Assistant](https://my.home-assistant.io/badges/supervisor_app.svg)](https://my.home-assistant.io/redirect/supervisor_app/?app=b7fb3282_seplos_v3_ble&repository_url=https%3A%2F%2Fgithub.com%2Fmneveroff%2Fhome-assistant-apps)<br>[Setup guide](https://github.com/mneveroff/seplos-v3-ble/blob/main/docs/install/README.md) |
| [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local) | A compatible inverter and a local E-Linter logger. | [![Open E-Linter Direct in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=mneveroff&repository=sunsynk-elinter-local&category=integration)<br>[Setup guide](https://github.com/mneveroff/sunsynk-elinter-local/blob/main/docs/install/README.md) |
| [Battery Stack Card](https://github.com/mneveroff/battery-stack-card) | Battery sensors and an editable dashboard. | [![Open Battery Stack Card in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=mneveroff&repository=battery-stack-card&category=plugin)<br>[Setup guide](https://github.com/mneveroff/battery-stack-card#installation) |

[Dashboard examples](examples/README.md) · [Screenshots](#apps-and-integration-in-home-assistant) · [Hardware reports](#hardware-compatibility) · [Support my work](SUPPORT.md)

## Home Assistant Apps

Use **one** primary Seplos reader.
USB listens to traffic between packs.
Bluetooth in **primary** mode supplies the same devices.
To compare Bluetooth with a working USB installation, leave Bluetooth in **shadow** mode.

[Add the repository](#manual-installation) · [Compare both readers](examples/README.md#compare-three-readings)

## Home Assistant integrations

[E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local) uses the stock logger for local monitoring and optional Sunsynk controls.
Install it through Marketplace separately from the apps.
[Switch from the legacy MQTT receiver](https://github.com/mneveroff/sunsynk-elinter-local/blob/main/docs/migration.md) · [Python and Docker](https://github.com/mneveroff/sunsynk-elinter-local/blob/main/docs/standalone.md)

## Dashboard cards

[Battery Stack Card](https://github.com/mneveroff/battery-stack-card#installation) compares packs on an existing dashboard.
It finds the default Seplos pack sensors automatically.
For other batteries, [choose your sensors](https://github.com/mneveroff/battery-stack-card#configure-sensors).
For a complete dashboard with built-in cards, [choose a YAML example](examples/README.md).

[<img src="https://raw.githubusercontent.com/mneveroff/battery-stack-card/main/docs/overview.png" alt="Battery Stack Card comparing four packs with sample readings" width="650">](https://github.com/mneveroff/battery-stack-card)

## Apps and integration in Home Assistant

Select a screenshot to see its setup and sample readings.

| [Seplos Bluetooth](https://github.com/mneveroff/seplos-v3-ble) | [Seplos USB](https://github.com/mneveroff/seplos-v3-rs485) | [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local) |
| --- | --- | --- |
| [<img src="https://raw.githubusercontent.com/mneveroff/seplos-v3-ble/main/docs/picker.png" width="210" alt="Find a battery stack over Bluetooth">](https://github.com/mneveroff/seplos-v3-ble#from-scan-to-pack-readings) | [<img src="https://raw.githubusercontent.com/mneveroff/seplos-v3-rs485/main/docs/stack-sensors.png" width="210" alt="View all four packs as one battery over USB">](https://github.com/mneveroff/seplos-v3-rs485#stack-and-pack-readings) | [<img src="https://raw.githubusercontent.com/mneveroff/sunsynk-elinter-local/main/docs/install/device-controls.png" width="210" alt="Choose which Sunsynk timer settings to control">](https://github.com/mneveroff/sunsynk-elinter-local#optional-controls) |

## Installation

The Seplos apps need Home Assistant OS, an MQTT broker and the [MQTT integration](https://www.home-assistant.io/integrations/mqtt/).
Open the app from the table and select **Add** if prompted, then **Install**.
Use the setup guide for your connection to check the first readings.

### Manual installation

To add both apps to the store, use this button.

[![Add the app repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmneveroff%2Fhome-assistant-apps)

You can also open **Settings → Apps → Install app → ⋮ → Repositories**.
Paste `https://github.com/mneveroff/home-assistant-apps` and select **Add**.
Return to **Install app** and choose a reader under **Apps by @mneveroff**.

## Hardware compatibility

The project pages list tested models and unverified candidates.
Reports for all three readers go to [one queue](https://github.com/mneveroff/home-assistant-apps/issues?q=is%3Aissue%20label%3Acompatibility).
Please leave out serial numbers, network addresses and credentials.

| Compatibility | Community | Share a result |
| --- | --- | --- |
| [Seplos V3 USB (RS485)](https://github.com/mneveroff/seplos-v3-rs485#battery-compatibility) | [Discussion](https://community.home-assistant.io/t/1039835) | [Report hardware](https://github.com/mneveroff/home-assistant-apps/issues/new?template=seplos-usb.yml) |
| [Seplos V3 Bluetooth](https://github.com/mneveroff/seplos-v3-ble#battery-compatibility) | [Discussion](https://community.home-assistant.io/t/1039835) | [Report hardware](https://github.com/mneveroff/home-assistant-apps/issues/new?template=seplos-ble.yml) |
| [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local#compatibility) | [Discussion](https://community.home-assistant.io/t/1039837) | [Report hardware](https://github.com/mneveroff/home-assistant-apps/issues/new?template=elinter.yml) |

[Installation guides](docs/installation/README.md) · [Docker and development](DEVELOPMENT.md) · [Support my work](SUPPORT.md)
