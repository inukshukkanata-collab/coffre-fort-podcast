# Productiv'IA — Épisode 10 : Les tâches planifiées de Claude, cinq cas pratiques

*Podcast quotidien : chaque jour, de nouvelles fonctionnalités d'IA pour la productivité personnelle, avec des cas pratiques, analysées à partir de sources officielles.*
*Animateurs : Antoine et Camille. Enregistré le 2 décembre 2026. Sources : voir `sources/episode-010.md`.*

---

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA. Je suis Antoine.

CAMILLE: Et moi, Camille. Troisième épisode de notre journée spéciale. Et celui-ci est un peu différent : c'est un épisode d'approfondissement, entièrement consacré aux cas pratiques.

ANTOINE: On l'annonce clairement : pas de nouveauté de la semaine ici. On revient sur une fonction qu'on a présentée brièvement à l'épisode trois, en parlant de Cowork : les tâches planifiées de Claude. Et cette fois, on prend le temps. Cinq cas pratiques, tous nouveaux, aucun déjà raconté dans l'émission.

CAMILLE: Pourquoi cette fonction en particulier ?

ANTOINE: Parce que c'est la plus sous-utilisée de l'offre Pro, à notre avis. On demande à Claude des choses une par une, alors qu'il peut travailler seul, à heure fixe, même quand l'ordinateur est fermé.

CAMILLE: La méthode, toujours la même : la source officielle, ici l'article d'aide d'Anthropic sur les tâches récurrentes dans Cowork, nos étiquettes dites à voix haute, et pour chaque cas, la situation, la demande exacte, le résultat attendu, la vérification et le piège.

## Les bases, vérifiées

CAMILLE: Avant les cas, un rappel des bases. Antoine, qui y a droit ?

ANTOINE: Fait vérifié : les tâches planifiées sont offertes sur toutes les offres payantes : Pro, Max, Ultra, Team et Enterprise. Pas sur l'offre gratuite. Sur le web et sur mobile, Cowork est disponible pour Pro, Max, Ultra et Team, et sur Enterprise quand un propriétaire l'active.

CAMILLE: Comment on crée une tâche ?

ANTOINE: Il y a deux façons, selon l'interface. Fait vérifié : dans la nouvelle expérience de Claude, celle où la zone de saisie n'affiche plus les choix « Chat » et « Cowork », vous décrivez simplement la tâche et sa fréquence dans n'importe quelle conversation. Claude vous pose quelques questions, vous propose un nom, un horaire et des instructions, et vous cliquez sur « Planifier ».

CAMILLE: Et l'autre façon ?

ANTOINE: Fait vérifié : dans Cowork, vous cliquez sur « Planifiées » dans la barre latérale, puis « Nouvelle tâche ». Ensuite, soit « Créer avec Claude », qui vous guide par des questions à choix multiples, soit « Configurer manuellement ». Le formulaire manuel demande un nom, les instructions, le mode d'approbation, la fréquence, et en option le modèle et un dossier.

CAMILLE: Les fréquences possibles ?

ANTOINE: Fait vérifié : toutes les heures, tous les jours, toutes les semaines, les jours de semaine, ou manuellement. Et on peut lancer une tâche à la demande. Pas d'option du type « le premier lundi du mois » dans la liste officielle.

CAMILLE: Retiens ça, on y reviendra dans un cas. Et le point qui change tout ?

ANTOINE: Fait vérifié, je traduis : « Les tâches planifiées s'exécutent à distance, elles tournent donc selon leur cadence même quand votre ordinateur est en veille ou que l'application Claude Desktop est fermée. » Et les tâches créées sur votre ordinateur, sur les offres Pro, Max et Ultra, sont déplacées automatiquement dans le nuage.

CAMILLE: Et l'exception ?

ANTOINE: Si vous choisissez un dossier de votre ordinateur, l'option « Exiger cet ordinateur » s'active, et la tâche ne tourne que si l'ordinateur est éveillé et Claude Desktop ouvert. Incertitude : l'article précise que cette option est offerte aux organisations qui ont activé l'accès à l'ordinateur ; pour un abonné Pro individuel, ce n'est pas clair. Notre conseil : pour vos tâches planifiées, travaillez avec des connecteurs comme Google Drive ou Gmail plutôt qu'avec un dossier local.

CAMILLE: Où voit-on les résultats ?

