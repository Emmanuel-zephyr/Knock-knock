import subprocess, re, json, time, os

def get_location():
    out = subprocess.run(
        ["adb", "shell", "dumpsys", "location"],
        capture_output=True, text=True
    ).stdout
    # grab last "last location=Location[gps ... lat,lng ...]"
    m = re.findall(r"Location\[[^\]]*?([-\d.]+),([-\d.]+)", out)
    if not m:
        return None
    lat, lng = m[-1]
    return {"lat": float(lat), "lng": float(lng), "ts": time.time()}

if __name__ == "__main__":
    path = os.path.join(os.path.dirname(__file__), "locations.json")
    while True:
        loc = get_location()
        if loc:
            with open(path, "w") as f:
                json.dump(loc, f)
            print("saved:", loc)
        else:
            print("no cached location — open a map app on the phone to refresh")
        time.sleep(10)