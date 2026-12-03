# Productiv'IA, épisode 1 : Claude fait le travail, Copilot mène l'enquête

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA, l'émission qui vous fait découvrir des outils d'intelligence artificielle pour votre productivité personnelle, à travers des cas pratiques que vous pouvez essayer le soir même.
CAMILLE: Et on repart à zéro aujourd'hui ! Nouvel épisode un, nouvelle formule.
ANTOINE: Oui. La règle est simple. À chaque épisode, on découvre une fonctionnalité de Claude, dans l'abonnement Pro, et une fonctionnalité de Copilot, dans l'abonnement Microsoft 365 Premium pour les particuliers.
CAMILLE: Et pour chacune, on ne se contente pas de la décrire. On fait au moins deux cas pratiques complets : la situation, la demande exacte qu'on tape, ce qu'on obtient, ce qu'il faut vérifier, le piège à éviter, et l'avant après.
ANTOINE: Tout ce qu'on dit vient des pages officielles des éditeurs : centres d'aide, notes de version, pages de prix. Quand une information n'existe pas sur ces pages, on vous le dit, et on ne la remplace pas par une supposition.
CAMILLE: Et on parle pour le Canada, avec les prix en dollars canadiens quand l'éditeur les publie.
ANTOINE: Aujourd'hui, deux fonctionnalités seulement. On aurait pu en ajouter d'autres, mais on préfère prendre le temps des cas pratiques.
CAMILLE: Côté Claude : Cowork dans chaque conversation, autrement dit, Claude qui ne se contente plus de répondre, mais qui fait le travail, sur vos fichiers, et même pendant que vous dormez.
ANTOINE: Et côté Copilot : Researcher, l'agent de recherche réservé aux abonnés Premium, qui vous rend un vrai rapport avec ses sources.
CAMILLE: On commence.

## Claude Pro : Cowork dans chaque conversation, de quoi parle-t-on ?

ANTOINE: Alors Camille, Cowork, c'est quoi exactement ?
CAMILLE: Cowork, c'est la partie de Claude qui exécute des tâches complètes. Pas seulement une réponse dans une bulle de discussion, mais un travail : lire un dossier de fichiers, produire un tableur, renommer des documents, faire une recherche et livrer un fichier fini.
ANTOINE: Et la nouveauté ?
CAMILLE: Le seize septembre deux mille vingt-six, Anthropic a annoncé dans ses notes de version que Cowork arrivait dans chaque conversation. Avant, il fallait choisir entre le mode discussion et le mode Cowork. Maintenant, selon le centre d'aide, les deux sont fusionnés dans une seule conversation. Vous demandez ce dont vous avez besoin, et Claude décide quel outil utiliser.
ANTOINE: Pour qui ?
CAMILLE: Le déploiement est progressif sur les offres Pro, Max et Ultra, sur le web, sur l'application de bureau et sur mobile. Progressif, ça veut dire que deux personnes avec le même abonnement peuvent ne pas le voir en même temps.
ANTOINE: Et au Canada ?
CAMILLE: Le Canada figure dans la liste des régions prises en charge par Anthropic, une politique en vigueur depuis le douze novembre deux mille vingt-six, qui couvre explicitement Claude et Cowork.
ANTOINE: Le prix ?
CAMILLE: La page de prix officielle affiche l'offre Pro à vingt dollars par mois en paiement mensuel, ou dix-sept dollars par mois en paiement annuel, soit deux cents dollars payés d'avance. Attention : la page ne précise pas la devise, et elle n'affiche aucun prix en dollars canadiens. Donc prix en dollars canadiens non vérifié au moment de l'enregistrement.
ANTOINE: Un point important sur le fonctionnement.
CAMILLE: Oui. Depuis le six octobre deux mille vingt-six, sur les offres Pro, Max et Ultra, les nouvelles tâches Cowork tournent dans le nuage. C'est pour ça qu'une tâche longue continue même si vous fermez votre portable. Mais dès qu'une tâche a besoin de vos fichiers locaux, du navigateur intégré ou de l'utilisation de l'ordinateur, il faut que l'application Claude Desktop soit ouverte.
ANTOINE: Et vos dossiers, ils partent chez Anthropic ?
CAMILLE: Le centre d'aide dit que vos dossiers restent sur votre ordinateur, et que quand une tâche dans le nuage a besoin d'un fichier, Claude va chercher une copie de ce fichier-là seulement. C'est une déclaration de l'éditeur, on n'a pas trouvé d'audit indépendant là-dessus.
ANTOINE: Bon. Passons aux cas pratiques, c'est là que ça devient intéressant.

