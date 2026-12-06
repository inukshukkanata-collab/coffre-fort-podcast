# Productiv'IA, épisode 5 : Claude agit dans Chrome, une mémoire à votre main, et vos outils ouverts dans la conversation

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA, l'émission qui vous fait découvrir des outils d'intelligence artificielle pour votre productivité personnelle, avec des cas pratiques à essayer le soir même.
CAMILLE: Épisode cinq. Le fil conducteur du jour : laisser l'assistant faire davantage, sans jamais perdre le contrôle. Qu'il agisse dans votre navigateur, qu'il se souvienne de vous, qu'il travaille directement dans vos outils, et qu'il retouche vos textes au bon endroit.
ANTOINE: La méthode, en deux phrases : on lit les pages officielles des éditeurs avant l'enregistrement, avec la date de lancement. Et ce qu'on n'a pas trouvé, on vous le dit.
CAMILLE: Au programme, cinq éléments. Quatre nouveautés de Claude, sorties depuis juin. Claude dans Chrome, qui peut maintenant agir tout seul dans le navigateur. La mémoire partagée entre la discussion et Cowork, que vous pouvez lire et corriger. Les connecteurs interactifs, qui ouvrent l'outil complet dans la conversation. Et la retouche d'un brouillon sur place, au surligneur.
ANTOINE: Puis une astuce Copilot dans Microsoft 365 : la vision, avec la caméra de votre téléphone, pour vous faire guider devant un appareil récalcitrant.
CAMILLE: Pourquoi une astuce et pas une nouveauté Copilot ?
ANTOINE: Parce que les nouveautés Copilot publiées ces dernières semaines sur les pages officielles de Microsoft visent surtout les comptes professionnels. Pour le grand public, rien de neuf qu'on ne vous ait pas déjà présenté. Plutôt qu'inventer, on vous montre un usage concret d'une fonction déjà incluse dans votre abonnement.

## Claude dans Chrome : l'assistant qui agit dans le navigateur

ANTOINE: Camille, première nouveauté. De quoi parle-t-on ?
CAMILLE: De Claude dans Chrome, l'extension qui place Claude dans votre navigateur. Le vingt-six août deux mille vingt-six, Anthropic annonce sa disponibilité générale, sur toutes les offres payantes, donc Pro compris. L'offre gratuite n'est pas mentionnée.
ANTOINE: Qu'est-ce qui change par rapport à la version d'essai ?
CAMILLE: Claude peut désormais agir de lui-même dans le navigateur, au lieu de vous demander votre accord à chaque clic. Il lit et tape du texte, clique sur des liens, passe d'une page à l'autre, remplit des formulaires, et mène des tâches en plusieurs étapes sur plusieurs onglets. Le tout avec les comptes où vous êtes déjà connecté.
ANTOINE: Agir tout seul, avec mes comptes ouverts, ça fait un peu peur.
CAMILLE: C'est la bonne réaction. Voici ce qu'Anthropic décrit. Claude approuve automatiquement les actions qu'il juge sûres. Un classificateur de sécurité vérifie chaque action avant qu'elle soit exécutée, en la comparant à votre demande de départ : si l'action ne correspond pas à votre demande, elle est bloquée. Et des sondes analysent le contenu des pages pour repérer les tentatives d'injection, c'est-à-dire des instructions cachées dans une page pour détourner l'assistant. Si une attaque probable est détectée, Claude peut vous demander votre accord avant d'agir.
ANTOINE: Et ça marche ?
CAMILLE: Selon les évaluations d'Anthropic lui-même, avec ces protections, aucune attaque n'a réussi contre plusieurs de ses modèles, et le taux de réussite était de zéro virgule trois pour cent contre Claude Fable cinq. Anthropic écrit aussi que l'injection reste une cible mouvante. Ce sont les chiffres de l'éditeur, pas un test indépendant.
ANTOINE: Et si je préfère valider chaque action ?
CAMILLE: L'approbation automatique peut être désactivée dans les réglages. Côté limites : l'extension ne fonctionne pas sur les autres navigateurs basés sur Chromium, ni sur mobile pour l'instant. Pour travailler avec les fichiers de votre ordinateur ou d'autres applications, il faut l'application de bureau de Claude. Et vous pouvez poursuivre la conversation dans les applications de bureau, mobiles et web.
ANTOINE: Le Canada ?
CAMILLE: La page d'annonce ne précise pas de régions. Le Canada fait partie des régions prises en charge par Anthropic. Le prix de Pro en dollars canadiens n'a pas été vérifié au moment de l'enregistrement.

