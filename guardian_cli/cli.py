#!/usr/bin/env python3
import json, sys, urllib.request
from datetime import datetime, timezone

BASE = "https://combination-jack-sandwich-fifteen.trycloudflare.com"

def fetch(path):
    url = f"{BASE}{path}"
    req = urllib.request.Request(url, headers={"User-Agent": "GuardianCLI/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())

def print_earthquakes(limit=10):
    data = fetch("/earthquakes")
    quakes = data.get("data", data.get("earthquakes", []))
    if isinstance(quakes, dict):
        quakes = quakes.get("features", quakes.get("quakes", []))
    print(f"\n{'='*60}")
    print(f"  EARTHQUAKES (M4.5+, last 24h) - {len(quakes)} total")
    print(f"{'='*60}\n")
    for q in quakes[:limit]:
        if isinstance(q, dict):
            mag = q.get("mag", q.get("magnitude", "?"))
            place = q.get("place", q.get("location", "?"))
            t = q.get("time", q.get("timestamp", "?"))
            if isinstance(t, (int, float)):
                t = datetime.fromtimestamp(t/1000 if t > 1e12 else t, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            print(f"  M{mag}  {place}")
            print(f"         {t}\n")
        else:
            print(f"  {q}\n")

def print_volcanoes():
    data = fetch("/volcanoes")
    vols = data.get("data", data.get("volcanoes", []))
    print(f"\n{'='*60}")
    print(f"  ACTIVE VOLCANOES")
    print(f"{'='*60}\n")
    if isinstance(vols, list):
        for v in vols[:15]:
            if isinstance(v, dict):
                name = v.get("name", v.get("volcano", "?"))
                alert = v.get("alert_level", v.get("alert", "?"))
                print(f"  {name} - Alert: {alert}")
            else:
                print(f"  {v}")
    else:
        print(f"  {vols}")

def print_space_weather():
    data = fetch("/space-weather")
    sw = data.get("data", data.get("space_weather", {}))
    print(f"\n{'='*60}")
    print(f"  SPACE WEATHER")
    print(f"{'='*60}\n")
    if isinstance(sw, dict):
        for k, v in sw.items():
            if isinstance(v, (str, int, float)):
                print(f"  {k}: {v}")
            elif isinstance(v, list) and len(v) < 10:
                print(f"  {k}: {v}")
            else:
                print(f"  {k}: ({len(v)} items)")
    else:
        print(f"  {sw}")

def print_asteroids():
    data = fetch("/asteroids")
    neos = data.get("data", data.get("asteroids", []))
    print(f"\n{'='*60}")
    print(f"  NEAR-EARTH OBJECTS")
    print(f"{'='*60}\n")
    if isinstance(neos, list):
        for neo in neos[:10]:
            if isinstance(neo, dict):
                name = neo.get("name", neo.get("id", "?"))
                dist = neo.get("distance_km", neo.get("distance", "?"))
                vel = neo.get("velocity_km_s", neo.get("velocity", "?"))
                print(f"  {name} - {dist} km at {vel} km/s")
            else:
                print(f"  {neo}")

def print_status():
    data = fetch("/status")
    print(f"\n  Guardian API Status: {data.get('status', '?')}")
    print(f"  Timestamp: {data.get('timestamp', '?')}")

def print_help():
    print("""
Guardian CLI - Real-time global risk monitoring

Usage:
  guardian-cli earthquakes [limit]    Show recent earthquakes (M4.5+)
  guardian-cli volcanoes              Show active volcanoes
  guardian-cli space-weather          Show space weather
  guardian-cli asteroids              Show near-Earth objects
  guardian-cli status                 Show API status
  guardian-cli help                   Show this help

Data: USGS, NOAA, NASA, WHO, GDACS, ReliefWeb, EONet
API:  https://combination-jack-sandwich-fifteen.trycloudflare.com
Docs: https://github.com/kheper1970/guardian-api
""")

def main():
    if len(sys.argv) < 2:
        print_help()
        return
    cmd = sys.argv[1].lower()
    if cmd == "earthquakes":
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        print_earthquakes(limit)
    elif cmd == "volcanoes":
        print_volcanoes()
    elif cmd == "space-weather":
        print_space_weather()
    elif cmd == "asteroids":
        print_asteroids()
    elif cmd == "status":
        print_status()
    elif cmd in ("help", "--help", "-h"):
        print_help()
    else:
        print(f"Unknown command: {cmd}")
        print_help()

if __name__ == "__main__":
    main()
