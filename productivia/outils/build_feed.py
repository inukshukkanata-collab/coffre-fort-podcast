"""Génère feed.xml pour Productiv'IA (émission distincte de Coffre-Fort).
Usage : python3 outils/build_feed.py <dossier productivia> <url_base>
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
<guid isPermaLink="false">{e.get("guid", "productivia-r3-%03d" % e["num"])}</guid><pubDate>{format_datetime(datetime.fromisoformat(e["date"]))}</pubDate>
<itunes:duration>{d}</itunes:duration><itunes:episode>{e["num"]}</itunes:episode><itunes:episodeType>full</itunes:episodeType><itunes:explicit>false</itunes:explicit></item>''')
desc = ("Chaque matin, jusqu'à cinq nouveaux outils ou fonctionnalités d'IA pour la productivité personnelle, "
        "en priorité Claude Pro et Copilot dans Microsoft 365 Premium, présentés à travers des cas pratiques complets "
        "et un pas à pas pour essayer le soir même. Sources officielles, date de lancement, disponibilité et prix au Canada, "
        "aucun prix inventé, et un verdict pour chaque élément : à tester, à surveiller ou pas prioritaire.")
desc += f"\n\nÉcouter et partager les épisodes : {base}/"
feed = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel><title>Productiv'IA</title><link>{base}/</link><language>fr</language>
<atom:link href="{base}/feed.xml" rel="self" type="application/rss+xml"/>
<description>{html.escape(desc)}</description><itunes:summary>{html.escape(desc)}</itunes:summary>
<itunes:subtitle>Nouveautés IA pour la productivité : cas pratiques, sources vérifiées</itunes:subtitle>
<itunes:author>Productiv'IA</itunes:author><itunes:image href="{base}/cover.jpg"/>
<image><url>{base}/cover.jpg</url><title>Productiv'IA</title><link>{base}/</link></image>
<itunes:category text="Technology"/><itunes:category text="Business"/>
<itunes:explicit>false</itunes:explicit><itunes:type>episodic</itunes:type>
{chr(10).join(items)}
</channel></rss>'''
open(os.path.join(site, 'feed.xml'), 'w', encoding='utf-8').write(feed)
# Flux privé (itunes:block) à une adresse jamais soumise à Podcasts Connect : s'abonner par URL dans Apple Podcasts
prive = feed.replace(f'{base}/feed.xml', f'{base}/prive.xml').replace('<itunes:author>', '<itunes:block>Yes</itunes:block><itunes:author>', 1)
open(os.path.join(site, 'prive.xml'), 'w', encoding='utf-8').write(prive)
print('feed.xml :', len(eps), 'épisode(s)')

# Pages web de partage (index.html et e/NNN.html)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'outils'))
from pages import build_pages
build_pages(site, base, 'productivia', eps, durees, '../')