## Claude, cas pratique numéro un : la boîte à reçus avant les impôts

ANTOINE: Premier cas. La situation : on est en décembre, vous avez un dossier sur votre Mac qui s'appelle Reçus deux mille vingt-six. Dedans, une soixantaine de fichiers : des P D F de pharmacie, des photos de factures de dentiste, des reçus de dons, des factures de garderie. Tout est mélangé.
CAMILLE: Le classique. Et au printemps, il faudra tout retrouver pour la déclaration de revenus.
ANTOINE: L'avant, c'est quoi ?
CAMILLE: L'avant, c'est ouvrir chaque fichier un par un, recopier la date, le fournisseur et le montant dans un tableur, et essayer de deviner dans quelle catégorie ça va. Pour soixante reçus, comptez facilement deux heures, et quelques erreurs de frappe.
ANTOINE: Et la demande exacte à Claude ?
CAMILLE: D'abord, dans Claude Desktop, vous donnez accès à un dossier. Et je conseille de ne pas donner accès à tout votre disque, mais seulement à une copie du dossier des reçus. Ensuite, vous tapez : « Dans le dossier Reçus deux mille vingt-six, lis chaque reçu et crée un fichier Excel avec une ligne par reçu : date, fournisseur, montant, catégorie parmi frais médicaux, dons, frais de garde, autre. Ajoute une colonne avec le nom du fichier source, un onglet de totaux par catégorie, et une colonne À vérifier quand le reçu est illisible ou incomplet. Ne modifie et ne supprime aucun fichier. »
ANTOINE: Pourquoi préciser « ne supprime aucun fichier » ?
CAMILLE: Parce que c'est une bonne habitude. Cela dit, le centre d'aide précise que Claude demande avant de supprimer définitivement des fichiers. Mais il précise aussi que cette protection ne couvre pas l'utilisation de l'ordinateur, c'est-à-dire quand Claude clique et tape à l'écran.
ANTOINE: Le résultat ?
CAMILLE: Normalement, un classeur Excel avec ses lignes, ses totaux, et la liste des reçus douteux. Et si un reçu est une photo floue, il doit atterrir dans la colonne À vérifier plutôt que d'être deviné.
ANTOINE: La vérification ?
CAMILLE: Trois choses. Un : prenez cinq reçus au hasard et comparez avec le tableau, ligne par ligne. Deux : relisez toute la colonne À vérifier. Trois : vérifiez que le nombre de lignes correspond au nombre de fichiers du dossier.
ANTOINE: Et le piège ?
CAMILLE: Le piège, c'est la catégorie. Claude peut classer un reçu, mais ce qui est déductible ou non, c'est l'Agence du revenu du Canada qui le dit, pas l'outil. Donc considérez la colonne catégorie comme un premier tri, pas comme un avis fiscal. Et ce n'est évidemment pas un conseil financier personnalisé.
ANTOINE: Il y a aussi un point de prudence de l'éditeur lui-même.
CAMILLE: Oui, et c'est honnête de leur part. La page « Utiliser Cowork en toute sécurité » recommande d'éviter de donner accès à des informations sensibles, comme des documents financiers, et de choisir le mode d'approbation manuelle pour les fichiers sensibles. Donc si vous faites ce cas, faites-le sur un dossier dédié, avec l'approbation manuelle, et en restant devant l'écran.
ANTOINE: L'après ?
CAMILLE: L'après : une quinzaine de minutes de vérification au lieu de deux heures de saisie. C'est une estimation de notre part, pas une mesure.

