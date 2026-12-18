#!/usr/bin/env python3
"""Thuis Dashboard: iconen bijwerken.

Haalt alle plaatjes uit de map `iconen/` van de repository op en zet ze in
/config/www/dashboard-iconen (dezelfde submappen). Alleen wat nieuw of
gewijzigd is wordt gedownload; eigen plaatjes in die map blijven staan.

Gebruik in Home Assistant (configuration.yaml):
  shell_command:
    iconen_bijwerken: python3 /config/scripts/iconen_bijwerken.py
"""
import json
import os
import sys
import urllib.request

REPO = "Dutchbird88/thuis-dashboard"
BRANCH = "main"
DOEL = sys.argv[1] if len(sys.argv) > 1 else "/config/www/dashboard-iconen"
STAAT = os.path.join(DOEL, ".iconen-versies.json")
UA = {"User-Agent": "thuis-dashboard-iconen"}


def haal(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return r.read()


def main():
    boom = json.loads(haal(f"https://api.github.com/repos/{REPO}/git/trees/{BRANCH}?recursive=1"))
    bestanden = [b for b in boom.get("tree", []) if b.get("type") == "blob" and b["path"].startswith("iconen/")]
    try:
        with open(STAAT) as f:
            oud = json.load(f)
    except (OSError, ValueError):
        oud = {}
    nieuw, gewijzigd = {}, []
    for b in bestanden:
        rel = b["path"][len("iconen/"):]
        if "/." in "/" + rel or ".." in rel.split("/"):
            continue
        doel = os.path.join(DOEL, rel)
        nieuw[rel] = b["sha"]
        if oud.get(rel) == b["sha"] and os.path.exists(doel):
            continue
        data = haal(f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{b['path']}")
        os.makedirs(os.path.dirname(doel), exist_ok=True)
        tmp = doel + ".tmp"
        with open(tmp, "wb") as f:
            f.write(data)
        os.replace(tmp, doel)
        gewijzigd.append(rel)
    os.makedirs(DOEL, exist_ok=True)
    with open(STAAT, "w") as f:
        json.dump(nieuw, f, indent=1, sort_keys=True)
    print(f"{len(gewijzigd)} bijgewerkt van {len(nieuw)}" + (": " + ", ".join(gewijzigd) if gewijzigd else ""))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # noqa: BLE001
        print(f"Mislukt: {e}", file=sys.stderr)
        sys.exit(1)