ANTOINE: Fait vérifié : chaque exécution est une session Cowork à part entière. Vous consultez les exécutions passées et à venir dans « Planifiées », dans la barre latérale. Et vous pouvez modifier les instructions, la cadence ou le mode d'approbation, mettre en pause, reprendre, supprimer.

CAMILLE: Et les connecteurs ?

ANTOINE: Fait vérifié : une tâche planifiée a les mêmes capacités qu'une tâche Cowork ordinaire, avec vos connecteurs, vos compétences et vos plugins. Mais attention : si un outil de connecteur est réglé sur « Toujours demander », la tâche peut attendre votre réponse, ou se terminer sans l'outil. Et les comptes reliés de Personal Finance ne sont pas utilisables dans les tâches planifiées.

CAMILLE: Ce qu'on ne sait pas ?

ANTOINE: Non trouvé dans l'article : ce qui se passe si une exécution est manquée, s'il y a des notifications, et s'il existe une limite au nombre de tâches. On ne va pas inventer.

## Cas 1 : la veille d'offres d'emploi

CAMILLE: Premier cas ?

ANTOINE: La veille d'offres d'emploi. La situation : vous cherchez un poste de conseillère en communication, à Québec ou en télétravail, sans être pressée. Vous ne voulez pas passer vos soirées sur les sites d'emploi, mais vous ne voulez rien rater.

CAMILLE: Avant ?

ANTOINE: Avant, vous vous abonnez à des alertes sur trois sites, vous recevez quarante courriels par semaine, dont trente-cinq hors sujet, et vous finissez par ne plus les ouvrir.

CAMILLE: Et après ? La demande exacte ?

ANTOINE: Dans une conversation, en langage naturel : « Tous les lundis et jeudis à sept heures, cherche sur le web les nouvelles offres d'emploi de conseillère ou conseiller en communication à Québec, ou en télétravail au Canada, publiées depuis la dernière exécution. Garde seulement celles qui demandent entre trois et huit ans d'expérience et qui indiquent un salaire ou une échelle salariale. Pour chacune : titre, employeur, lieu, salaire, date limite, lien. Classe-les de la plus pertinente à la moins pertinente pour le profil décrit dans mon document de projet, et signale les offres dont la date limite est dans moins de sept jours. »

CAMILLE: Lundi et jeudi : mais la liste officielle ne propose pas « deux jours par semaine » !

ANTOINE: Bien vu. C'est exactement le piège de fréquence. Deux solutions : créer deux tâches hebdomadaires, une le lundi et une le jeudi. Ou une tâche les jours de semaine, avec l'instruction « ne fais rien les mardis, mercredis et vendredis ». La première est plus propre. Quand Claude vous propose l'horaire avant de planifier, vérifiez qu'il a bien compris.

CAMILLE: « Publiées depuis la dernière exécution » : comment Claude sait-il quand était la dernière exécution ?

ANTOINE: Hypothèse : il peut s'appuyer sur la date du jour et la fréquence. Pour plus de fiabilité, écrivez plutôt « publiées dans les quatre derniers jours », ce qui couvre l'intervalle entre lundi et jeudi. Vous aurez quelques doublons, mais aucun trou.

CAMILLE: La vérification ?

ANTOINE: Les deux premières semaines, comparez le résultat avec une recherche manuelle sur un site d'emploi. Si Claude rate systématiquement un site important, ajoutez-le explicitement dans les instructions.

CAMILLE: Le piège ?

ANTOINE: Le salaire. Beaucoup d'offres n'en indiquent pas. Si vous filtrez trop strictement, vous perdez de bonnes offres. Variante : « Garde aussi les offres sans salaire, mais place-les en fin de liste. »

## Cas 2 : le briefing du matin

CAMILLE: Deuxième cas ?

ANTOINE: Le briefing du matin. L'article d'Anthropic donne l'exemple des briefings quotidiens. Notre version personnelle : la situation, vous jonglez entre votre travail, les activités des enfants et un projet de rénovation. Chaque matin, vous ouvrez votre courriel et votre agenda, et vous perdez vingt minutes à reconstituer la journée.

CAMILLE: La préparation ?

ANTOINE: Il faut avoir connecté Gmail et Google Agenda, ou les connecteurs Microsoft équivalents, à Claude. Et régler leurs outils de lecture pour qu'ils ne demandent pas d'autorisation à chaque fois, sinon la tâche risque d'attendre votre réponse, comme on l'a dit. Par contre, gardez « Toujours demander » pour tout ce qui envoie ou supprime.

