# Deal'IA, épisode 6 : le fonds de roulement calculé dans Google Sheets, un plan de relève relu dans Google Docs, et un tableau de bord du flux de dossiers

## Ouverture

JULIEN: Bonjour et bienvenue dans Deal'IA, l'émission qui cherche ce que l'intelligence artificielle change concrètement dans le monde des transactions et des P M E au Canada. Je suis Julien.
CLAIRE: Et moi Claire. Notre méthode ne change pas. On s'adresse à l'investisseur en capital-investissement, au banquier d'affaires qui accompagne des rachats de P M E dont le B A I I A est inférieur à cinq millions de dollars, à l'administrateur de ces P M E et à leur P D G. On ne retient que des nouveautés des six derniers mois, vérifiées sur les pages officielles des éditeurs, en priorité dans Claude Pro et dans Copilot pour Microsoft trois cent soixante-cinq Premium.
JULIEN: Et nos deux rappels habituels. Rien de ce qu'on dit n'est un conseil financier, juridique ou fiscal personnalisé. Et aucune donnée réelle de transaction ou de client dans un outil grand public : on anonymise, on relit son entente de confidentialité, ou on passe par une offre entreprise.
CLAIRE: Aujourd'hui, on s'intéresse à tous ceux qui travaillent dans Google plutôt que dans Microsoft. Beaucoup de P M E canadiennes, et pas mal de petits fonds, vivent dans Google Docs et Google Sheets. Et Anthropic a quelque chose pour eux.
JULIEN: Premier sujet : Claude directement dans Google Docs, Sheets et Slides. C'est en bêta publique depuis le six octobre, et c'est compris dans Pro. Avec une banquière d'affaires qui calcule le fonds de roulement normal d'une cible, et un P D G qui fait relire son plan de relève familiale.
CLAIRE: Deuxième sujet : Claude Data, les tableaux de bord de Claude, devenus officiels le dix novembre. Avec un investisseur qui veut enfin voir son flux de dossiers en un coup d'œil. Et on vous dira honnêtement pour qui ce n'est pas encore utile.
JULIEN: Et on terminera par un point sur Microsoft, par ce qu'on a écarté cette semaine, et par une petite nouvelle pratique qui concerne les abonnés Pro aujourd'hui même.

## Claude dans Google Docs, Sheets et Slides : ce que c'est

JULIEN: Claire, de quoi parle-t-on exactement ?
CLAIRE: D'un module complémentaire, qu'Anthropic appelle Claude for Google Workspace. Il est en bêta publique depuis le six octobre deux mille vingt-six, selon les notes de version officielles. Concrètement, Claude s'ouvre dans un panneau latéral, à côté du document, du chiffrier ou de la présentation que vous avez ouvert. Il lit le fichier, voit ce que vous avez sélectionné, et fait les modifications directement dedans.
JULIEN: Et qui y a droit ?
CLAIRE: La page d'aide est explicite : Pro, Max, Ultra, Team et Enterprise. Donc pas l'offre gratuite. On l'installe depuis la boutique des applications de Google Workspace. Et il faut un compte Google qui a le droit d'installer ces applications : dans certaines organisations, l'administrateur les bloque.
JULIEN: Qu'est-ce qu'il sait faire, application par application ?
CLAIRE: Dans Docs, il réécrit, restructure, résume, et il répond à vos questions sur le document en citant les passages. Dans Sheets, la page parle de bâtir des modèles, d'écrire et de corriger des formules, de nettoyer des données. Le billet de lancement ajoute les tableaux croisés dynamiques et les graphiques natifs de Sheets. Dans Slides, il crée ou remet en forme des diapositives et ajoute des graphiques.
JULIEN: Et il modifie sans demander ?
CLAIRE: Non, pas par défaut. Le mode par défaut s'appelle « demander avant les modifications » : Claude décrit chaque action et attend que vous cliquiez sur Autoriser. Il existe un second mode, « accepter toutes les modifications », mais même là, les liens, les images externes et les changements de partage demandent toujours votre accord.
JULIEN: Il y a aussi une version qui part de la conversation, non ?
CLAIRE: Oui. Des connecteurs Docs, Sheets et Slides, eux aussi en bêta, font l'inverse : vous partez de Claude, et il crée ou modifie vos fichiers Google depuis la conversation. Et l'accès de Claude suit vos permissions de partage Google existantes.
JULIEN: Et le prix ?
CLAIRE: C'est inclus dans l'abonnement. La page tarifaire officielle affiche Pro à vingt dollars par mois, ou dix-sept par mois en annuel, sans préciser la devise. Prix en dollars canadiens non vérifié au moment de l'enregistrement. La page d'aide ne mentionne aucune restriction régionale.