## Claude dans Chrome, cas pratique : retourner un achat en ligne

ANTOINE: Le cas pratique. La situation ?
CAMILLE: Vous avez acheté un casque d'écoute en ligne le mois dernier. Il ne vous convient pas. La fenêtre de retour se ferme bientôt, et la procédure du marchand compte six écrans : trouver la commande, choisir l'article, le motif, le mode de remboursement, l'étiquette d'expédition. Vous repoussez depuis deux semaines.
ANTOINE: La demande exacte ?
CAMILLE: « Sur le site du marchand, où je suis déjà connecté, ouvre mon historique de commandes. Trouve la commande du casque d'écoute passée en novembre. Lance une demande de retour pour cet article seulement, motif : ne correspond pas à mes attentes, remboursement sur le mode de paiement d'origine. Arrête-toi avant le bouton de confirmation finale, et montre-moi le récapitulatif : montant remboursé, frais éventuels, date limite d'envoi du colis. Ne modifie rien d'autre dans mon compte. »
ANTOINE: Pourquoi insister sur « arrête-toi avant » ?
CAMILLE: Parce que le classificateur compare chaque action à votre demande. Si votre demande dit de vous arrêter avant de confirmer, une confirmation ne correspond plus à la demande. Vous écrivez vous-même la limite. C'est votre meilleure protection.
ANTOINE: Le résultat ?
CAMILLE: Claude navigue d'écran en écran pendant que vous regardez, remplit les champs, puis s'arrête et vous présente le récapitulatif. Vous cliquez vous-même sur Confirmer.
ANTOINE: La vérification ?
CAMILLE: Trois points sur l'écran final, avant de confirmer : le bon article, le bon montant de remboursement, et les frais de retour. Puis, après confirmation, le courriel du marchand doit reprendre les mêmes chiffres.
ANTOINE: Le piège ?
CAMILLE: Lancer une tâche qui touche à de l'argent avec l'approbation automatique activée et une demande vague. « Occupe-toi de mon retour » laisse trop de place. Pour tout ce qui touche à un paiement, désactivez l'approbation automatique, ou au minimum écrivez où Claude doit s'arrêter. Autre piège : laisser l'extension travailler dans un onglet où un site douteux est ouvert. Fermez ce qui ne sert pas à la tâche.
ANTOINE: L'avant-après ?
CAMILLE: Avant, un retour repoussé jusqu'à rater la date limite. Après, cinq minutes : une demande précise, un récapitulatif relu, un clic.

## Claude dans Chrome : pas à pas et verdict

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Installez l'extension Claude dans Chrome et connectez votre compte Pro. Commencez par une tâche sans argent ni envoi : par exemple, relever les heures d'ouverture et les conditions d'inscription de trois piscines municipales dans trois onglets, et les mettre dans un petit tableau. Observez comment Claude navigue. Ensuite seulement, passez à une démarche avec un formulaire, en écrivant toujours l'endroit où il doit s'arrêter.
ANTOINE: Confidentialité ?
CAMILLE: Claude utilise vos sessions ouvertes dans le navigateur. La page d'annonce ne détaille ni la conservation ni le stockage des pages lues. Information non trouvée dans les sources publiques consultées, au-delà des réglages généraux de votre compte Claude.
ANTOINE: Verdict ?
CAMILLE: À tester, en commençant par des tâches de consultation, et avec une limite écrite dans chaque demande.

## La mémoire de Claude, partagée entre la discussion et Cowork