## Claude, cas pratique numéro deux : le dossier Téléchargements

ANTOINE: Deuxième cas, plus léger. Le dossier Téléchargements. Chez moi, il contient huit cents fichiers avec des noms comme document, document un, document final, document final vraiment final.
CAMILLE: On a tous ce dossier.
ANTOINE: L'avant : je ne retrouve jamais rien, et je retélécharge la même facture trois fois.
CAMILLE: La demande exacte : « Analyse mon dossier Téléchargements. Propose-moi un plan de rangement en sous-dossiers par thème : factures, documents administratifs, photos, installateurs de logiciels, autres. Pour chaque fichier, propose un nouveau nom au format année, mois, jour, puis une description courte. Montre-moi d'abord le plan sous forme de tableau, et attends mon accord avant de déplacer ou renommer quoi que ce soit. Ne supprime rien. »
ANTOINE: Le mot clé, c'est « attends mon accord ».
CAMILLE: Exactement. Le résultat attendu, c'est d'abord un tableau : ancien nom, nouveau nom proposé, dossier de destination. Vous relisez, vous corrigez, et seulement ensuite vous dites « vas-y ».
ANTOINE: La vérification ?
CAMILLE: Après le rangement, vérifiez qu'il y a le même nombre de fichiers qu'avant. Et ouvrez quelques fichiers renommés pour voir si la description colle au contenu.
ANTOINE: Le piège ?
CAMILLE: Les installateurs de logiciels et les fichiers temporaires. Un nom de fichier ne dit pas toujours ce qu'il y a dedans. Et surtout, gardez une sauvegarde avant de commencer : c'est d'ailleurs une recommandation explicite de la page de sécurité d'Anthropic.
ANTOINE: L'après ?
CAMILLE: Un dossier lisible, avec des noms qui se trient par date. Et la prochaine fois, vous pouvez redemander la même chose en une phrase.

## Claude, cas pratique numéro trois : la veille qui tourne toute seule

