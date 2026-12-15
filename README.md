# Home Assistant Energy Apps

One repository packages three MQTT apps.
Each directory builds a single image that can run under Home Assistant Supervisor or Docker Compose.

| App | Input | Home Assistant devices |
| --- | --- | --- |
| [Seplos V3 Passive MQTT](seplos/DOCS.md) | One USB-to-RS485 cable on the pack link | Stack and individual reporting packs |
| [Seplos V3 Bluetooth MQTT](seplos_ble/DOCS.md) | Local Bluetooth adapter | Shadow comparison or existing Seplos stack and packs |
| [E-Linter Local](elinter/DOCS.md) | E-Linter logger on local TCP 51100 | Inverter and battery readings |

[Compare the three feeds on one dashboard](examples/README.md)

![Example source comparison](examples/sources.png)

## Try a local app

[View the installation screenshots for all three apps](docs/installation/README.md).

These are preview builds.
While the repository is private, copy the desired app folder from a trusted checkout to the Home Assistant OS `/addons` share, for example `/addons/seplos/config.yaml`.
Use a fresh checkout without any `.env` files or recordings.
Refresh the app store and look under **Local apps**.
Install the app, open its **Configuration** tab and follow the linked guide above.
Supervisor builds the image locally.
Start on boot is initially off.

Configure the MQTT integration in Home Assistant first.
By default each app requests broker settings from Supervisor.
For an external broker, supply the host, port and credentials.
The current clients require unencrypted MQTT on a trusted local network.

## Run with Compose

Open the selected app directory, copy `.env.example` to a private `.env`, and follow the corresponding standalone guide for device permissions or storage, then run `docker compose up -d --build`.
The included Compose files set the non-root user explicitly.
Keep the same MQTT broker when switching between installation methods to preserve discovery IDs.

**Run one primary producer per feed.**
The Bluetooth app defaults to shadow with separate non-retained topics and no discovery.
It can run beside the USB reader in that mode.
Stop the old reader before handing over a USB cable or redirecting a logger.
USB and primary Bluetooth share retained topics and discovery IDs even though their MQTT client IDs differ.
For parallel tests use a separate broker and simulated inputs.

## Maintain the packages

The canonical readers live in [seplos-v3-passive-mqtt](https://github.com/mneveroff/seplos-v3-passive-mqtt), [seplos-v3-ble](https://github.com/mneveroff/seplos-v3-ble) and [elinter-local](https://github.com/mneveroff/elinter-local).
Keep the four checkouts side by side.
Change reader code and run reader tests upstream, then commit the change there.
Edit the common launcher at the root of this repository.
Each app owns its own config, translations and guide.

Run `python3 sync.py` to refresh the generated files from the three local reader commits.
The script copies an explicit set of files, adapts the standalone Dockerfile and Compose user, and includes the shared launcher in all three build contexts.
It imports no history, private configuration or logs.
Review the diff and run the checks before committing.

```sh
python3 sync.py --check
python3 -m unittest discover -v  # needs PyYAML
```

The [image workflow](.github/workflows/images.yml) builds for ARM64 and AMD64 on manual dispatch or a matching version tag such as `v0.1.3`.
All config versions must match the tag.
The workflow keeps OCI archives as private Actions artifacts for seven days without pushing to a registry.

To check the full path from synthetic reports to MQTT, run this from the repository root.
The tests use an isolated loopback broker and a pseudo-terminal without mounting any host devices or data.

```sh
for app in seplos elinter seplos_ble; do
  docker build -t "test-$app" "$app"
  docker run --rm -i --network none "test-$app" python3 - "$app" < ci/smoke.py
done
docker run --rm -i --network none test-seplos_ble python3 - < ci/check_ble.py
```

## Support my work

If this project has helped you, you can [sponsor me on GitHub](https://github.com/sponsors/mneveroff) or [buy me a pint via Stripe or crypto](https://neveroff.dev/blog/2024-03-12-stripe-payment-link-file-download-with-email#support-me-directly).

If you're in the UK and already planning to switch to Octopus Energy, you can use [my referral link](https://share.octopus.energy/vivid-trumpet-837).
If your switch qualifies, both you and I receive account credit.