ANTOINE: Deuxième nouveauté : la mémoire.
CAMILLE: Le vingt-cinq août deux mille vingt-six, Anthropic annonce que la mémoire fonctionne entre la discussion et Cowork dans le nuage. Ce que Claude apprend de vous en discutant le suit quand vous lui confiez une tâche. Vous n'avez plus à vous répéter.
ANTOINE: Pour quelles offres ?
CAMILLE: La mémoire est activée par défaut pour les offres gratuite, Pro, Max et Ultra.
ANTOINE: Et c'est quoi, cette idée de « vous décidez ce qu'il y a dedans » ?
CAMILLE: Claude enregistre sa mémoire sous forme de rubriques séparées, au fil des conversations, plutôt que de résumer vos discussions après coup. Ces rubriques sont toutes visibles. Dans les Réglages, section « Your Claude », vous choisissez « Manage » à côté de « Your memory ». Tout est rangé sous « Topics », les rubriques. Vous en ouvrez une pour la lire, vous la modifiez avec l'icône d'édition, ou vous la supprimez.
ANTOINE: On peut aussi lui parler directement ?
CAMILLE: Oui. Dans une conversation, vous pouvez dire quoi retenir, quoi changer, quoi oublier. La mise à jour s'applique à votre conversation suivante.
ANTOINE: Et les sujets délicats ?
CAMILLE: Par défaut, Claude n'enregistre pas les sujets sensibles comme la santé, la politique ou la religion. Il faut activer une option pour les inclure. Et certaines informations, comme les numéros de pièces d'identité gouvernementales et les numéros de comptes financiers, ne sont jamais enregistrées.
ANTOINE: Et les projets ?
CAMILLE: Chaque projet a sa propre mémoire. Dans un projet, Claude utilise la mémoire du projet et votre mémoire générale, mais jamais celle des autres projets. Pour isoler complètement un projet, vous désactivez « Use account memory » sur la page du projet.

## Mémoire, cas pratique : le grand ménage d'automne

ANTOINE: Le cas pratique. La situation ?
CAMILLE: Vous utilisez Claude depuis des mois. Il croit encore que vous travaillez chez votre ancien employeur, il vous écrit des courriels trop formels, et il vous donne des montants en dollars américains. Et quand vous passez en Cowork pour préparer votre semaine, vous recommencez vos explications.
ANTOINE: Première étape ?
CAMILLE: Le ménage. Ouvrez les rubriques et lisez-les toutes. Supprimez celles qui sont périmées, comme l'ancien emploi. Corrigez celles qui sont presque justes.
ANTOINE: Puis la demande exacte ?
CAMILLE: Dans une nouvelle conversation : « Retiens ces préférences. Je travaille de huit heures à seize heures, du lundi au jeudi. Mes courriels sont en français, ton direct et cordial, sans formules ampoulées. Mes montants sont toujours en dollars canadiens. Le vendredi est réservé aux tâches personnelles. Oublie tout ce qui concerne mon ancien employeur. Puis résume-moi ce que tu as retenu. »
ANTOINE: Le résultat ?
CAMILLE: Claude confirme ce qu'il retient. Dans la conversation suivante, vous lancez une tâche Cowork : « Organise mes tâches de la semaine prochaine. » Et il place d'office les tâches personnelles le vendredi, sans que vous le répétiez.
ANTOINE: La vérification ?
CAMILLE: Retournez dans les rubriques : vos préférences doivent y apparaître, et l'ancien emploi doit avoir disparu. Puis faites un test simple dans une nouvelle conversation : « Combien coûterait un abonnement à cent vingt dollars par an, par mois ? » Vous devez voir des dollars canadiens.
ANTOINE: Le piège ?
CAMILLE: Croire que supprimer une conversation efface ce que Claude en a retenu. Ce n'est pas le cas : les souvenirs tirés d'une conversation restent, il faut les supprimer un par un dans les rubriques. Autre nuance : mettre la mémoire en pause garde les souvenirs existants, alors que la réinitialiser les efface définitivement. Et pour une question que vous ne voulez pas voir mémorisée, utilisez une conversation incognito, l'icône du fantôme, disponible sur toutes les offres.
ANTOINE: L'avant-après ?
CAMILLE: Avant, trois phrases de contexte au début de chaque demande. Après, dix minutes de ménage, et un assistant qui part de la bonne information.

## Mémoire : pas à pas, limites et verdict

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Ouvrez les Réglages, puis « Your Claude », puis « Manage » à côté de « Your memory ». Lisez chaque rubrique. Supprimez une rubrique fausse, corrigez-en une. Puis dictez trois préférences de travail dans une conversation, et testez-les le lendemain dans Cowork. Si vous avez un projet délicat, par exemple vos impôts, désactivez « Use account memory » sur ce projet.
ANTOINE: Une limite ?
CAMILLE: L'import et l'export de la mémoire vers d'autres assistants existent, mais Anthropic les dit expérimentaux. Et la recherche dans les anciennes conversations est réservée aux offres payantes.
ANTOINE: Une question qu'on nous posera sûrement : est-ce que la mémoire garde mes chiffres bancaires si je parle de mon budget ?
CAMILLE: Les numéros de comptes financiers ne sont jamais enregistrés, selon Anthropic. Mais le reste de la conversation peut l'être. Pour une question d'argent que vous voulez garder pour vous, la conversation incognito reste le bon réflexe. Et rappel : on parle d'outils, pas de conseils financiers personnalisés.
ANTOINE: Verdict ?
CAMILLE: À tester. C'est gratuit, ça prend dix minutes, et ça améliore toutes vos demandes suivantes.

