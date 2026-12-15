"""Build self-contained app directories from committed, allowlisted reader files."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
APPS = {
    "seplos": ("seplos-v3-rs485", ["seplos_mqtt.py"]),
    "elinter": ("sunsynk-elinter-local", ["elinter_local.py", "logger_wire.py", "measurements.py"]),
}


def export(app, repo, files, check):
    folder = ROOT / app

    revision = "39c9bfef3c0ec43455da0758a8d6908f89b3bef3" if app == "elinter" else "HEAD"

    def read(name):
        return subprocess.check_output(["git", "-C", ROOT.parent / repo, "show", revision + ":" + name])

    generated = {name: read(name) for name in files + ["LICENSE", ".env.example"]}
    generated["launch.py"] = (ROOT / "launch.py").read_bytes()
    docker, user, command = read("Dockerfile").decode().partition("\nUSER ")
    if not user or not command.splitlines()[1].startswith("CMD "):
        raise SystemExit("Review the new upstream Dockerfile before importing.")
    uid = command.splitlines()[0]
    generated["Dockerfile"] = (docker + '\nCOPY launch.py /app/\n'
        + f'CMD ["python3", "-u", "/app/launch.py", "{files[0]}"]\n').encode()
    compose = read("docker-compose.yml").decode().replace("    build: .", f'    build: .\n    user: "{uid}"')
    generated["docker-compose.yml"] = compose.encode()
    generated[".dockerignore"] = ("*\n" + "".join("!" + name + "\n" for name in files + ["launch.py"])).encode()
    for name, content in generated.items():
        path = folder / name
        if check:
            if not path.exists() or path.read_bytes() != content:
                raise SystemExit(f"Out of sync: {path}")
        else:
            path.write_bytes(content)


def export_ble(check):
    # Reuse the same discovery IDs, units and payload decoder as the wired app.
    folder = ROOT / "seplos_ble"
    for name, repo in [("picker.py", "seplos-v3-ble"), ("seplos_ble.py", "seplos-v3-ble"), ("LICENSE", "seplos-v3-ble"),
                       ("seplos_mqtt.py", "seplos-v3-rs485"), ("launch.py", None)]:
        data = (subprocess.check_output(["git", "-C", ROOT.parent / repo, "show", "HEAD:" + name])
                if repo else (ROOT / name).read_bytes())
        path = folder / name
        if check:
            if not path.exists() or path.read_bytes() != data:
                raise SystemExit(f"Out of sync: {path}")
        else:
            path.write_bytes(data)


if __name__ == "__main__":
    if sys.argv[1:] not in [[], ["--check"]]:
        raise SystemExit("Usage: python3 sync.py [--check]")
    for app, (repo, files) in APPS.items():
        export(app, repo, files, "--check" in sys.argv)
    export_ble("--check" in sys.argv)
