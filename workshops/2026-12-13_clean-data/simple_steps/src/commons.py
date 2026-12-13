import time, json, sys, urllib.request, urllib.parse, os, re
UA = {"User-Agent": "deck-builder/1.0 (educational slides)"}
OK = ("cc0", "public domain", "pd", "cc by 4.0", "cc by 3.0", "cc by 2.0", "cc by-sa 4.0", "cc by-sa 3.0", "cc by-sa 2.0")
def get(u):
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(8 * (k + 1))
    raise RuntimeError("429 " + u)
def search(q, n=20):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrnamespace=6, gsrlimit=n, gsrsearch=q + " filetype:bitmap", prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=400))
    d = json.loads(get(u)); time.sleep(2)
    out = []
    for p in d.get("query", {}).get("pages", {}).values():
        ii = p["imageinfo"][0]; m = ii["extmetadata"]
        lic = re.sub("<.*?>", "", m.get("LicenseShortName", {}).get("value", ""))
        art = re.sub("<.*?>", "", m.get("Artist", {}).get("value", "")).strip()
        if ii["width"] < 1200 or ii["width"] < ii["height"] * 1.1: continue
        if not lic.lower().startswith(OK): continue
        out.append(dict(title=p["title"], lic=lic, artist=art[:60], w=ii["width"], h=ii["height"], thumb=ii["thumburl"], url=ii["url"], page=ii["descriptionurl"]))
    return out
if __name__ == "__main__":
    db = "/tmp/claude-0/work/pro/photos/cand.json"
    for key, q in [a.split("=", 1) for a in sys.argv[1:]]:
        old = json.load(open(db)) if os.path.exists(db) else {}
        if any(k.startswith(key + "_") for k in old): continue
        allc = {}
        time.sleep(6)
        res = search(q)[:8]
        for i, r in enumerate(res):
            fn = f"/tmp/claude-0/work/pro/photos/cand/{key}_{i}.jpg"
            try:
                open(fn, "wb").write(get(r["thumb"])); time.sleep(1)
                r["file"] = fn; allc[f"{key}_{i}"] = r
            except Exception as e: print("ERR", e)
        print(key, len(res), flush=True)
        old.update(allc); json.dump(old, open(db, "w"), indent=1)