## Les connecteurs interactifs : l'outil complet dans la conversation

ANTOINE: Troisième nouveauté, les connecteurs interactifs.
CAMILLE: Le dix novembre deux mille vingt-six, Anthropic annonce que les connecteurs interactifs peuvent ouvrir l'outil complet dans Claude. Jusqu'ici, vous aviez un petit aperçu en direct. Désormais, l'outil connecté s'ouvre à côté de la conversation, ou en plein écran.
ANTOINE: Concrètement ?
CAMILLE: Vous demandez à Claude de modifier une page, une ligne ou un fichier ouvert, et la modification apparaît dans l'outil au moment où Claude la fait. Vous approuvez ses actions comme pour n'importe quel connecteur. Vous pouvez aussi ouvrir un outil connecté directement, sans écrire de demande, et épingler vos outils favoris dans la barre latérale et dans le menu plus.
ANTOINE: Quels outils ?
CAMILLE: Anthropic parle d'un petit groupe pour commencer : Asana, Canva, Carta, Dropbox, monday point com, Smartsheet, Vercel et Webflow. L'article donne aussi des exemples avec Adobe, Box, Notion ou Confluence, sans confirmer le plein écran pour chacun. Figma et Shopify sont encore en préparation. Et ça ne fonctionne qu'avec les connecteurs qui le prennent en charge.
ANTOINE: Pour qui ?
CAMILLE: Toutes les offres, sur le web et dans l'application de bureau, en déploiement progressif. Une précision : la fonction arrive avec la nouvelle version de Claude, qui réunit discussion et Cowork. Elle n'apparaît donc qu'une fois votre compte passé à cette version. Et il vous faut évidemment un compte chez l'outil connecté.

## Connecteurs interactifs, cas pratique : la maison prête pour l'hiver

ANTOINE: La situation ?
CAMILLE: Début décembre. La liste des tâches d'hiver est dans votre tête : pneus d'hiver, gouttières, filtre de la fournaise, tuyau d'arrosage à vider, pelle et sel à racheter, détecteurs de fumée à tester. Vous utilisez Asana pour organiser la maison, mais vous ne prenez jamais le temps de tout saisir.
ANTOINE: La demande exacte ?
CAMILLE: Avec le connecteur Asana branché, vous ouvrez votre projet « Maison » à côté de la conversation, puis : « Dans mon projet Maison, crée une section Hiver. Ajoute ces tâches : pose des pneus d'hiver, nettoyage des gouttières, changement du filtre de la fournaise, vidange du tuyau d'arrosage, achat de sel et d'une pelle, test des détecteurs de fumée. Répartis-les sur les trois prochaines fins de semaine, deux par fin de semaine, et ajoute à chacune une sous-tâche avec ce qu'il faut acheter. Ne touche à aucune autre section. »
ANTOINE: Le résultat ?
CAMILLE: Vous voyez les tâches apparaître dans le vrai tableau Asana, au fur et à mesure, à côté de la conversation. Vous approuvez les créations. Et si une date ne vous plaît pas, vous la changez vous-même dans l'outil, sans quitter Claude.
ANTOINE: La vérification ?
CAMILLE: Ouvrez Asana sur votre téléphone : les tâches doivent y être, avec les bonnes dates. Vérifiez surtout qu'aucune tâche existante n'a été déplacée ou modifiée.
ANTOINE: Le piège ?
CAMILLE: Oublier que vous travaillez dans votre vrai compte, pas dans une copie. Une modification approuvée est une modification réelle. Et pour la confidentialité, l'article d'Anthropic donne peu de détails sur le traitement des données. Information de sécurité non trouvée dans les sources publiques consultées, au-delà des approbations et des réglages du connecteur.
ANTOINE: L'avant-après ?
CAMILLE: Avant, des allers-retours entre deux fenêtres et une liste jamais saisie. Après, une demande, une relecture, et la liste prête en cinq minutes.
ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Ouvrez la page des connecteurs dans Claude, et regardez si un outil que vous utilisez déjà fait partie des connecteurs interactifs. Branchez-le, ouvrez-le à côté de la conversation, épinglez-le, et confiez-lui une seule petite modification à vérifier.
ANTOINE: Verdict ?
CAMILLE: À tester si vous utilisez déjà un des outils compatibles. Sinon, à surveiller, le temps que la liste s'allonge.