## Google Sheets : le cas du fonds de roulement normal

JULIEN: Premier cas. Une banquière d'affaires dans une petite boutique de Halifax, appelons-la Maude. Exemple entièrement fictif. Elle accompagne la vente d'une entreprise de distribution de fruits de mer, avec un B A I I A d'environ deux millions et demi de dollars.
CLAIRE: Et elle arrive à un moment classique de la négociation : le fonds de roulement. L'acheteur veut fixer une cible de fonds de roulement normal dans la convention d'achat. Si, à la clôture, le fonds de roulement est inférieur à la cible, le prix baisse. S'il est supérieur, le prix monte, selon ce que les parties négocient.
JULIEN: Et dans la distribution de fruits de mer, c'est très saisonnier.
CLAIRE: Exactement. Les stocks et les comptes clients bougent énormément entre l'été et l'hiver. Prendre un seul mois comme référence, c'est la recette d'une mauvaise surprise. Maude a donc, dans Google Sheets, les bilans mensuels des vingt-quatre derniers mois, tirés de la comptabilité. Pour l'essai, elle travaille sur une copie où le nom de l'entreprise et les noms des clients ont été remplacés.
JULIEN: Et qu'est-ce qu'elle demande à Claude ?
CLAIRE: Elle ouvre le panneau et elle écrit : « Dans un nouvel onglet, calcule pour chacun des vingt-quatre mois le fonds de roulement d'exploitation : comptes clients, plus stocks, plus frais payés d'avance, moins comptes fournisseurs et charges à payer. Exclus l'encaisse, la dette bancaire et la portion courante de la dette à long terme. Calcule ensuite la moyenne des douze derniers mois et la moyenne des vingt-quatre mois. Ajoute un graphique mensuel. Et signale les mois où une ligne varie de plus de trente pour cent par rapport au mois précédent. N'écris aucune valeur en dur : uniquement des formules qui renvoient aux cellules sources. »
JULIEN: Et le résultat ?
CLAIRE: Claude propose ses actions une par une : créer l'onglet, écrire les formules, ajouter le graphique. Maude autorise chaque étape. À la fin, elle a un tableau mensuel, deux moyennes, un graphique qui montre bien le creux de l'hiver, et une liste de trois mois signalés.
JULIEN: Et la vérification ?
CLAIRE: Trois contrôles. D'abord, elle clique sur quelques cellules pour vérifier que les formules renvoient bien aux bonnes lignes du bilan. Ensuite, elle refait à la main le calcul d'un mois, pour comparer. Et enfin, elle regarde les trois mois signalés. Dans notre exemple fictif, l'un d'eux correspond à un gros achat de stock avant une hausse de prix d'un fournisseur. C'est exactement le genre d'élément qu'on va devoir expliquer, ou normaliser, dans la négociation.
JULIEN: Et le piège ?
CLAIRE: Il y en a deux. Le premier, c'est la définition. Ce qui entre ou non dans le fonds de roulement se négocie, et c'est la convention d'achat qui fait foi. Claude applique la définition que vous lui donnez ; il ne sait pas ce que l'acheteur va contester. Le deuxième piège, c'est la tentation de lui laisser choisir la période de référence. Douze mois ou vingt-quatre mois, avec ou sans le mois exceptionnel, c'est une décision de négociation, et elle doit rester celle de la banquière et de son client, avec leurs comptables et leurs avocats.
JULIEN: Et l'avant / après ?
CLAIRE: Avant, Maude passait facilement une demi-journée à monter ce tableau et à le vérifier. Après, on fait l'hypothèse d'une heure environ, vérification comprise. C'est une hypothèse, pas une mesure. Le vrai gain, selon nous, c'est surtout que les mois atypiques sont repérés d'entrée de jeu, avant que l'acheteur ne les trouve.
JULIEN: Une limite technique à connaître ?
CLAIRE: Oui. Le module ne fonctionne que dans les fichiers Google natifs. Si le vendeur vous envoie un fichier Excel, il faut d'abord le convertir en format Google Sheets. Et une même opération s'arrête au bout de six minutes : pour un très gros classeur, mieux vaut découper la demande.