ANTOINE: Troisième cas, et c'est là que Cowork devient vraiment un assistant : les tâches planifiées.
CAMILLE: Le centre d'aide les décrit comme des tâches qui s'exécutent automatiquement, de façon récurrente ou à la demande, par exemple un briefing quotidien ou un rapport hebdomadaire. Elles sont disponibles sur toutes les offres payantes, donc Pro inclus, pas sur l'offre gratuite.
ANTOINE: Et elles tournent même si mon ordinateur dort ?
CAMILLE: Oui, par défaut elles tournent à distance, donc même si l'ordinateur est en veille ou si l'application est fermée. Vous choisissez la cadence : toutes les heures, tous les jours, chaque semaine, les jours de semaine, ou à la demande.
ANTOINE: La situation ?
CAMILLE: Vous voulez changer de voiture au printemps, ou vous suivez un sujet précis, disons les programmes de subventions pour une thermopompe. L'avant : vous y pensez le dimanche soir, vous ouvrez vingt onglets, et vous oubliez la moitié.
ANTOINE: La demande exacte ?
CAMILLE: Vous créez une tâche planifiée hebdomadaire, le lundi matin, avec cette consigne : « Chaque lundi, cherche sur le web les nouveautés de la semaine écoulée sur les programmes de subventions pour thermopompes au Québec et au fédéral. Ne retiens que les pages officielles des gouvernements et des fournisseurs d'électricité. Fais-moi un résumé d'une page : ce qui a changé, la date de chaque changement, et le lien de la source. Si rien n'a changé, dis-le en une phrase. »
ANTOINE: Le « si rien n'a changé, dis-le » est essentiel, sinon l'outil trouvera toujours quelque chose à dire.
ANTOINE: Le résultat ?
CAMILLE: Chaque lundi, une session Cowork séparée tourne et vous laisse son résumé. Le centre d'aide précise que chaque exécution est sa propre session, et que vous pouvez mettre en pause, reprendre, modifier ou lancer la tâche à la main.
ANTOINE: La vérification ?
CAMILLE: Cliquez au moins sur les liens des changements importants, et vérifiez la date sur la page officielle elle-même. Une subvention, ça se confirme à la source avant de signer quoi que ce soit.
ANTOINE: Et le piège ?
CAMILLE: Il y en a deux. Un : la page de sécurité recommande d'éviter les données sensibles dans les tâches planifiées. Donc une veille sur le web, oui ; une tâche qui fouille vos relevés bancaires chaque semaine, non. Deux : si un outil connecté est réglé sur « toujours demander », la tâche peut attendre votre réponse, ou se terminer sans cet outil.
ANTOINE: Et pour ceux qui ont entendu parler de la fonction Finances personnelles de Claude ?
CAMILLE: Bonne question. Elle permet de relier des comptes bancaires, mais les notes de version la limitent aux États-Unis, et le centre d'aide précise que les tâches planifiées ne peuvent pas utiliser ces comptes reliés. Donc au Canada, ce n'est pas une option aujourd'hui.
ANTOINE: L'après ?
CAMILLE: Une veille qui se fait sans vous, et vous ne lisez que ce qui a changé.

## Claude : le pas à pas pour essayer ce soir

ANTOINE: Le pas à pas pour ce soir, Camille ?
CAMILLE: Un : mettez à jour Claude Desktop sur votre Mac ou votre P C. Deux : créez un dossier d'essai, avec une copie de dix fichiers sans rien de sensible. Trois : ouvrez une conversation et donnez à Claude l'accès à ce dossier seulement. Quatre : dans la zone de message, choisissez le mode d'approbation manuelle pour cette première fois. Cinq : demandez un tableau récapitulatif de ces dix fichiers, en précisant de ne rien modifier. Six : si ça vous plaît, créez votre première tâche planifiée, une petite veille hebdomadaire sur un sujet qui vous intéresse.
ANTOINE: Et pour surveiller sa consommation ?
CAMILLE: Le centre d'aide le dit clairement : tout ce que vous faites avec Claude compte dans les limites d'utilisation de votre offre. Vous les suivez dans les réglages, rubrique Utilisation. Les tâches longues consomment davantage, c'est logique.
ANTOINE: Côté confidentialité, l'essentiel ?
CAMILLE: L'utilisation de vos conversations pour améliorer les modèles dépend du réglage « Aider à améliorer nos modèles », dans les paramètres de confidentialité. Sur les offres grand public, la page de prix indique que c'est un réglage que vous pouvez désactiver. Si vous l'activez, Anthropic indique pouvoir conserver les données sous forme anonymisée jusqu'à cinq ans. Une conversation supprimée est effacée des serveurs dans les trente jours.
ANTOINE: Le verdict ?
CAMILLE: À tester. C'est la fonctionnalité qui transforme le plus l'abonnement Pro. Mais avec trois règles : un dossier dédié, l'approbation manuelle pour tout ce qui est sensible, et une vérification systématique du résultat.

## Copilot Premium : Researcher, de quoi parle-t-on ?