## Retoucher un brouillon sur place, au surligneur

ANTOINE: Quatrième nouveauté, plus discrète, mais qu'on utilise tous les jours.
CAMILLE: Le douze juin deux mille vingt-six, Anthropic annonce qu'on peut surligner une partie d'un brouillon pour que Claude la modifie sur place. Quand Claude rédige un rapport, un plan ou une note, en discussion ou dans Cowork, le brouillon s'ouvre à côté de la conversation. Vous sélectionnez un passage, vous tapez la modification voulue, et Claude ne retouche que cet endroit. Le reste ne bouge pas.
ANTOINE: Pourquoi c'est important ?
CAMILLE: Parce qu'avant, demander « rends le deuxième paragraphe plus court » faisait souvent réécrire tout le texte, avec des changements que vous n'aviez pas demandés ailleurs. Il fallait tout relire.
ANTOINE: Pour quelles offres ?
CAMILLE: Les offres individuelles, donc Pro compris, ainsi que Team et Enterprise. Disponibilité générale.

## Retouche sur place, cas pratique : la lettre de motivation

ANTOINE: La situation ?
CAMILLE: Vous postulez à un poste de coordination dans un organisme communautaire. Claude vous a aidé à rédiger une lettre de motivation. Elle est presque bonne, mais l'ouverture est banale, et le paragraphe sur votre expérience est trop long.
ANTOINE: La demande exacte ?
CAMILLE: Vous surlignez la première phrase et vous tapez : « Plus percutant, commence par une réalisation concrète : j'ai coordonné quarante bénévoles pour la collecte de denrées de l'an dernier. » Puis vous surlignez le paragraphe d'expérience : « Réduis à trois phrases, garde les chiffres, retire les adjectifs. »
ANTOINE: Le résultat ?
CAMILLE: Deux retouches ciblées. La conclusion, la formule de politesse et vos coordonnées restent exactement comme vous les aviez validées.
ANTOINE: La vérification ?
CAMILLE: Relisez les deux passages modifiés, et surtout vérifiez les chiffres : Claude ne doit rien avoir ajouté que vous n'avez pas fait. Puis jetez un œil rapide au reste, pour confirmer que rien n'a bougé.
ANTOINE: Le piège ?
CAMILLE: Lui laisser enjoliver votre parcours. Une lettre de motivation doit rester vraie : un recruteur peut vous poser une question sur chaque phrase en entrevue. Si une retouche invente une responsabilité ou un résultat, retirez-la.
ANTOINE: L'avant-après ?
CAMILLE: Avant, chaque correction relançait une relecture complète. Après, deux retouches en deux minutes, et la relecture se limite aux passages touchés.
ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Demandez à Claude un brouillon court, un mot pour une réunion de copropriété par exemple. Quand il s'ouvre à côté, surlignez une seule phrase et demandez un changement de ton. Comparez avant et après. La page d'Anthropic ne mentionne pas de limite particulière.
ANTOINE: Verdict ?
CAMILLE: À tester. C'est le genre de petite fonction qui change la façon de travailler.

## Astuce Copilot : la vision, avec la caméra du téléphone

ANTOINE: Place à l'astuce Copilot. Ce n'est pas une nouveauté : c'est une fonction déjà incluse dans votre abonnement Microsoft 365.
CAMILLE: La vision dans Copilot. Vous partagez votre écran, sur Windows ou sur le web, ou votre caméra, dans l'application mobile Copilot, et Copilot voit ce que vous voyez. Elle est incluse dans Microsoft 365 Personnel, Famille et Premium, avec un compte Microsoft personnel.
ANTOINE: Comment on la lance ?
CAMILLE: La vision ne fonctionne que pendant une conversation vocale avec Copilot. Vous lancez une conversation vocale, puis vous touchez l'icône de la caméra sur mobile, ou la flèche de partage d'écran sur ordinateur. Le microphone doit rester ouvert.
ANTOINE: Disponibilité au Canada, prix ?
CAMILLE: Copilot est offert dans plus de cent soixante-dix marchés, et Microsoft n'exclut que la Chine continentale et les pays sous embargo. Le français figure parmi les langues des conversations vocales avec un compte personnel. Microsoft 365 Personnel coûte onze dollars cinquante canadiens par mois, Famille quatorze dollars cinquante, et Premium vingt-sept dollars canadiens par mois, ou deux cent soixante-dix dollars par an. Premium annonce une utilisation étendue de l'assistance visuelle, sans publier de quota précis sur la page.

