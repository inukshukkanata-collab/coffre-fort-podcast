"""Génère feed.xml pour Coffre-Fort. Usage: python3 build_feed.py <dossier_site> <url_base>
Le dossier contient cover.jpg, episodes/*.mp3 et episodes.json (liste: num, titre, description, date ISO, fichier)."""
import json, os, sys, subprocess, html
from email.utils import format_datetime
from datetime import datetime
site, base = sys.argv[1], sys.argv[2].rstrip('/')
eps = json.load(open(os.path.join(site, 'episodes.json'), encoding='utf-8'))
eps = [e for e in eps if not e.get('supprime')]  # épisodes purgés (voir outils/purge.py)
def dur(p):
    return int(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p])))
items = []
durees = {}
for e in sorted(eps, key=lambda e: e['num'], reverse=True):
    p = os.path.join(site, 'episodes', e['fichier']); d = dur(p); durees[e['num']] = d
    items.append(f'''<item><title>{html.escape(e["titre"])}</title><description>{html.escape(e["description"] + chr(10) + chr(10) + "Partager cet épisode : " + base + "/e/" + format(e["num"], "03d") + ".html")}</description>
<enclosure url="{base}/episodes/{e["fichier"]}" length="{os.path.getsize(p)}" type="audio/mpeg"/>
<guid isPermaLink="false">{e.get("guid", "coffre-fort-%03d" % e["num"])}</guid><pubDate>{format_datetime(datetime.fromisoformat(e["date"]))}</pubDate>
<content:encoded><![CDATA[<p>{html.escape(e["description"])}</p><p><a href="{base}/e/{e["num"]:03d}.html">Partager cet épisode</a></p>]]></content:encoded>
<itunes:duration>{d//60}:{d%60:02d}</itunes:duration><itunes:episode>{e["num"]}</itunes:episode><itunes:explicit>false</itunes:explicit></item>''')
feed = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel><title>Coffre-Fort</title><link>{base}/</link><language>fr-ca</language>
<atom:link href="{base}/feed.xml" rel="self" type="application/rss+xml"/>
<description>Podcast quotidien sur la construction d'une application de gestion de patrimoine 100 % locale sur Mac, avec un moteur de recommandation IA.

Écouter et partager les épisodes : {base}/</description>
<itunes:author>Coffre-Fort</itunes:author><itunes:image href="{base}/cover-v2.jpg"/><itunes:block>Yes</itunes:block>
<itunes:category text="Technology"/><itunes:explicit>false</itunes:explicit>
{chr(10).join(items)}
</channel></rss>'''
open(os.path.join(site, 'feed.xml'), 'w', encoding='utf-8').write(feed)
print('feed.xml:', len(eps), 'épisode(s)')

# Pages web de partage (index.html et e/NNN.html)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages import build_pages
build_pages(site, base, 'coffre-fort', eps, durees, '')