CAMILLE: La demande exacte ?

ANTOINE: « Les jours de semaine à six heures trente, prépare mon briefing du matin. Un : mes rendez-vous de la journée, avec l'heure de départ conseillée si un lieu est indiqué. Deux : les courriels reçus depuis hier dix-huit heures qui demandent une réponse de ma part, en une ligne chacun, triés par urgence. Trois : les courriels de l'école ou du service de garde, à part. Quatre : une seule phrase sur ce qui me semble le plus important aujourd'hui. Ne réponds à aucun courriel et n'envoie rien. »

CAMILLE: « Ne réponds à aucun courriel et n'envoie rien » : c'est important ?

ANTOINE: C'est la phrase la plus importante. Une tâche planifiée tourne sans vous. Dites explicitement ce qu'elle n'a pas le droit de faire, en plus de régler le mode d'approbation.

CAMILLE: Le résultat attendu ?

ANTOINE: À six heures trente, une session Cowork vous attend avec votre briefing. Vous l'ouvrez avec votre café.

CAMILLE: La vérification ?

ANTOINE: La première semaine, comparez chaque matin le briefing avec votre boîte de réception. Les erreurs typiques : un courriel important classé « pour information », ou une invitation d'agenda non acceptée oubliée.

CAMILLE: Le piège ?

ANTOINE: L'heure de départ conseillée. Claude n'a pas forcément l'état de la circulation en temps réel. Et un deuxième piège, plus subtil : la dépendance. Si vous ne lisez plus vos courriels et que le briefing rate un message urgent, c'est vous qui en subissez les conséquences. Continuez de jeter un œil à votre boîte au moins une fois par jour.

## Cas 3 : le classement hebdomadaire des documents

CAMILLE: Troisième cas ?

ANTOINE: Le classement des documents. L'article cite l'organisation de fichiers parmi les exemples. La situation : vous avez dans Google Drive un dossier « À classer » où tombent les factures, les bulletins scolaires, les garanties d'appareils, les formulaires signés. Il déborde.

CAMILLE: Avant ?

ANTOINE: Avant, une fois par an, un dimanche pluvieux, vous passez trois heures à tout ranger.

CAMILLE: La demande exacte ?

ANTOINE: « Tous les vendredis à vingt heures, examine les nouveaux fichiers du dossier Google Drive nommé À classer. Pour chacun, propose un nouveau nom au format année, mois, jour, type de document, émetteur, et le sous-dossier de destination parmi : Maison, Voiture, Santé, École, Garanties, Impôts. Ne déplace et ne renomme rien. Présente la liste de tes propositions dans un tableau, et signale les documents que tu n'arrives pas à classer. »

CAMILLE: Encore une fois, tu lui interdis d'agir.

ANTOINE: Oui, les premières semaines. C'est la méthode de la confiance progressive. Semaines un à quatre : il propose, vous appliquez vous-même. Si ses propositions sont justes à quatre-vingt-quinze pour cent, vous modifiez la tâche pour qu'il renomme lui-même, mais sans déplacer. Puis, plus tard, éventuellement, qu'il déplace aussi.

CAMILLE: Est-ce que le connecteur Google Drive permet de renommer et déplacer ?

ANTOINE: Incertitude. L'article sur les tâches planifiées ne détaille pas les outils de chaque connecteur. Vérifiez dans les réglages du connecteur quels outils sont disponibles et quelles autorisations ils demandent.

CAMILLE: La vérification ?

ANTOINE: Ouvrez trois documents au hasard et vérifiez la date et l'émetteur proposés. La date d'un document, ce n'est pas la date du fichier. Une facture de mars numérisée en juin doit être classée en mars.

CAMILLE: Le piège ?

ANTOINE: Les documents sensibles. Un formulaire médical ou un bulletin scolaire, une fois dans le dossier, est lu par Claude à chaque exécution. Si vous ne voulez pas qu'un type de document soit lu, ne le déposez pas dans ce dossier.

## Cas 4 : l'apprentissage en continu

CAMILLE: Quatrième cas, côté apprentissage ?

ANTOINE: Le cours d'espagnol quotidien. La situation : vous partez au Mexique en avril, et vous voulez réactiver votre espagnol de niveau débutant, dix minutes par jour.

CAMILLE: Avant ?

ANTOINE: Avant, vous téléchargez une application de langue, vous tenez douze jours, et vous abandonnez parce que les exercices ne correspondent pas à votre voyage.