## Google Docs : le cas du plan de relève

JULIEN: Deuxième cas, cette fois du côté du P D G. Un dirigeant d'une entreprise familiale de Sherbrooke, appelons-le Normand. Toujours un exemple fictif. Une entreprise d'usinage, B A I I A d'environ trois millions de dollars, fondée par son père. Normand a soixante-deux ans, et il prépare le transfert à deux de ses enfants, avec un directeur financier externe à la famille.
CLAIRE: Et il a un document de travail dans Google Docs : le plan de relève. Une trentaine de pages, écrites à plusieurs mains sur deux ans. Le conseil consultatif de l'entreprise doit en discuter le mois prochain.
JULIEN: Et le problème ?
CLAIRE: Le document est devenu illisible. Des sections se répètent, d'autres se contredisent, et personne ne sait plus très bien qui doit faire quoi, ni quand. Normand veut une version claire avant la rencontre.
JULIEN: Qu'est-ce qu'il demande ?
CLAIRE: En deux temps. D'abord des questions, parce que Docs permet de poser des questions avec des réponses qui citent le document. Il écrit : « Où le document dit-il qui assure la direction si je deviens inapte de façon soudaine ? Cite les passages. Et indique-moi s'il y a des passages qui se contredisent sur ce point. »
JULIEN: Et ?
CLAIRE: Dans notre exemple, Claude trouve deux passages, à des pages différentes. L'un nomme la fille aînée comme présidente par intérim. L'autre, écrit un an plus tôt, confie l'intérim au directeur financier. C'est exactement la contradiction qu'il fallait trouver avant la réunion, pas pendant.
JULIEN: Et le deuxième temps ?
CLAIRE: Il demande : « Propose une nouvelle structure pour ce document, en cinq parties : gouvernance, rôles des successeurs, transfert de la propriété, plan de formation, et communication aux employés et aux clients. Ne supprime aucune information. Signale par un commentaire en marge tout ce qui reste à décider. À la fin, ajoute un tableau des prochaines étapes avec un responsable et une échéance pour chacune. »
JULIEN: Il y a un problème avec cette demande, non ?
CLAIRE: Oui, et c'est le premier piège : la page d'aide dit clairement que Claude ne peut ni lire, ni écrire, ni résoudre de commentaires dans Docs. Il faut donc reformuler : « Signale ce qui reste à décider en le mettant entre crochets, en gras. » Autre limite : Claude ne peut pas accepter ou refuser les suggestions de modification. Ses changements sont des modifications directes. Pour les grosses réécritures, le billet de lancement précise qu'il propose des cartes de suggestion que vous appliquez ou rejetez.
JULIEN: Donc, conseil pratique ?
CLAIRE: Faire une copie du document avant de commencer, et comparer avec l'historique des versions de Google Docs. Comme ça, si une phrase importante a disparu, on la retrouve.
JULIEN: Et les autres pièges ?
CLAIRE: Le fond. Un plan de relève touche à la fiscalité du transfert, au gel successoral, à la convention entre actionnaires, au financement de l'achat des actions par les enfants. Claude peut mettre de l'ordre dans le texte, il ne remplace ni le fiscaliste, ni le notaire, ni l'avocat. Et il ne faut surtout pas lui demander de trancher une question fiscale. On rappelle d'ailleurs que les règles sur les transferts d'entreprise familiale sont techniques : on ne les cite pas ici sans les avoir lues sur une source officielle, et c'est le travail des professionnels.
JULIEN: Et la confidentialité ?
CLAIRE: C'est délicat ici, parce que le document parle de la famille, de la santé et de l'argent. Sur ce module, la page d'aide d'Anthropic dit qu'Anthropic n'utilise pas ce contenu pour entraîner ses modèles, que les entrées et les sorties sont supprimées dans un délai de trente jours, sauf exceptions décrites dans sa politique de conservation, et que l'historique de discussion n'est stocké que dans votre navigateur. Pour Pro, Max et Ultra, ce sont les conditions grand public qui s'appliquent. Et la conservation zéro n'est pas offerte. Pour un document aussi sensible, notre conseil reste d'enlever les informations de santé et les montants personnels avant de commencer.
JULIEN: Et l'avant / après ?
CLAIRE: Avant, une fin de semaine à relire et réorganiser, avec le risque de rater une contradiction. Après, notre hypothèse : deux à trois heures, relecture comprise.

