# Productiv'IA, épisode 12 : fiches d'analyse et sources

Recherche faite le 2 décembre 2026, vers 6 h (heure de l'Est). Cinquième des six épisodes de la journée.
**Épisode d'approfondissement annoncé à l'antenne** : les compétences personnalisées de Claude, déjà présentées à l'épisode 5. Tous les cas pratiques sont nouveaux.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé.

## Sources officielles lues
- Anthropic, « How to create custom skills » (30 oct. 2026) : https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- Anthropic, « Use skills in Claude » : https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Anthropic, « Schedule recurring tasks in Claude Cowork » (compétences accessibles aux tâches planifiées) : https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork

## Cas pratiques (tous nouveaux)
1. « ma-plume » : guide de style en français québécois (description ciblée sur les textes à envoyer).
2. « tuteur-devoirs » : aide aux devoirs de 4e année sans donner la réponse.
3. « contacts-propres » : nettoyage d'une liste C S V de chorale avec un script Python écrit par Claude.
4. « club-lecture » : fiche mensuelle qui s'appuie sur « ma-plume » (compétences qui s'enchaînent).
5. « recus-impots » : classement des reçus pour la déclaration de revenus, sans calcul de crédit (cas finances ; CA : 45 + 60 + 115 = 220 $).
6. Bonus : « prep-rendez-vous » : fiche de rendez-vous médical, sans diagnostic.

## Fiche : compétences personnalisées (mise à jour par rapport à l'épisode 5)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Custom skills, Anthropic |
| 2 | Nouveauté | Rappel ; détails nouveaux à l'antenne : divulgation progressive, scripts et paquets, compétences qui s'appuient les unes sur les autres, compétences dans les compléments Microsoft 365 via « / », gestion (télécharger, supprimer) (FV) |
| 3 | Date | Page du 30 oct. 2026 (FV) |
| 4 | Problème résolu | Répéter ses consignes et sa méthode à chaque conversation |
| 5 | Cible | Toutes les offres, exécution de code activée (FV) |
| 6 | Cas concrets | Voir ci-dessus |
| 7 | Avant / après | Corrections répétées / règles appliquées automatiquement |
| 8 | Maturité | Disponible (FV) |
| 9 | Géographie | Aucune restriction mentionnée (NT) ; HY : Canada et France |
| 10 | Plateformes | Web, bureau, Claude Code, Cowork ; compléments Excel, PowerPoint, Word, Outlook (FV) ; disponibilité des compléments sur Pro et avec Microsoft 365 grand public : IN ; mobile : NT |
| 11 | Intégrations | Tâches planifiées (FV) ; paquets PyPI et npm (FV) |
| 12 | Prix | Inclus ; prix Pro au Canada : non vérifié au moment de l'enregistrement |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites gratuites | NT |
| 15 | Sécurité | Risques principaux : injection d'instructions et exfiltration de données ; sources de confiance seulement ; pas de clés ni de mots de passe ; prudence avec les scripts (FV) |
| 16 | Confidentialité | Information de sécurité non trouvée dans les sources publiques consultées (au-delà des réglages habituels) |
| 17 | Entraînement | NT |
| 18 | Stockage | Dans le compte ; non migrées vers une organisation (FV) |
| 19 | Conformité | NT |
| 20 | Limites techniques | Nom ≤ 64 caractères, description ≤ 200 ; zip avec le dossier à la racine ; taille maximale non chiffrée (FV / NT) |
| 21 | Limites opérationnelles | Nombre maximal de compétences NT ; descriptions qui se chevauchent (HY) |
| 22 | Risques | Script téléchargé malveillant ; données d'enfants ou de santé (HY) |
| 23 | Apprentissage | Faible à moyen |
| 24 | Intérêt | Élevé |
| 25 | Verdict | **À TESTER** (inchangé) |