ANTOINE: Passons chez Microsoft. Researcher, Camille.
CAMILLE: Researcher, c'est un agent de recherche dans l'application Microsoft Copilot. Le centre d'aide de Microsoft le décrit comme un assistant conçu pour les recherches complexes, en plusieurs étapes, qui livre un rapport structuré, avec ses sources citées.
ANTOINE: Et qui y a accès ?
CAMILLE: C'est le point clé. Selon la page d'aide, Researcher est disponible pour les abonnés Microsoft 365 Premium et Pro, et pour les entreprises qui ont une licence Microsoft 365 Copilot. Les abonnés Personnel et Famille n'y ont pas accès. Et la page de Microsoft sur les limites d'utilisation le confirme : pour Personnel et Famille, c'est marqué non disponible ; pour Premium, utilisation étendue.
ANTOINE: Ce n'est pas tout neuf, Researcher ?
CAMILLE: Non, et on le dit franchement. Researcher est arrivé chez les particuliers avec le lancement de Microsoft 365 Premium, annoncé le premier octobre deux mille vingt-cinq. Ce qui est récent, c'est que l'ancienne fonction Deep Research a été retirée, et que Researcher est désormais la seule expérience de recherche approfondie. La page d'aide qui l'annonce a été mise à jour en novembre deux mille vingt-six. On n'a pas trouvé de date officielle précise pour ce changement.
ANTOINE: Et les prix au Canada ?
CAMILLE: Là, on a des prix canadiens officiels. Sur le site canadien de Microsoft, Microsoft 365 Premium coûte vingt-sept dollars canadiens par mois, ou deux cent soixante-dix dollars canadiens par an. Pour comparer, Personnel est à cent quinze dollars canadiens par an, et Famille à cent quarante-cinq.
ANTOINE: Il y a une offre de mise à niveau, non ?
CAMILLE: Oui, la page de mise à niveau affiche deux cent neuf dollars canadiens pour la première année, au lieu de deux cent soixante-dix. Elle est réservée aux abonnés actuels de Copilot Pro, ou de Microsoft 365 Personnel, Famille, Classique ou Basique, hors périodes d'essai, et la réduction ne vaut que pour la première période de facturation. Le Canada est bien dans la liste des pays de l'offre.
ANTOINE: Un détail qui compte pour les familles.
CAMILLE: Oui. Premium se partage avec cinq autres personnes, mais les fonctions d'intelligence artificielle sont réservées au titulaire de l'abonnement et ne se partagent pas. C'est écrit en toutes lettres.
ANTOINE: Et combien de recherches par mois ?
CAMILLE: Microsoft ne donne aucun chiffre. La page parle d'utilisation étendue, et précise que les limites peuvent varier selon la fonction, le point d'entrée et les conditions du système. Donc on ne peut pas vous donner de nombre.

## Copilot, cas pratique numéro un : comprendre une règle avant d'agir

ANTOINE: Premier cas pratique. La situation : vous avez de l'argent à placer en janvier, et vous voulez comprendre les règles du C E L I et du R E E R pour l'année qui vient, avant d'en parler à votre conseiller.
CAMILLE: L'avant : vous tapez la question dans un moteur de recherche, vous tombez sur des articles de blogue de différentes années, certains datés, et vous ne savez plus quel chiffre est le bon.
ANTOINE: La demande exacte ?
CAMILLE: Dans Researcher : « Je vis au Québec. Fais-moi un rapport sur les règles du C E L I et du R E E R pour deux mille vingt-sept : plafonds de cotisation, droits inutilisés, règles de retrait, et différences d'impact fiscal. Utilise en priorité les pages de l'Agence du revenu du Canada et de Revenu Québec. Pour chaque chiffre, donne la source et la date de la page. Signale clairement ce qui n'est pas encore publié. Termine par une liste de questions à poser à un conseiller. »
ANTOINE: Pourquoi « signale ce qui n'est pas encore publié » ?
CAMILLE: Parce que certains chiffres d'une année sont annoncés tard. Et un rapport qui comble les trous avec l'année précédente sans le dire, c'est dangereux.
ANTOINE: Comment ça se passe concrètement ?
CAMILLE: Selon la page d'aide, Researcher peut d'abord vous poser des questions de clarification. Vous répondez, ou vous dites simplement « vas-y ». Ensuite, il cherche et analyse les sources, ce qui prend plus de temps qu'une réponse normale, et il vous rend un rapport organisé en sections, avec ses principales conclusions, des citations, et des pistes pour la suite. Il peut aussi inclure des graphiques.
ANTOINE: La vérification ?
CAMILLE: Pour chaque chiffre, ouvrez la citation et retrouvez le chiffre sur la page de l'Agence du revenu du Canada. Si la source citée est un blogue et pas une page officielle, considérez le chiffre comme non vérifié.
ANTOINE: Le piège ?
CAMILLE: Votre propre situation : vos droits de cotisation inutilisés, eux, se trouvent dans votre dossier personnel à l'Agence du revenu, pas sur le web. Researcher vous explique la règle, il ne connaît pas votre dossier. Et encore une fois, ce n'est pas un conseil financier personnalisé.
ANTOINE: L'après ?
CAMILLE: Vous arrivez chez votre conseiller avec un document sourcé et une liste de questions précises, au lieu d'une impression floue tirée de trois articles.

