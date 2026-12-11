"""Purge des épisodes anciens, sur accord de l'auditeur (une demande par épisode).

  python3 outils/purge.py liste [suivi.json]       -> épisodes diffusés il y a 5 jours ou plus, ni gardés, ni déjà demandés, ni supprimés (JSON).
                                                     suivi.json (facultatif) : {"coffre-fort-3": "demande" | "garder", ...} tenu hors du dépôt.
  python3 outils/purge.py demande  <emission> <num> -> note qu'une demande a été envoyée (pour ne pas redemander)
  python3 outils/purge.py garder   <emission> <num> -> l'auditeur garde l'épisode (plus jamais proposé)
  python3 outils/purge.py supprimer <emission> <num> -> retire le MP3 et la page de partage, marque l'épisode « supprime », régénère flux et pages

<emission> : coffre-fort, productivia ou dealia. L'entrée reste dans episodes.json (numérotation et historique préservés) ;
build_feed.py ignore les entrées marquées « supprime ». Les scripts et sources texte sont conservés.
"""
import json, os, subprocess, sys
from datetime import datetime, timedelta, timezone

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://inukshukkanata-collab.github.io/coffre-fort-podcast'
EM = {
    'coffre-fort': dict(dossier=RACINE, indent=2, nom='Coffre-Fort', base=BASE,
                        build=['python3', 'outils/build_feed.py', '.', BASE]),
    'productivia': dict(dossier=os.path.join(RACINE, 'productivia'), indent=1, nom="Productiv'IA", base=BASE + '/productivia',
                        build=['python3', 'outils/build_feed.py', '.', BASE + '/productivia']),
    'dealia': dict(dossier=os.path.join(RACINE, 'dealia'), indent=1, nom="Deal'IA", base=BASE + '/dealia',
                        build=['python3', 'outils/build_feed.py', '.', BASE + '/dealia']),
}
JOURS = 5


def charger(cle):
    p = os.path.join(EM[cle]['dossier'], 'episodes.json')
    return p, json.load(open(p, encoding='utf-8'))


def ecrire(cle, p, eps):
    # Garde l'indentation actuelle du fichier (les tâches de production peuvent la changer).
    lignes = open(p, encoding='utf-8').read().splitlines()
    indent = len(lignes[1]) - len(lignes[1].lstrip(' ')) if len(lignes) > 1 and lignes[1].strip() else EM[cle]['indent']
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(eps, f, ensure_ascii=False, indent=indent)
        f.write('\n')


def trouver(eps, num):
    for e in eps:
        if e['num'] == num:
            return e
    sys.exit(f'épisode {num} introuvable')


def aujourdhui():
    return datetime.now(timezone.utc).date().isoformat()


def liste(suivi=None):
    deja = json.load(open(suivi, encoding='utf-8')) if suivi and os.path.exists(suivi) else {}
    limite = datetime.now(timezone.utc) - timedelta(days=JOURS)
    out = []
    for cle, em in EM.items():
        _, eps = charger(cle)
        for e in eps:
            if e.get('supprime') or e.get('garder') or e.get('demande_purge') or f"{cle}-{e['num']}" in deja:
                continue
            if datetime.fromisoformat(e['date']) <= limite:
                out.append({'emission': cle, 'nom': em['nom'], 'num': e['num'], 'titre': e['titre'],
                            'date': e['date'][:10], 'page': f"{em['base']}/e/{e['num']:03d}.html"})
    print(json.dumps(out, ensure_ascii=False, indent=1))


def marquer(cle, num, champ):
    p, eps = charger(cle)
    trouver(eps, num)[champ] = aujourdhui() if champ != 'garder' else True
    ecrire(cle, p, eps)
    print(f'{EM[cle]["nom"]} {num} : {champ}')


def supprimer(cle, num):
    em = EM[cle]
    p, eps = charger(cle)
    e = trouver(eps, num)
    if e.get('supprime'):
        print('déjà supprimé'); return
    for f in (os.path.join(em['dossier'], 'episodes', e['fichier']), os.path.join(em['dossier'], 'e', f'{num:03d}.html')):
        if os.path.exists(f):
            os.remove(f)
    e['supprime'] = aujourdhui()
    e.pop('garder', None)
    ecrire(cle, p, eps)
    subprocess.check_call(em['build'], cwd=em['dossier'])
    print(f'{em["nom"]} {num} supprimé')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['liste']:
        liste(a[1] if len(a) > 1 else None)
    elif len(a) == 3 and a[0] in ('demande', 'garder', 'supprimer') and a[1] in EM:
        cle, num = a[1], int(a[2])
        {'demande': lambda: marquer(cle, num, 'demande_purge'), 'garder': lambda: marquer(cle, num, 'garder'),
         'supprimer': lambda: supprimer(cle, num)}[a[0]]()
    else:
        sys.exit(__doc__)
