#!/usr/bin/env python3
"""Validate Axis Kuhlii OTA directory and per-device JSON manifests."""

import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
ALLOWED_STATUSES = {"bring-up", "official", "frozen"}
ALLOWED_BUILD_TYPES = {"OFFICIAL", "RELEASE", "NIGHTLY"}


def validate_no_test_keys(raw: str, label: str) -> None:
    if "test-keys" in raw.lower():
        raise ValueError(f"{label}: forbidden test-keys reference found")


def validate_devices_index() -> int:
    idx_path = os.path.join(ROOT, "devices.json")
    raw = open(idx_path, encoding="utf-8").read()
    validate_no_test_keys(raw, "devices.json")
    data = json.loads(raw)
    if not isinstance(data.get("devices"), list) or not data["devices"]:
        raise ValueError("devices.json: 'devices' must be a non-empty array")

    for entry in data["devices"]:
        for key in ("codename", "oem", "model", "android_version", "branch", "status", "device_tree_url"):
            if not entry.get(key):
                raise ValueError(f"devices.json: missing {key!r} on device entry")
        if entry["status"] not in ALLOWED_STATUSES:
            raise ValueError(f"devices.json: invalid status {entry['status']!r}")
        if not str(entry["device_tree_url"]).startswith("https://"):
            raise ValueError(f"devices.json: device_tree_url must be https://")
        manifest_rel = entry.get("ota_manifest_path")
        if manifest_rel:
            mpath = os.path.normpath(os.path.join(ROOT, manifest_rel))
            if not os.path.exists(mpath):
                raise ValueError(f"devices.json: missing ota_manifest_path {manifest_rel}")
    return len(data["devices"])


def validate_device_manifests() -> int:
    paths = sorted(glob.glob(os.path.join(ROOT, "devices", "*.json")))
    for p in paths:
        raw = open(p, encoding="utf-8").read()
        validate_no_test_keys(raw, p)
        obj = json.loads(raw)
        for key in ("device", "version", "build_timestamp", "build_type", "download_url", "sha256", "size_bytes", "changelog_url"):
            if key not in obj or obj[key] in ("", None):
                raise ValueError(f"{p}: missing field {key!r}")
        if obj["build_type"] not in ALLOWED_BUILD_TYPES:
            raise ValueError(f"{p}: invalid build_type {obj['build_type']!r}")
        if not SHA256_RE.match(str(obj["sha256"])):
            raise ValueError(f"{p}: invalid sha256 format")
        for ukey in ("download_url", "changelog_url"):
            if not str(obj[ukey]).startswith("https://"):
                raise ValueError(f"{p}: {ukey} must use HTTPS")
        if int(obj["build_timestamp"]) <= 0 or int(obj["size_bytes"]) <= 0:
            raise ValueError(f"{p}: build_timestamp and size_bytes must be > 0")
    return len(paths)


def main() -> int:
    schema_path = os.path.join(ROOT, "schema", "ota_device.schema.json")
    json.load(open(schema_path, encoding="utf-8"))
    idx_count = validate_devices_index()
    man_count = validate_device_manifests()
    print(f"OTA_VALIDATE_PASS: {idx_count} device(s) in devices.json, {man_count} signed device manifest(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