CAMILLE: La demande exacte ?

ANTOINE: « Les jours de semaine à dix-huit heures, prépare ma leçon d'espagnol de dix minutes pour un voyage au Mexique, niveau débutant. Chaque leçon : un thème pratique différent, comme le restaurant, la pharmacie, l'autobus, l'hôtel ; dix mots ou expressions avec leur prononciation approximative en français ; un mini-dialogue ; et un quiz de cinq questions avec les réponses à la fin. Le vendredi, fais une révision des quatre leçons de la semaine. Varie les thèmes et ne répète pas un thème déjà traité dans les leçons précédentes. »

CAMILLE: « Ne répète pas un thème déjà traité » : est-ce que Claude se souvient des leçons précédentes ?

ANTOINE: Incertitude. Chaque exécution est une session séparée. La mémoire de Claude fonctionne dans Cowork depuis la mise à jour du vingt-cinq août, d'après les notes de version, mais on ne sait pas si une tâche planifiée relit les sessions précédentes. Notre solution : préparez dans l'instruction la liste complète des vingt thèmes, et demandez à Claude de suivre l'ordre de la liste selon la date. Plus de doute.

CAMILLE: Astucieux. Le résultat attendu ?

ANTOINE: Chaque soir, une leçon prête. Et vous pouvez la faire à voix haute avec Claude sur l'iPhone, ou même sur la montre, comme dans l'épisode de ce matin.

CAMILLE: La vérification ?

ANTOINE: Pour la prononciation et les tournures mexicaines, comparez avec une source spécialisée de temps en temps. Claude peut proposer un espagnol d'Espagne là où le Mexique utilise un autre mot.

CAMILLE: Le piège ?

ANTOINE: L'accumulation. Si vous ne faites pas vos leçons, elles s'empilent, et ça décourage. Mettez la tâche en pause pendant vos semaines chargées. C'est un bouton, il faut s'en servir.

## Cas 5 : la revue mensuelle des abonnements

CAMILLE: Cinquième et dernier cas : le cas finances de l'épisode, si je ne m'abuse.

ANTOINE: Oui, le seul. Rappel : ce n'est pas un conseil financier personnalisé. La situation : vous avez l'impression de payer pour des abonnements oubliés : une application de méditation, un service de diffusion en continu, un stockage en ligne.

CAMILLE: Et Personal Finance n'est pas utilisable ici, de toute façon.

ANTOINE: Exact, et il n'est disponible qu'aux États-Unis. Donc on passe par les courriels. La demande exacte : « Tous les lundis à huit heures, regarde dans Gmail les courriels de la semaine précédente qui confirment un paiement, un renouvellement ou un essai gratuit qui se termine. Tiens une liste : service, montant, devise, fréquence, date du prochain renouvellement si elle est indiquée. Signale en premier les essais gratuits qui se terminent dans les quatorze prochains jours. Ne clique sur aucun lien et ne te désabonne de rien. »

CAMILLE: Hebdomadaire, et non mensuel ?

ANTOINE: Oui, à cause du piège de fréquence : pas d'option mensuelle dans la liste officielle. Et c'est mieux : un essai gratuit de sept jours passerait entre les mailles d'une revue mensuelle.

CAMILLE: Le résultat attendu ?

ANTOINE: Chaque lundi, une courte liste. Et une fois par mois, vous demandez dans une conversation normale le total. Calcul, sur un exemple fictif : quatre abonnements à neuf dollars quatre-vingt-dix-neuf par mois, ça fait près de quarante dollars par mois, soit environ quatre cent quatre-vingts dollars par an.

CAMILLE: La vérification ?

ANTOINE: Comparez avec votre relevé de carte de crédit. Certains services n'envoient pas de courriel de renouvellement, et certains courriels sont dans l'onglet Promotions. La tâche ne remplace pas la lecture du relevé ; elle vous alerte sur les essais gratuits.

CAMILLE: Le piège ?

ANTOINE: Les courriels d'hameçonnage qui imitent une confirmation de paiement. C'est pour ça qu'on a écrit « ne clique sur aucun lien ». Si un montant vous surprend, vérifiez directement sur le site du service, jamais à partir du courriel.

## Cas bonus : les rappels de produits

CAMILLE: Tu m'as dit en préparant l'épisode que tu avais un cas bonus.

