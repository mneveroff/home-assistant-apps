# Development

## Test a local build

For an unpublished build, copy the selected app folder from a clean checkout to the Home Assistant OS `/addons` share.
Refresh the app store and open **Local apps**. Follow the app's configuration guide before starting it.
A local build and a repository installation are separate instances. Stop the old instance before switching.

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

The source repositories are [seplos-v3-rs485](https://github.com/mneveroff/seplos-v3-rs485), [seplos-v3-ble](https://github.com/mneveroff/seplos-v3-ble) and [sunsynk-elinter-local](https://github.com/mneveroff/sunsynk-elinter-local).
Keep the four checkouts side by side.
Change reader code and run reader tests upstream, then commit the change there.
Edit the common launcher at the root of this repository.
Each app owns its own config, translations and guide.

Run `python3 sync.py` to refresh the generated files from the two Seplos checkouts and the last [MQTT receiver commit](https://github.com/mneveroff/sunsynk-elinter-local/tree/39c9bfef3c0ec43455da0758a8d6908f89b3bef3).
The deprecated receiver stays pinned for existing users.
E-Linter Direct ships separately as a Home Assistant integration.
The script copies an explicit set of files, adapts the standalone Dockerfile and Compose user, and includes the shared launcher in all three build contexts.
It imports no history, private configuration or logs.
Review the diff and run the checks before committing.

```sh
python3 sync.py --check
python3 -m unittest discover -v  # needs PyYAML
```

The [image workflow](.github/workflows/images.yml) builds for ARM64 and AMD64 on manual dispatch or a matching version tag such as `v0.1.3`.
All config versions must match the tag.
The workflow keeps OCI archives as Actions artifacts for seven days without pushing to a registry.

To check the full path from synthetic reports to MQTT, run this from the repository root.
The tests use an isolated loopback broker and a pseudo-terminal without mounting any host devices or data.

```sh
for app in seplos elinter seplos_ble; do
  docker build -t "test-$app" "$app"
  docker run --rm -i --network none "test-$app" python3 - "$app" < ci/smoke.py
done
docker run --rm -i --network none test-seplos_ble python3 - < ci/check_ble.py
```

## App artwork

Edit the square SVG masters in [artwork](artwork). Run `npm ci --ignore-scripts` in that directory, then `npm run build` and `npm test`.
The renderer outlines [Inter](https://rsms.me/inter/) lettering for the horizontal SVGs and writes the store assets to each app folder.
The transparent PNGs use a white badge for contrast on light and dark themes. Icons are 128 × 128 and logos are 250 × 100.