## Copilot, cas pratique numéro deux : préparer un gros achat

ANTOINE: Deuxième cas. Vous voulez remplacer votre vieux chauffe-eau, et vous hésitez entre un modèle classique et un chauffe-eau thermodynamique.
CAMILLE: L'avant : des soirées de comparatifs, des fiches techniques en anglais, et des avis contradictoires sur les forums.
ANTOINE: La demande exacte ?
CAMILLE: « Compare pour une maison de quatre personnes au Québec un chauffe-eau électrique classique et un chauffe-eau thermodynamique : prix d'achat typiques, coût d'installation, consommation annuelle, durée de vie, et programmes d'aide gouvernementaux ou d'Hydro-Québec en vigueur. Présente un tableau comparatif, indique la source et la date de chaque donnée, et sépare les faits des estimations. »
ANTOINE: « Sépare les faits des estimations ». C'est un peu notre devise.
CAMILLE: C'est la clé avec ce genre d'outil. Un coût d'installation typique, c'est une estimation ; un montant de subvention, c'est un fait, avec une date.
ANTOINE: Le résultat ?
CAMILLE: Un rapport avec un tableau comparatif et des sources. Et la page d'aide précise que vous pouvez modifier le rapport, le partager, ou vous en servir pour démarrer une présentation ou un document.
ANTOINE: La vérification ?
CAMILLE: Les programmes d'aide, toujours sur le site officiel du programme, parce qu'ils changent souvent et peuvent être suspendus. Et pour les prix, demandez deux soumissions réelles : le rapport vous donne un ordre de grandeur, pas un prix.
ANTOINE: Le piège ?
CAMILLE: Les sources d'autres pays. Une étude européenne sur les chauffe-eau thermodynamiques ne tient pas compte de notre hiver ni de nos tarifs d'électricité. Regardez d'où viennent les sources citées.
ANTOINE: L'après ?
CAMILLE: Une décision préparée en une soirée, avec un document que vous pouvez montrer à l'entrepreneur ou à votre conjoint.

## Copilot, cas pratique numéro trois : la paperasse d'un voyage

ANTOINE: Un troisième, plus court ?
CAMILLE: Allez. Vous partez en famille dans un pays où vous n'êtes jamais allés. La demande : « Fais un rapport sur les formalités pour un voyage de deux semaines de citoyens canadiens au Japon en avril : passeport, visa, assurance, conseils de santé, et avertissements du gouvernement du Canada. Utilise en priorité les pages officielles du gouvernement du Canada et du pays visité, avec la date de chaque page. Termine par une liste de vérification à cocher. »
ANTOINE: La vérification ?
CAMILLE: Les formalités d'entrée, toujours sur la page Conseils aux voyageurs du gouvernement du Canada et sur le site officiel du pays, juste avant de partir. Ça change.
ANTOINE: Le piège ?
CAMILLE: Prendre le rapport pour un document officiel. C'est une synthèse, utile pour ne rien oublier, mais ce n'est pas ce que regardera l'agent à la frontière.
ANTOINE: L'après : une liste de vérification au lieu de dix onglets ouverts.

