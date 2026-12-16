# Dashboard examples

| What you want | Start here |
| --- | --- |
| Compare packs on an existing dashboard | [Install Battery Stack Card](https://github.com/mneveroff/battery-stack-card#installation) |
| Show pack readings, cells and trends | [Battery dashboard](#battery-dashboard) |
| Monitor the inverter or set a timer | [E-Linter Direct dashboard and individual cards](https://github.com/mneveroff/sunsynk-elinter-local/tree/main/examples) |
| Show the house, inverter and batteries together | [Combined dashboard](#combined-dashboard) |
| Read Bluetooth alongside USB | [Bluetooth shadow view](https://github.com/mneveroff/seplos-v3-ble/tree/main/examples#shadow-dashboard) |
| Compare the two readers with the inverter | [Sources](#compare-three-readings) or [the four-tab demo](demo/README.md) |

## Install a dashboard

Use these steps for a full YAML file that starts with `views:`.
The examples use built-in Home Assistant cards.
For an individual card that starts with `type:`, use **Edit → Add card → Manual** instead.

1. Open the raw YAML link for your example and copy the entire file.
2. [Open Settings → Dashboards](https://my.home-assistant.io/redirect/lovelace_dashboards/).
   Select **Add dashboard → New dashboard from scratch**, give it a name and select **Create**.
3. Open the new dashboard and select **Edit → ⋮ → Raw configuration editor**.
   Replace the contents of this empty dashboard only.
   Pasting over an existing dashboard replaces its views.
4. Paste the YAML, select **Save** and finish editing.
   If an entity is missing, compare its ID with the one on the device page.
   Trends need time to collect data.

[Home Assistant dashboard guide](https://www.home-assistant.io/dashboards/dashboards/#creating-a-new-dashboard)

## Battery dashboard

Use [Seplos USB](https://github.com/mneveroff/seplos-v3-rs485#installation) or [Seplos Bluetooth in primary mode](https://github.com/mneveroff/seplos-v3-ble#installation).
Both supply the same MQTT entity IDs.

[Copy the three-view YAML](https://raw.githubusercontent.com/mneveroff/seplos-v3-rs485/main/examples/dashboard.yaml) · [Install it](#install-a-dashboard) · [See the views](https://github.com/mneveroff/seplos-v3-rs485/tree/main/examples#dashboard-views)

- **Packs** shows the load on each pack.
  Positive power means charging.
- **Cells** reads the 16 voltages from the spread sensor on each pack.
  You can leave the separate cell sensors disabled.
- **Trends** compares the last 24 hours.

For a stack other than four packs, change both `of 4 packs reporting` and `count < 4` in the Packs header.
Add or remove pack sections in Packs and Cells and update the entity lists in Trends.
Check the pack addresses against the MQTT devices.

## Combined dashboard

Use one primary battery reader and one inverter source.
Choose the file that matches the inverter entities, then [install it](#install-a-dashboard).

- [E-Linter Direct YAML](https://raw.githubusercontent.com/mneveroff/sunsynk-elinter-local/main/examples/unified.yaml) uses the Sunsynk profile and default entity IDs.
- [KellerZA Modbus YAML](https://raw.githubusercontent.com/mneveroff/seplos-v3-rs485/main/examples/unified-modbus.yaml) uses the `ss_` prefix and a signed grid reading.
  Check the direction of `sensor.ss_grid_ct_power` against a known import or export.

![Inverter readings and four battery packs](demo/unified.png)

## Compare three readings

![USB, Bluetooth and E-Linter side by side](sources.png)

This Home Assistant browser preview uses real USB and E-Linter readings.
The middle card uses a contemporaneous Bluetooth snapshot supplied to the preview.
The readers sample at different times.
Positive power means charging for Seplos and discharging for E-Linter.

1. Keep USB primary and Bluetooth in shadow mode. Install [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local#installation) and check **Last report** on the inverter device.
2. To display shadow values, merge [the five optional MQTT sensors](shadow.yaml) into your Home Assistant MQTT YAML. Keep a single MQTT section. Skip this step if the same sensors already exist via MQTT discovery.
3. Check the configuration, reload the corresponding sensors and wait for a fresh sample. They expire after 90 seconds if messages stop.
4. [Copy the Sources YAML](https://raw.githubusercontent.com/mneveroff/home-assistant-apps/main/examples/dashboard.yaml) and [install it](#install-a-dashboard).