## Copilot Vision, cas pratique : enfin programmer le thermostat

ANTOINE: La situation ?
CAMILLE: Votre thermostat programmable a six boutons minuscules et un mode d'emploi perdu depuis longtemps. Il chauffe à vingt et un degrés toute la nuit. Vous voudriez dix-neuf degrés la nuit, et vingt et un le matin en semaine, de six heures à huit heures.
ANTOINE: La demande exacte ?
CAMILLE: Caméra ouverte, téléphone pointé vers le thermostat, vous dites : « Voici mon thermostat. Lis le modèle sur l'étiquette, puis guide-moi bouton par bouton pour programmer dix-neuf degrés la nuit, et vingt et un degrés de six heures à huit heures du matin, du lundi au vendredi. Attends que je te dise que c'est fait avant de passer à l'étape suivante. »
ANTOINE: Le résultat ?
CAMILLE: Copilot vous guide à voix haute, une étape à la fois, en regardant l'écran du thermostat avec vous. Il peut mettre en évidence une partie de l'image, mais attention : la vision explique, elle n'agit pas. C'est vous qui appuyez sur les boutons.
ANTOINE: La vérification ?
CAMILLE: Faites défiler le programme sur l'écran du thermostat jour par jour, et comparez avec ce que vous vouliez. Et le lendemain matin, regardez la température à six heures quinze.
ANTOINE: Le piège ?
CAMILLE: Une étiquette mal lue, avec un mauvais modèle, et des instructions qui ne correspondent pas à votre appareil. Si les étapes décrites ne collent pas à ce que vous voyez, arrêtez, et cherchez le guide officiel du fabricant pour votre modèle exact. Autre réflexe : ne filmez rien de personnel en arrière-plan, comme du courrier ou des documents.
ANTOINE: Et côté confidentialité ?
CAMILLE: Selon Microsoft, chaque conversation avec la vision est indépendante : Copilot ne réutilise pas les images d'une conversation précédente. L'audio et la vidéo sont conservés temporairement, pour que vous puissiez donner votre avis à Microsoft, puis supprimés après quarante-huit heures. Les transcriptions écrites des conversations vocales, elles, sont conservées comme vos conversations écrites dans l'application.
ANTOINE: L'avant-après ?
CAMILLE: Avant, une soirée à chercher un mode d'emploi en ligne, et un thermostat qu'on finit par laisser tel quel. Après, dix minutes, et une facture de chauffage qui peut baisser. Une précision : on ne vous promet aucun montant d'économie.
ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Choisissez l'appareil qui vous résiste : le thermostat, la minuterie du four, la sauvegarde de votre routeur. Ouvrez l'application Copilot, lancez une conversation vocale, touchez la caméra, et demandez à être guidé étape par étape, en lui disant d'attendre votre signal entre deux étapes. Verdict : à tester, pour les abonnés Personnel, Famille et Premium.

## Conclusion

ANTOINE: On récapitule les verdicts.
CAMILLE: Claude dans Chrome, qui agit dans le navigateur : à tester, en commençant par de la consultation et avec une limite écrite. La mémoire partagée entre la discussion et Cowork : à tester, avec un ménage des rubriques. Les connecteurs interactifs : à tester si votre outil est compatible, sinon à surveiller. La retouche sur place : à tester. Et la vision de Copilot, en astuce : à tester devant votre prochain appareil récalcitrant.
ANTOINE: Le fil rouge du jour : plus l'assistant en fait, plus votre demande doit dire où il s'arrête. Et plus il se souvient, plus il vaut la peine de vérifier ce qu'il a retenu.
CAMILLE: Votre devoir : dix minutes ce soir dans les rubriques de la mémoire de Claude. C'est le réglage qui améliore toutes les autres demandes.
ANTOINE: Les sources officielles sont dans la description de l'épisode. On se retrouve demain matin vers six heures.
CAMILLE: Merci de votre écoute, et à demain sur Productiv'IA.