## Google Workspace : pas à pas et verdict

JULIEN: Le pas à pas pour essayer ce soir ?
CLAIRE: Un. Ouvrez la boutique des applications Google Workspace, cherchez Claude, et installez le module avec votre compte Google. Deux. Ouvrez un chiffrier sans données confidentielles, par exemple les états financiers publics d'une société cotée canadienne, et ouvrez le panneau de Claude. Trois. Demandez un calcul de fonds de roulement sur quelques trimestres, en exigeant des formules et pas des valeurs en dur. Quatre. Laissez le mode par défaut et lisez chaque action avant de l'autoriser. Cinq. Vérifiez deux cellules à la main.
JULIEN: Pour une diapositive, on peut aussi tester dans Slides ?
CLAIRE: Oui, avec une réserve : les graphiques créés pour Slides sont des images qui ne se mettent pas à jour toutes seules. Si les chiffres changent, il faut refaire le graphique.
JULIEN: Le verdict ?
CLAIRE: À tester, pour tous ceux qui travaillent déjà dans Google Workspace : banquiers de petites boutiques, investisseurs de petits fonds, P D G de P M E. C'est une bêta, donc on vérifie tout. Et si vous êtes entièrement sur Microsoft, pas besoin de changer : l'équivalent existe déjà avec Copilot dans Excel, et on en a parlé dans l'épisode un.

## Claude Data : ce que c'est

JULIEN: Deuxième sujet, Claude Data. Claire, c'est quoi ?
CLAIRE: Ce sont les tableaux de bord de Claude. La fonction était en bêta sous le nom de Claude Dashboards depuis le huit octobre. Le dix novembre deux mille vingt-six, selon les notes de version, elle est passée en disponibilité générale sous le nom de Claude Data. Vous décrivez ce que vous voulez comprendre, et Claude construit un tableau de bord interactif à partir de vos données.
JULIEN: Et qui y a droit ?
CLAIRE: La page d'aide dit : Pro, Max, Ultra, Team et Enterprise. Sur le Web, l'ordinateur et le mobile. Et ça compte dans les limites d'utilisation de votre abonnement, sans chiffre précis.
JULIEN: Qu'est-ce qu'il y a de nouveau avec la version officielle ?
CLAIRE: Plusieurs choses. Des récits de données : Claude peut rédiger, à partir de vos indicateurs, une histoire qui défile à l'écran, une courte vidéo commentée, ou une analyse écrite, que vous relisez avant de la partager. Un historique des modifications, pour voir qui a changé quoi et revenir à une version antérieure. Une mise en cache pour que ça s'ouvre plus vite. Et deux fonctions encore en bêta : les requêtes certifiées, et le partage en direct.
JULIEN: Et la grande condition, c'est quoi ?
CLAIRE: Il faut un connecteur de données. La page cite des entrepôts de données, comme BigQuery, Snowflake, Databricks ou Amazon Redshift, ou une autre application connectée à Claude, comme Salesforce. La page ne dit pas si un simple fichier Excel ou C S V téléversé suffit. Et c'est là que ça se complique pour beaucoup de P M E.
JULIEN: Parce qu'une P M E avec deux millions de B A I I A n'a pas d'entrepôt de données.
CLAIRE: Très rarement, en tout cas. D'où notre cas pratique, qui vise plutôt un fonds.

