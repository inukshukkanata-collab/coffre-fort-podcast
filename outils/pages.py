"""Génère les pages web de partage d'une émission (appelé par build_feed.py).

- <site>/index.html : tous les épisodes, avec lecteur, bouton « Partager » et sélection multiple.
  Un lien index.html?ep=3,5 n'affiche que les épisodes choisis (partage groupé).
- <site>/e/NNN.html : une page par épisode, avec aperçu (Open Graph) pour les messageries.
Le JavaScript et le CSS communs sont dans partage/ à la racine du dépôt.
"""
import html, json, os
from datetime import datetime

MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août',
        'septembre', 'octobre', 'novembre', 'décembre']

EMISSIONS = {
    'coffre-fort': dict(
        nom='Coffre-Fort', cover='cover-v2.jpg', noindex=True,
        resume="Podcast quotidien sur la construction d'une application de gestion de patrimoine "
               "100 % locale sur Mac, avec un moteur de recommandation IA.",
        couleurs='--fond:#111;--carte:#1c1c1c;--bord:#2c2c2c;--accent:#ff4d6a;--texte:#eee;--doux:#a8a8a8',
        autre=('Productiv\'IA', 'productivia/index.html')),
    'productivia': dict(
        nom="Productiv'IA", cover='cover.jpg', noindex=True,
        resume="Chaque jour, une fonctionnalité de Claude Pro et une de Copilot dans Microsoft 365 Premium, "
               "avec des cas pratiques complets. Sources officielles, prix au Canada, aucun prix inventé.",
        couleurs='--fond:#14102a;--carte:#1d1838;--bord:#2e2752;--accent:#f6a07a;--texte:#eee;--doux:#b3abd0',
        autre=('Coffre-Fort', '../index.html')),
    'dealia': dict(
        nom="Deal'IA", cover='cover.jpg', noindex=True,
        resume="Chaque matin, des outils d'IA récents présentés à travers des cas concrets pour le capital-investissement, "
               "les banquiers d'affaires, les administrateurs et les PDG de PME du lower mid market au Canada.",
        couleurs='--fond:#0b1622;--carte:#132233;--bord:#1f3448;--accent:#d8b45a;--texte:#eee;--doux:#9fb2c4',
        autre=('Coffre-Fort', '../index.html')),
    'derriere-lecran': dict(
        nom="Derrière l'écran", cover='cover.jpg', noindex=True,
        resume="Comment les réseaux sociaux sont conçus pour capter l'attention des ados, et ce qu'ils leur font vraiment. "
               "Une experte et un ado qui défend son usage, chaque affirmation sourcée.",
        couleurs='--fond:#120a26;--carte:#1c1436;--bord:#2e2450;--accent:#ff6080;--texte:#eee;--doux:#b5aed0',
        autre=('Coffre-Fort', '../index.html')),
    'localia': dict(
        nom="Local'IA", cover='cover.jpg', noindex=True,
        resume="Chaque matin, de quoi construire son assistant IA 100 % local sur Mac, au plus près de Claude, ChatGPT, "
               "Gemini et Copilot, sans que ses données quittent le Mac. Sources officielles, prix au Canada.",
        couleurs='--fond:#071a17;--carte:#0e2622;--bord:#1b3a34;--accent:#5fe0b5;--texte:#eee;--doux:#a3c4bc',
        autre=('Coffre-Fort', '../index.html')),
}

esc = lambda s: html.escape(str(s), quote=True)


def date_fr(iso):
    d = datetime.fromisoformat(iso)
    return f'{d.day} {MOIS[d.month - 1]} {d.year}'


def duree_fr(sec):
    return f'{round(sec / 60)} min'


def tete(em, titre, desc, url, image, racine, extra=''):
    robots = '<meta name="robots" content="noindex">' if em['noindex'] else ''
    return f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titre)}</title>{robots}
