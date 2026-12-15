# Dashboard examples

[Demo](demo/README.md) includes USB, Bluetooth, E-Linter and Unified views.

## Compare three readings

![USB, Bluetooth and E-Linter side by side](sources.png)

This Home Assistant browser preview uses real USB and E-Linter readings.
The middle card uses a contemporaneous Bluetooth snapshot supplied to the preview.
The readers sample at different times.
Positive power means charging for Seplos and discharging for E-Linter.

1. Keep USB primary and Bluetooth in shadow mode. Install [E-Linter Direct](https://github.com/mneveroff/sunsynk-elinter-local#installation) and check **Last report** on the inverter device.
2. To display shadow values, merge [the five optional MQTT sensors](shadow.yaml) into your Home Assistant MQTT YAML. Keep a single MQTT section. Skip this step if the same sensors already exist via MQTT discovery.
3. Check the configuration, reload the corresponding sensors and wait for a fresh sample. They expire after 90 seconds if messages stop.
4. Use [dashboard.yaml](dashboard.yaml) in a new dashboard or append its view to an existing views list. Adjust entity IDs if they differ on your system.

For detailed product views see the [battery dashboard](https://github.com/mneveroff/seplos-v3-rs485/tree/main/examples) and [inverter dashboard](https://github.com/mneveroff/sunsynk-elinter-local/tree/main/examples).
