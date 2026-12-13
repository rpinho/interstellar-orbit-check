"""Fetch MPC ADES XML for the frozen object list; save raw files and SHA-256 sums."""
import requests, hashlib, json, sys, os, datetime
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
objs = {"3I": "3I", "1I": "1I", "2I": "2I", "C2023A3": "C/2023 A3", "2024YR4": "2024 YR4", "99942": "99942"}
log = {}
for key, desig in objs.items():
    r = requests.get("https://data.minorplanetcenter.net/api/get-obs",
                      json={"desigs": [desig], "output_format": ["XML"]}, timeout=600)
    r.raise_for_status()
    xml = r.json()[0]["XML"]
    fn = f"{out}/{key}.xml"
    open(fn, "w").write(xml)
    h = hashlib.sha256(xml.encode()).hexdigest()
    log[key] = {"desig": desig, "file": f"{key}.xml", "sha256": h, "bytes": len(xml), "n_optical": xml.count("<optical>"),
                "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    print(key, log[key]["n_optical"], len(xml))
json.dump(log, open(f"{out}/fetch_log.json", "w"), indent=1)