<meta name="description" content="{esc(desc)}">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_CA">
<meta property="og:site_name" content="{esc(em['nom'])}">
<meta property="og:title" content="{esc(titre)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(url)}"><meta property="og:image" content="{esc(image)}">
<meta name="twitter:card" content="summary">{extra}
<link rel="alternate" type="application/rss+xml" title="{esc(em['nom'])}" href="feed.xml">
<link rel="stylesheet" href="{racine}partage/style.css">
<style>:root{{{em['couleurs']}}}</style></head>'''


def carte(e, d, base, prefixe, cochable):
    num = e['num']
    url = f'{base}/e/{num:03d}.html'
    mp3 = f'{prefixe}episodes/{e["fichier"]}'
    case = (f'<label class="choix" title="Sélectionner"><input type="checkbox" value="{num}">'
            f'<span class="sr">Sélectionner l\'épisode {num}</span></label>') if cochable else ''
    sources = e.get('sources') or []
    src = ('<details class="sources"><summary>Sources</summary><ul>' + ''.join(
        f'<li><a href="{esc(s["url"])}" rel="noopener">{esc(s["titre"])}</a></li>' for s in sources)
        + '</ul></details>') if sources else ''
    lien_titre = f'<a href="{prefixe}e/{num:03d}.html">{esc(e["titre"])}</a>' if cochable else esc(e['titre'])
    return f'''<article class="ep" id="ep-{num}" data-num="{num}" data-titre="{esc(e['titre'])}" data-url="{esc(url)}">
<div class="ep-tete">{case}<div><h2>{lien_titre}</h2>
<p class="meta">{date_fr(e['date'])} · {duree_fr(d)}</p></div></div>
<p class="desc">{esc(e['description'])}</p>
<audio controls preload="none" src="{esc(mp3)}"></audio>
<div class="actions"><button type="button" class="btn principal partager-un">Partager</button>
<a class="btn" href="{esc(mp3)}" download>Télécharger le MP3</a></div>{src}</article>'''


def build_pages(site, base, cle, eps, durees, racine):
    """site : dossier de l'émission ; base : son URL publique ; cle : 'coffre-fort', 'productivia', 'dealia', 'derriere-lecran' ou 'localia' ;
    durees : {num: secondes} ; racine : chemin relatif du dossier vers la racine du dépôt ('' ou '../')."""
    em = EMISSIONS[cle]
    base = base.rstrip('/')
    image = f'{base}/{em["cover"]}'
    eps = sorted(eps, key=lambda e: e['num'], reverse=True)
    config = esc(json.dumps({'emission': em['nom'], 'base': base}, ensure_ascii=False))

    # Page de l'émission
    cartes = '\n'.join(carte(e, durees[e['num']], base, '', True) for e in eps)
    page = tete(em, em['nom'], em['resume'], f'{base}/', image, racine) + f'''
<body data-config="{config}">
<header class="entete"><img src="{em['cover']}" alt="" width="120" height="120">
<div><h1>{esc(em['nom'])}</h1><p>{esc(em['resume'])}</p></div></header>
<div class="bandeau-selection" hidden><p></p><a class="btn" href="index.html">Voir tous les épisodes</a></div>
<div class="barre-outils"><p class="aide">Cochez un ou plusieurs épisodes pour les partager ensemble.</p>
<button type="button" class="btn lien tout-cocher">Tout sélectionner</button></div>
<main>
{cartes}
</main>
<footer><p>Flux RSS (Apple Podcasts, « Suivre une émission par URL ») :<br><code>{esc(base)}/feed.xml</code></p>
<p>Autre émission : <a href="{em['autre'][1]}">{esc(em['autre'][0])}</a></p></footer>
<div class="barre-partage" hidden><span class="compte"></span>
<button type="button" class="btn lien tout-decocher">Effacer</button>
<button type="button" class="btn principal partager-selection">Partager la sélection</button></div>
<script src="{racine}partage/partage.js"></script></body></html>'''
    open(os.path.join(site, 'index.html'), 'w', encoding='utf-8').write(page)

    # Une page par épisode
    os.makedirs(os.path.join(site, 'e'), exist_ok=True)
    for e in eps:
        num = e['num']
        mp3_abs = f'{base}/episodes/{e["fichier"]}'
        titre = f'{em["nom"]} · {e["titre"]}'
        extra = (f'\n<meta property="og:audio" content="{esc(mp3_abs)}">'
                 f'<meta property="og:audio:type" content="audio/mpeg">')
        page = tete(em, titre, e['description'], f'{base}/e/{num:03d}.html', image, '../' + racine, extra) + f'''
<body data-config="{config}">
<header class="entete petit"><a href="../index.html"><img src="../{em['cover']}" alt="" width="72" height="72"></a>
<div><p class="surtitre"><a href="../index.html">{esc(em['nom'])}</a></p></div></header>
<main>
{carte(e, durees[num], base, '../', False)}
</main>
<footer><p><a href="../index.html">Tous les épisodes de {esc(em['nom'])}</a></p></footer>
<script src="../{racine}partage/partage.js"></script></body></html>'''
        open(os.path.join(site, 'e', f'{num:03d}.html'), 'w', encoding='utf-8').write(page)
    print('pages :', len(eps), 'épisode(s) + index.html')