## Copilot : le pas à pas pour essayer ce soir

ANTOINE: Le pas à pas, Camille ?
CAMILLE: Un : ouvrez l'application Microsoft Copilot et connectez-vous avec le compte Microsoft personnel qui porte l'abonnement Premium. C'est important, puisque les fonctions d'intelligence artificielle sont réservées au titulaire. Deux : sous Accueil, sélectionnez le plus dans la zone de discussion, puis Insights, puis Research a topic, c'est le libellé anglais de la page d'aide. Si vous ne le voyez pas, passez par Agents, puis More agents and plugins.
ANTOINE: Les menus peuvent être en anglais ou différents ?
CAMILLE: Oui. La page d'aide prévient elle-même que l'accueil est encore en déploiement, et que ce que vous voyez peut être différent. Et on n'a trouvé aucune liste officielle des langues prises en charge par Researcher. Donc testez en français, et voyez.
ANTOINE: Ensuite ?
CAMILLE: Trois : choisissez une vraie question qui vous occupe en ce moment, une question où vous avez besoin de sources. Quatre : écrivez votre demande avec les quatre ingrédients qu'on a utilisés : le contexte, les sources à privilégier, la date de chaque donnée, et la consigne de signaler ce qui manque. Cinq : répondez aux questions de clarification. Six : vérifiez trois citations au hasard.
ANTOINE: Côté confidentialité ?
CAMILLE: Pour les comptes professionnels, Microsoft précise que Researcher respecte les autorisations et les règles de conformité de l'entreprise. Pour les particuliers, la page de Researcher ne dit rien sur l'utilisation des données. Microsoft renvoie à une page dédiée, « Copilot dans les applications Microsoft 365 pour la maison : vos données et votre confidentialité », qu'on vous invite à lire. On n'a pas vérifié son contenu pour cet épisode, donc on ne vous en dira pas plus.
ANTOINE: Le verdict ?
CAMILLE: À tester, si vous êtes abonné Premium. C'est probablement la fonction exclusive la plus utile de l'abonnement pour la recherche personnelle. Par contre, ce n'est pas à elle seule une raison de passer de Personnel à Premium : faites d'abord le calcul. De cent quinze à deux cent soixante-dix dollars canadiens par an, ça fait cent cinquante-cinq dollars de plus.

## Conclusion

ANTOINE: Récapitulons. Côté Claude Pro, Cowork dans chaque conversation : Claude fait le travail sur vos fichiers et peut tourner tout seul avec les tâches planifiées. Verdict : à tester, avec un dossier dédié et l'approbation manuelle pour le sensible.
CAMILLE: Côté Microsoft 365 Premium, Researcher : des rapports de recherche avec sources, réservés au titulaire de l'abonnement. Verdict : à tester pour les abonnés Premium, en vérifiant toujours les citations.
ANTOINE: Et un point commun aux deux : la qualité du résultat dépend de la qualité de la demande. Contexte, sources à privilégier, dates, et la consigne de dire ce qui manque.
CAMILLE: Et un sujet qu'on garde à l'œil pour un prochain épisode : la page de Microsoft sur les limites d'utilisation mentionne Copilot Cowork, en préversion, avec une utilisation limitée pour les abonnés Premium, et uniquement aux États-Unis et au Canada pour l'instant. On ira vérifier ce que ça permet concrètement.
ANTOINE: Merci de nous avoir écoutés. À demain, pour une nouvelle fonctionnalité de Claude, une nouvelle fonctionnalité de Copilot, et de nouveaux cas pratiques.
CAMILLE: Bonne soirée, et bons essais !
