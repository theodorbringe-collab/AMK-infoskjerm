"""Henter overskrifter fra nyhetsstrømmene og skriver nyheter.json for infoskjermen.

Bare tittel, tid, kilde og lenke lagres. Feiler én kilde, beholdes de andre.
"""
import json
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone

KILDER = [
    ("BA", "https://www.ba.no/service/rss"),
    ("BT", "https://www.bt.no/rss.xml"),
    ("NRK", "https://www.nrk.no/vestland/toppsaker.rss"),
]
PER_KILDE = 8


def hent(kilde, url):
    req = urllib.request.Request(url, headers={"User-Agent": "AMK-infoskjerm (GitHub Actions)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        rot = ET.fromstring(r.read())
    saker = []
    for item in rot.iter("item"):
        tittel = (item.findtext("title") or "").strip()
        if not tittel:
            continue
        tid = None
        dato = item.findtext("pubDate")
        if dato:
            try:
                tid = parsedate_to_datetime(dato).astimezone(timezone.utc).isoformat()
            except (TypeError, ValueError):
                pass
        saker.append({"kilde": kilde, "tittel": tittel, "tid": tid, "lenke": (item.findtext("link") or "").strip()})
        if len(saker) >= PER_KILDE:
            break
    return saker


alle = []
for kilde, url in KILDER:
    try:
        alle += hent(kilde, url)
    except Exception as e:  # én kilde nede skal ikke stoppe de andre
        print(f"{kilde}: {e}")

if not alle:
    raise SystemExit("Fikk ingen nyheter fra noen kilde")

alle.sort(key=lambda s: s["tid"] or "", reverse=True)
with open("nyheter.json", "w", encoding="utf-8") as f:
    json.dump({"saker": alle}, f, ensure_ascii=False, indent=1)
print(f"Lagret {len(alle)} saker")