ANTOINE: Oui, un cas de sécurité domestique, qu'on n'imagine pas confier à une IA. La situation : vous avez un siège d'auto pour bébé, une poussette, une mijoteuse, un chauffage d'appoint, une marque de beurre d'arachide que les enfants adorent. Et de temps en temps, un de ces produits fait l'objet d'un rappel. Vous l'apprenez trois mois plus tard, par hasard, ou jamais.

CAMILLE: Avant ?

ANTOINE: Avant, rien. Personne ne consulte la base de rappels du gouvernement par plaisir.

CAMILLE: La demande exacte ?

ANTOINE: « Tous les dimanches à dix-neuf heures, consulte sur le web la page officielle des rappels et avis de sécurité du gouvernement du Canada, pour les rappels publiés dans les sept derniers jours. Compare-les avec la liste de produits que je possède, ci-dessous. Si un rappel correspond, même partiellement, à une marque ou un modèle de ma liste, place-le en premier avec le lien officiel et le numéro de modèle concerné. Sinon, réponds simplement : aucun rappel pertinent cette semaine. » Et vous collez votre liste : marque et modèle du siège d'auto, de la poussette, des petits électroménagers.

CAMILLE: « Aucun rappel pertinent cette semaine » : pourquoi le préciser ?

ANTOINE: Pour que le résultat soit rapide à lire. La plupart des semaines, il n'y aura rien. Une réponse d'une ligne, ça se lit en deux secondes. Un long résumé de tous les rappels de la semaine, vous arrêteriez de le lire au bout d'un mois.

CAMILLE: La vérification ?

ANTOINE: Quand un rappel est signalé, ouvrez le lien officiel et vérifiez le numéro de modèle et le lot exact sur l'étiquette de votre produit. Un rappel concerne souvent une période de fabrication précise.

CAMILLE: Le piège ?

ANTOINE: La liste de produits qui vieillit. Le siège d'auto change quand l'enfant grandit. Mettez à jour la liste dans les instructions de la tâche deux fois par an. Et deuxième piège : les rappels américains. Précisez bien la source canadienne, sinon vous pourriez recevoir des rappels de produits vendus seulement aux États-Unis.

## Questions fréquentes

CAMILLE: Trois questions qu'on nous poserait sûrement. Un : est-ce que je reçois une notification quand la tâche est terminée ?

ANTOINE: Non trouvé dans l'article. Vous consultez les résultats dans « Planifiées ». Astuce, et c'est une hypothèse à tester : demandez dans les instructions de la tâche de vous envoyer un courriel récapitulatif à vous-même, si votre connecteur de courriel le permet. Mais alors, autorisez seulement l'envoi vers votre propre adresse, et vérifiez le comportement les premières fois.

CAMILLE: Deux : est-ce que je peux modifier une tâche sans tout recommencer ?

ANTOINE: Fait vérifié : oui, on peut modifier manuellement les instructions, la cadence et le mode d'approbation. C'est d'ailleurs ce qu'on fait dans la méthode de la confiance progressive.

CAMILLE: Trois : et si je pars deux semaines en vacances ?

ANTOINE: Les tâches continuent de tourner, puisqu'elles sont dans le nuage. Si vous ne voulez pas trouver quatorze briefings à votre retour, mettez en pause celles qui n'ont pas de sens pendant votre absence. Gardez la veille des rappels et la revue des abonnements, qui restent utiles.

## Bien écrire une tâche planifiée

CAMILLE: On voit revenir les mêmes ingrédients dans les cinq cas. On les résume ?

ANTOINE: Cinq ingrédients. Un : l'horaire exact, en tenant compte des fréquences offertes. Deux : la fenêtre de temps couverte, par exemple « depuis hier dix-huit heures » ou « les quatre derniers jours ». Trois : le format de sortie, avec un ordre de priorité. Quatre : les interdictions, écrites noir sur blanc : ne rien envoyer, ne rien supprimer, ne cliquer sur aucun lien. Cinq : ce qu'il faut signaler quand quelque chose manque.

CAMILLE: Et côté réglages ?

ANTOINE: Le mode d'approbation dans le formulaire, les autorisations des connecteurs, et le choix du modèle. Un modèle plus léger suffit souvent pour un briefing ; gardez le modèle le plus puissant pour la veille d'emploi, où le jugement compte.

CAMILLE: Et les limites d'utilisation ?

ANTOINE: On l'avait dit à l'épisode trois : tout compte dans les limites de votre offre, et les tâches longues consomment plus. Cinq tâches, dont une quotidienne et une toutes les heures, ça peut peser. Hypothèse prudente : évitez la fréquence horaire pour un usage personnel, sauf besoin réel.