## Claude Data : le tableau de bord du flux de dossiers

JULIEN: Un investisseur dans un fonds de capital-investissement de Vancouver, appelons-le Kevin. Exemple fictif. Le fonds investit dans des P M E de l'Ouest canadien, et il suit tout son flux de dossiers dans Salesforce : chaque teaser reçu, chaque banquier qui l'a envoyé, chaque étape franchie.
CLAIRE: Et son problème, c'est la réunion mensuelle des associés. Chaque mois, un analyste exporte les données, les met en forme dans un tableur, et fait des graphiques. Une journée de travail, et les chiffres sont déjà vieux le jour de la réunion.
JULIEN: Qu'est-ce que Kevin demande ?
CLAIRE: Après avoir connecté Salesforce à Claude, il écrit : « Construis un tableau de bord de notre flux de dossiers depuis le début de l'année : nombre de dossiers reçus par mois, répartition par secteur et par province, taux de passage d'une étape à l'autre, de la réception à la lettre d'intention, et classement des sources, c'est-à-dire des banquiers et des intermédiaires, selon le nombre de dossiers qui ont dépassé la première analyse. Je veux savoir quels intermédiaires nous envoient des dossiers qui correspondent vraiment à notre thèse. »
JULIEN: Et le résultat ?
CLAIRE: Un tableau de bord interactif, avec les graphiques demandés. Et un récit de données, que Kevin peut relire avant la réunion. Dans notre exemple, on voit que deux banquiers envoient beaucoup de dossiers, mais qu'aucun n'a passé la première analyse, alors qu'un troisième envoie peu de dossiers, mais presque tous pertinents.
JULIEN: Et la vérification ?
CLAIRE: Comparer trois ou quatre chiffres avec un rapport tiré directement de Salesforce, et repérer les dossiers sans source ou sans secteur.
JULIEN: Les pièges ?
CLAIRE: Le premier, c'est la qualité des données. Si l'équipe ne met pas à jour les étapes dans Salesforce, le plus beau tableau de bord du monde raconte une histoire fausse. Le deuxième, c'est la fraîcheur. La page d'aide précise que le tableau de bord ne se rafraîchit pas selon un horaire : les données sont mises à jour quand quelqu'un l'ouvre et qu'elles sont dues. Le troisième, c'est le partage.
JULIEN: Pourquoi le partage ?
CLAIRE: Parce que le partage en direct, encore en bêta, fonctionne avec vos accès à vous. Toute personne avec qui vous partagez voit les résultats, même sans avoir accès à la source. Elle ne peut pas lancer d'autres requêtes, seulement voir celles que vous avez approuvées. Mais si vous partagez par erreur un tableau de bord qui contient des noms de cibles, vous venez de diffuser une information confidentielle. Et la page dit que tout ce que vous créez est privé au départ, mais peut être partagé, y compris hors de votre organisation.
JULIEN: Et sur le stockage des données ?
CLAIRE: La page d'aide de Claude Data ne décrit pas comment les données sont stockées ou traitées ; elle renvoie à la politique de confidentialité. Donc : information de sécurité non trouvée dans les sources publiques consultées, pour cette fonction en particulier. Pour un fonds, la vraie question est contractuelle : est-ce que des données sur des cibles, reçues sous entente de confidentialité, peuvent transiter par un compte Pro personnel ? Souvent, la réponse est non, et il faut une offre Team ou Enterprise.
JULIEN: Et l'avant / après ?
CLAIRE: Avant, une journée d'analyste par mois. Après, notre hypothèse, c'est une à deux heures pour construire le tableau la première fois, puis quelques minutes de vérification chaque mois. Encore une hypothèse.

