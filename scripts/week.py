#!/usr/bin/env python3
"""Plan de la semaine (livraison du mardi soir) : 7 vidéos, du mercredi au mardi suivant.

Usage : python3 scripts/week.py [AAAA-MM-JJ du 1er jour]   (défaut : le prochain mercredi)
Sortie JSON : liste de 7 jours {date, jour, num, idea, subject_tags, subject_images, pool, credits, format}
format suggéré : alternance « narre » / « citation » (la tâche peut changer la répartition d'après les stats).
"""
import datetime, json, subprocess, sys, os
from zoneinfo import ZoneInfo
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
if len(sys.argv) > 1: start = datetime.date.fromisoformat(sys.argv[1])
else:
    today = datetime.datetime.now(ZoneInfo("Europe/Paris")).date()
    start = today + datetime.timedelta(days=(2 - today.weekday()) % 7 or 7)
out = []
for i in range(7):
    d = start + datetime.timedelta(days=i)
    j = json.loads(subprocess.check_output([sys.executable, os.path.join(here, "scripts/today.py"), d.isoformat()]))
    j.pop("by_tag", None)
    j.update(date=d.isoformat(), jour=JOURS[d.weekday()], format="citation" if i % 2 == 0 else "narre")
    out.append(j)
print(json.dumps(out, ensure_ascii=False, indent=1))