## Analyse et verdict

CAMILLE: Les critères, en version courte, puisque la fonction a déjà été évaluée à l'épisode trois. La maturité ?

ANTOINE: Fait vérifié : disponible sur toutes les offres payantes, exécution dans le nuage. Mais des zones non documentées : exécutions manquées, notifications, limites de nombre.

CAMILLE: La géographie ?

ANTOINE: Pas de restriction mentionnée dans l'article. Hypothèse : disponible au Canada et en France comme le reste de Claude Pro.

CAMILLE: La sécurité ?

ANTOINE: Fait vérifié : mode d'approbation par tâche, autorisations par outil de connecteur. Le risque principal, à notre avis, c'est une tâche qui agit sans vous à un moment où vous ne regardez pas. D'où la méthode de la confiance progressive.

CAMILLE: La confidentialité ?

ANTOINE: Les données que la tâche lit sont traitées par Anthropic, dans le nuage, comme pour toute tâche Cowork. Pour l'entraînement, vos réglages de confidentialité habituels s'appliquent ; on n'a pas trouvé d'information spécifique aux tâches planifiées.

CAMILLE: Le prix ?

ANTOINE: Inclus dans Pro, dans les limites d'utilisation. Prix de l'offre Pro au Canada : non vérifié au moment de l'enregistrement.

CAMILLE: Le verdict ?

ANTOINE: Toujours à tester. Et même, de toutes les fonctions qu'on a présentées depuis le début, c'est peut-être celle qui offre le meilleur rapport entre l'effort de mise en place et le temps gagné.

CAMILLE: Et par rapport à Microsoft 365 Premium, dont on parlait dans l'épisode précédent ?

ANTOINE: Dans les sources qu'on a lues aujourd'hui, on n'a pas trouvé d'équivalent confirmé pour l'offre grand public Premium. Microsoft a annoncé en septembre des agents qui travaillent en continu, sous le nom d'Autopilot, mais en préversion privée pour les entreprises, dans l'environnement Microsoft 365 d'une organisation. Pour un particulier, aujourd'hui, les tâches planifiées de Claude n'ont pas d'équivalent direct chez Microsoft, à notre connaissance. C'est une hypothèse fondée sur ce qu'on a lu, pas une comparaison exhaustive.

CAMILLE: Et chez Google, les tâches dans Gemini dont on parlait hier ?

ANTOINE: Ce sont des tâches lancées à la demande, d'après l'article de Google du dix-sept novembre. Pas des tâches récurrentes à heure fixe. Là encore, une nuance : on n'a pas cherché spécifiquement une fonction de planification chez Google aujourd'hui.

## Pas à pas pour l'essayer ce soir

CAMILLE: Le pas à pas ?

ANTOINE: Un : choisissez un seul des cinq cas, celui qui vous ressemble le plus. Deux : connectez le service nécessaire, Gmail, Agenda ou Drive. Trois : dans une conversation, décrivez la tâche avec les cinq ingrédients. Quatre : relisez attentivement le nom, l'horaire et les instructions proposés avant de cliquer sur « Planifier ». Cinq : lancez-la tout de suite une première fois à la demande, pour voir le résultat sans attendre. Six : notez dans votre agenda un rappel dans deux semaines pour décider si vous la gardez, l'ajustez ou la supprimez.

CAMILLE: Le rappel dans deux semaines, c'est malin.

ANTOINE: Une tâche planifiée oubliée, c'est comme un abonnement oublié. Ça consomme sans servir.

## Conclusion

CAMILLE: Récapitulons. Les tâches planifiées de Claude, en approfondissement : cinq cas nouveaux, la veille d'emploi, le briefing du matin, le classement de documents, la leçon d'espagnol, et la revue des abonnements.

ANTOINE: Verdict inchangé : à tester. Avec trois réflexes : vérifier les fréquences offertes, écrire les interdictions, et avancer par confiance progressive.

CAMILLE: Prochain épisode, toujours aujourd'hui : retour chez Microsoft, avec Copilot dans Word. Le mode Édition, qui modifie votre document directement, et le choix du modèle, où l'on retrouve d'ailleurs Claude.

ANTOINE: Merci de nous avoir écoutés. À tout à l'heure dans Productiv'IA.

CAMILLE: À tout à l'heure !