## Claude Data : pas à pas et verdict

JULIEN: Le pas à pas pour ce soir ?
CLAIRE: Si vous avez déjà une application connectée à Claude qui contient des données, ouvrez une conversation et demandez un tableau de bord simple, en décrivant ce que vous voulez apprendre. Sinon, ne forcez pas : sans connecteur de données, la fonction n'est pas faite pour vous aujourd'hui.
JULIEN: Le verdict ?
CLAIRE: À surveiller. Pour un fonds qui a déjà un C R M bien tenu et une offre adaptée, c'est prometteur, surtout les récits de données pour les réunions d'associés. Mais pour la plupart des P M E du lower mid market, sans entrepôt de données, c'est encore loin. On veut savoir si les fichiers téléversés deviendront une source possible, et ce que donnent les fonctions en bêta.

## Point sur Microsoft

JULIEN: Et chez Microsoft, cette semaine ?
CLAIRE: On a lu le récapitulatif officiel des nouveautés de Copilot de novembre, publié par Microsoft fin novembre. Il annonce notamment l'édition complète de Word, Excel et PowerPoint directement dans l'application Copilot, des améliorations des Workspaces, et beaucoup de nouveautés pour PowerPoint. Mais le billet ne dit pas quelles offres en profitent, et ne mentionne ni Microsoft trois cent soixante-cinq Premium, ni le Canada.
JULIEN: Et la page officielle de Premium ?
CLAIRE: Sa dernière mise à jour date du huit octobre. Elle parle de Copilot dans Word, Excel, PowerPoint, Outlook et OneNote, et d'un usage étendu de certaines fonctions, mais ne mentionne aucune de ces nouveautés. Donc, comme la semaine dernière, faute de confirmation officielle pour l'offre grand public, on n'en fait pas un sujet.

## Ce qu'on a écarté, et conclusion

JULIEN: Ce qu'on a écarté. Deux outils spécialisés lancés le trente novembre, connus par leurs communiqués. Capsa lance les Juniors, des agents d'I A pour les investisseurs en capital privé, qui peuvent par exemple passer en revue les classeurs de vérification diligente financière ou enregistrer les dossiers reçus dans un C R M. Mais c'est un accès anticipé pour les clients de Capsa, sans prix publié, et le communiqué parle des États-Unis et de la région Europe, Moyen-Orient et Afrique, pas du Canada.
CLAIRE: Et Dillion AI, un service géré de vérification diligente, avec des analystes humains qui supervisent l'I A. L'éditeur affirme réduire les coûts jusqu'à quatre-vingt-dix pour cent, mais c'est sa déclaration, pas un résultat indépendant. Aucun prix publié, et le communiqué ne dit pas où le service est offert. On garde les deux en réserve.
CLAIRE: Et la petite nouvelle pratique promise. Selon les notes de version d'Anthropic, le modèle Claude Sonnet quatre point six quitte le sélecteur de modèles aujourd'hui même, le huit décembre, pour les offres Free, Pro, Max et Ultra. Anthropic recommande de passer à Sonnet cinq point cinq. Si vous aviez une conversation de travail en cours avec l'ancien modèle, c'est le moment de la reprendre avec le nouveau, et de revérifier les résultats importants.
JULIEN: Récapitulons. Claude dans Google Docs, Sheets et Slides, en bêta depuis le six octobre, compris dans Pro : à tester, pour calculer un fonds de roulement normal ou remettre de l'ordre dans un plan de relève, en gardant la main sur chaque modification.
CLAIRE: Claude Data, officiel depuis le dix novembre, compris dans Pro mais qui exige un connecteur de données : à surveiller, utile pour un fonds au C R M bien tenu, pas encore pour la plupart des P M E.
JULIEN: Et chez Microsoft, rien de confirmé pour Premium cette semaine.
CLAIRE: Merci de nous avoir écoutés. Demain, nouveaux outils, nouveaux cas.
JULIEN: À demain, et bonnes transactions.
