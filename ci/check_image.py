"""Verify OCI platforms from image configs, ignoring BuildKit attestations."""
import hashlib
import json
import sys
import tarfile


def platforms(archive, index):
    def read_blob(descriptor):
        algorithm, digest = descriptor["digest"].split(":", 1)
        blob = archive.extractfile(f"blobs/{algorithm}/{digest}").read()
        if hashlib.new(algorithm, blob).hexdigest() != digest:
            raise ValueError("Invalid blob digest")
        return json.loads(blob)

    for item in index["manifests"]:
        if item.get("annotations", {}).get("vnd.docker.reference.type") == "attestation-manifest":
            continue
        manifest = read_blob(item)
        if "manifests" in manifest:
            yield from platforms(archive, manifest)
            continue
        config = read_blob(manifest["config"])
        if not manifest["layers"]:
            raise ValueError("Expected a nonempty image")
        for layer in manifest["layers"]:
            path = "blobs/" + layer["digest"].replace(":", "/")
            if archive.getmember(path).size != layer["size"]:
                raise ValueError(f"Incorrect size for {path}")
        yield f"{config['os']}/{config['architecture']}"


if __name__ == "__main__":
    with tarfile.open(sys.argv[1]) as archive:
        found = sorted(platforms(archive, json.load(archive.extractfile("index.json"))))
    if found != ["linux/amd64", "linux/arm64"]:
        raise SystemExit(f"Unexpected image platforms: {found}")
    print("Verified", *found)
