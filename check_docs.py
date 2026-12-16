"""Check shared dashboards and install buttons across the five checkouts."""

import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import yaml

APPS = Path(__file__).resolve().parent
USB = APPS.parent / "seplos-v3-rs485"
BLE = APPS.parent / "seplos-v3-ble"
DIRECT = APPS.parent / "sunsynk-elinter-local"
CARD = APPS.parent / "battery-stack-card"


def check_button(repo, route, **params):
    pages = [repo / "README.md", APPS / "README.md"]
    if repo == CARD:
        pages.extend([USB / "README.md", BLE / "README.md"])
    else:
        pages.append(repo / "docs/install/README.md")
    for page in pages:
        links = re.findall(
            r"\[!\[Open [^\n]+?\]\([^)]+\)\]\((https://my\.home-assistant\.io/redirect/[^)\s]+)\)",
            page.read_text(),
        )
        matches = {
            link
            for link in links
            if urlsplit(link).path == f"/redirect/{route}/"
            and parse_qs(urlsplit(link).query) == {k: [v] for k, v in params.items()}
        }
        if not matches:
            raise ValueError(f"{page} needs the install link for {repo.name}")


def main():
    for folder, repo in (("seplos", USB), ("seplos_ble", BLE)):
        config = yaml.safe_load((APPS / folder / "config.yaml").read_text())
        check_button(
            repo,
            "supervisor_app",
            app="b7fb3282_" + config["slug"],
            repository_url="https://github.com/mneveroff/home-assistant-apps",
        )
    for repo, category in ((DIRECT, "integration"), (CARD, "plugin")):
        check_button(
            repo,
            "marketplace_repository",
            owner="mneveroff",
            repository=repo.name,
            category=category,
        )

    for owner, copy, name in (
        (USB, BLE, "dashboard"),
        (USB, BLE, "unified-modbus"),
        (DIRECT, USB, "unified"),
        (DIRECT, BLE, "unified"),
    ):
        path = Path("examples") / f"{name}.yaml"
        if (owner / path).read_bytes() != (copy / path).read_bytes():
            raise ValueError(f"Refresh {copy / path} from {owner / path}")

    for repo in (USB, BLE, DIRECT, APPS):
        for path in (repo / "examples").rglob("*.yaml"):
            data = yaml.safe_load(path.read_text())
            if not isinstance(data, dict) or not (
                {"views", "type", "mqtt"} & data.keys()
            ):
                raise ValueError(f"Unknown example format in {path}")


if __name__ == "__main__":
    main()
