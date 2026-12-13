"""Génère feed.xml pour Local'IA (cinquième émission : un assistant IA 100 % local sur Mac).
Usage : python3 outils/build_feed.py <dossier localia> <url_base>
Le dossier contient cover.jpg, episodes/*.mp3, episodes.json
(liste : num, titre, description, date ISO, fichier, sources [liste de {titre, url}])."""
import json, os, sys, subprocess, html
from email.utils import format_datetime
from datetime import datetime
site, base = sys.argv[1], sys.argv[2].rstrip('/')
eps = json.load(open(os.path.join(site, 'episodes.json'), encoding='utf-8'))
eps = [e for e in eps if not e.get('supprime')]  # épisodes purgés (voir outils/purge.py)
def dur(p):
    return int(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p])))
def cdata(s):
    return '<![CDATA[' + s.replace(']]>', ']]]]><![CDATA[>') + ']]>'
items = []
durees = {}
for e in sorted(eps, key=lambda e: e['num'], reverse=True):
    p = os.path.join(site, 'episodes', e['fichier']); d = dur(p); durees[e['num']] = d
    src = e.get('sources', [])
    part = f"{base}/e/{e['num']:03d}.html"
    txt = e['description'] + f'\n\nPartager cet épisode : {part}' + ('\n\nSources :\n' + '\n'.join(f"- {s['titre']} : {s['url']}" for s in src) if src else '')
    rich = '<p>' + html.escape(e['description']) + '</p>' + f'<p><a href="{part}">Partager cet épisode</a></p>' + (
        '<p>Sources :</p><ul>' + ''.join(f'<li><a href="{html.escape(s["url"])}">{html.escape(s["titre"])}</a></li>' for s in src) + '</ul>' if src else '')
    items.append(f'''<item><title>{html.escape(e["titre"])}</title>
<description>{html.escape(txt)}</description><content:encoded>{cdata(rich)}</content:encoded>
<itunes:summary>{html.escape(e["description"])}</itunes:summary>
<enclosure url="{base}/episodes/{e["fichier"]}" length="{os.path.getsize(p)}" type="audio/mpeg"/>
<guid isPermaLink="false">{e.get("guid", "localia-%03d" % e["num"])}</guid><pubDate>{format_datetime(datetime.fromisoformat(e["date"]))}</pubDate>
<itunes:duration>{d}</itunes:duration><itunes:episode>{e["num"]}</itunes:episode><itunes:episodeType>full</itunes:episodeType><itunes:explicit>false</itunes:explicit></item>''')
desc = ("Chaque matin, de quoi construire son propre assistant IA qui tourne entièrement sur son Mac : "
        "modèles ouverts, logiciels, matériel, recherche web sans fuite de données, mémoire, documents, voix et agents. "
        "Nouveautés des six derniers mois, astuces et pas à pas, pour se rapprocher du meilleur de Claude, ChatGPT, Gemini et Copilot "
        "sans que ses données quittent le Mac. Sources officielles, prix au Canada, aucun chiffre inventé, un verdict pour chaque élément.")
desc += f"\n\nÉcouter et partager les épisodes : {base}/"
feed = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel><title>Local'IA</title><link>{base}/</link><language>fr</language>
<atom:link href="{base}/feed.xml" rel="self" type="application/rss+xml"/>
<description>{html.escape(desc)}</description><itunes:summary>{html.escape(desc)}</itunes:summary>
<itunes:subtitle>Construire son assistant IA 100 % local sur Mac</itunes:subtitle>
<itunes:author>Local'IA</itunes:author><itunes:image href="{base}/cover.jpg"/><itunes:block>Yes</itunes:block>
<image><url>{base}/cover.jpg</url><title>Local'IA</title><link>{base}/</link></image>
<itunes:category text="Technology"/>
<itunes:explicit>false</itunes:explicit><itunes:type>episodic</itunes:type>
{chr(10).join(items)}
</channel></rss>'''
open(os.path.join(site, 'feed.xml'), 'w', encoding='utf-8').write(feed)
print('feed.xml :', len(eps), 'épisode(s)')

# Pages web de partage (index.html et e/NNN.html)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'outils'))
from pages import build_pages
build_pages(site, base, 'localia', eps, durees, '../')
