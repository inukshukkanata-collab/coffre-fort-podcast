# Coffre-Fort — Épisode 4 : Importer sans connexion

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

THOMAS: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Thomas.

ÉLISE: Et moi, Élise. Hier, on a dessiné le modèle de données : des événements plutôt que des soldes, des transactions en partie double, des lots fiscaux.

THOMAS: Une belle base de données, bien rangée…

ÉLISE: Et complètement vide !

THOMAS: Voilà. Aujourd'hui, on la remplit. Et avec une contrainte qui, franchement, rend l'exercice intéressant : on ne se connecte jamais à la banque.

ÉLISE: Alors je vais faire l'avocate du diable tout de suite. Finary, Kubera, Wealthica, ils se connectent à tes comptes, et hop, tout arrive tout seul. C'est quand même confortable, non ?

THOMAS: C'est très confortable, oui. Je ne vais pas prétendre le contraire.

ÉLISE: Mais ?

THOMAS: Mais ce confort a un prix. Un agrégateur, c'est un tiers qui détient un accès permanent à tes comptes, et qui voit passer toute ta vie financière. Et quand le lien casse, ce qui arrive souvent, tu te retrouves avec des trous dans ton historique.

ÉLISE: Ça, c'est vrai. J'ai déjà eu des mois entiers qui manquaient dans une application, sans m'en rendre compte.

THOMAS: Donc notre pari, c'est l'inverse. L'utilisateur télécharge lui-même ses relevés, sur le site de sa banque, et les donne à l'application. Notre travail, c'est que cette étape soit tellement simple qu'elle ne coûte presque rien.

## Le tour des formats

ÉLISE: Bon. Alors, quand je vais sur le site de ma banque, on me propose quoi, en général ?

THOMAS: Ça dépend des banques, mais tu retrouves souvent les mêmes familles. Du C S V, un simple tableau. Du O F X, parfois appelé Q F X. Du Q I F, plus ancien. Et sinon, le relevé P D F.

ÉLISE: On les prend un par un ?

THOMAS: Allez. Le C S V, d'abord. Des valeurs séparées par des virgules. C'est le format le plus répandu…

ÉLISE: Et j'imagine, le plus pénible ?

THOMAS: Exactement ! Parce qu'il n'y a pas vraiment de norme. Chaque banque choisit ses colonnes, l'ordre des colonnes, le format des dates, et même le séparateur.

ÉLISE: Le séparateur ?

THOMAS: En français, la virgule sert déjà pour les décimales. Alors beaucoup de banques francophones utilisent le point-virgule pour séparer les colonnes. Et la date, c'est jour, mois, année, ou mois, jour, année ? Le trois avril ou le quatre mars ?

ÉLISE: Ah oui, ça, c'est un piège classique.

THOMAS: Ajoute les accents mal encodés, une colonne pour les débits et une autre pour les crédits chez une banque, une seule colonne avec des montants négatifs chez une autre…

ÉLISE: D'accord, j'ai compris. Le C S V, c'est la jungle. Et le O F X ?

THOMAS: Le O F X, c'est l'inverse. Open Financial Exchange, un format créé à la fin des années quatre-vingt-dix par Microsoft, Intuit et CheckFree. Il est structuré, documenté, et surtout, chaque transaction porte un identifiant unique fourni par la banque.

ÉLISE: Et pourquoi c'est si important, cet identifiant ?

THOMAS: Parce qu'il règle le problème des doublons. Si tu importes deux fois le même mois, l'application reconnaît les transactions qu'elle connaît déjà. On y revient tout à l'heure.

ÉLISE: Et le Q I F ?

THOMAS: Le Q I F, c'est l'ancêtre. Un format texte de Quicken, où chaque ligne commence par une lettre : D pour la date, T pour le montant, P pour le bénéficiaire. Simple, mais pas d'identifiant unique, et des dates souvent ambiguës.

ÉLISE: Donc on le supporte, mais sans enthousiasme.

THOMAS: C'est ça. Pour les vieux historiques, il rend encore service.

## Rendre le C S V supportable

ÉLISE: Revenons à la jungle. Comment on rend le C S V supportable pour quelqu'un qui n'a aucune envie de jouer avec des colonnes ?

THOMAS: Avec trois idées. La première : la détection automatique. L'application regarde le fichier et devine le séparateur, l'encodage, le format des dates et le rôle de chaque colonne.

ÉLISE: Elle devine comment ?

THOMAS: Avec des règles assez simples, en fait. Une colonne où toutes les valeurs ressemblent à des dates, c'est probablement la date. Si une valeur dépasse douze en première position, on sait que c'est le jour qui vient en premier.

ÉLISE: Ah, c'est malin. Et si elle se trompe ?

THOMAS: C'est la deuxième idée : un aperçu, avant tout enregistrement. L'utilisateur voit les dix premières transactions telles qu'elles seront importées, et peut corriger une colonne d'un clic.

ÉLISE: Et la troisième ?

THOMAS: Le modèle mémorisé. Une fois que tu as importé un fichier de ta banque, l'application retient la correspondance. Le mois suivant, tu glisses le fichier, et c'est fini.

ÉLISE: C'est un peu ce que fait Portfolio Performance, non ?

THOMAS: Tout à fait. Son assistant d'import C S V permet d'enregistrer des configurations. Et Wealthfolio propose aussi une correspondance de colonnes à l'import. On s'en inspire directement.

ÉLISE: Et ces modèles, on pourrait les partager entre utilisateurs ?

THOMAS: Hmm, bonne question. Oui, sous forme de petits fichiers de description, sans aucune donnée personnelle dedans. Un utilisateur crée le modèle pour sa banque, et les autres peuvent l'importer. Mais l'application ne va jamais les chercher sur internet toute seule.

## Les relevés P D F

ÉLISE: Bon, maintenant, le cas difficile. Moi, pour certains comptes, je n'ai que des relevés P D F. Mon régime de retraite au travail, par exemple.

THOMAS: C'est très courant. Et là, il faut distinguer deux cas. Le P D F « numérique », généré par un ordinateur, qui contient vraiment du texte. Et le P D F « scanné », qui n'est qu'une image.

ÉLISE: Le premier est plus facile, je suppose.

THOMAS: Oui. macOS sait extraire le texte d'un P D F avec sa propre bibliothèque, avec la position de chaque mot sur la page. Et à partir des positions, on reconstitue les lignes et les colonnes du tableau.

ÉLISE: Et pour le scanné ?

THOMAS: Là, on utilise la reconnaissance de texte. Et bonne nouvelle : Apple fournit un moteur de reconnaissance de texte, dans le cadre Vision, qui tourne entièrement sur le Mac et qui lit le français.

ÉLISE: Donc on ne passe pas par un service en ligne de reconnaissance de texte.

THOMAS: Jamais. L'image du relevé ne quitte pas le Mac.

ÉLISE: D'accord. Mais attends, une fois qu'on a le texte, il faut encore comprendre ce qui est une date, un montant, une description. Est-ce qu'on demande à l'intelligence artificielle de le faire ?

THOMAS: Ah, je savais que tu allais poser la question.

ÉLISE: Évidemment, c'est le sujet de la série !

THOMAS: Alors, la réponse est nuancée. Un petit modèle de langage local peut aider à repérer la structure d'un relevé qu'on n'a jamais vu. Mais souviens-toi du modèle de menace.

ÉLISE: L'injection d'instructions. Le texte caché dans le P D F.

THOMAS: Exactement. Donc le modèle propose une interprétation, mais il n'a pas le dernier mot. Ce qui décide, ce sont des vérifications déterministes.

ÉLISE: Lesquelles ?

THOMAS: La plus puissante, c'est la réconciliation. Presque tous les relevés indiquent un solde d'ouverture et un solde de clôture. Si le solde d'ouverture, plus toutes les transactions extraites, ne donne pas exactement le solde de clôture, au cent près, alors l'extraction est fausse.

ÉLISE: Oh, j'aime beaucoup ça. C'est la partie double d'hier, appliquée à l'import.

THOMAS: C'est exactement le même esprit. Et quand ça ne réconcilie pas, l'application montre l'écart et les lignes douteuses, au lieu d'enregistrer des chiffres faux en silence.

## Le cas des comptes de placement

ÉLISE: Jusqu'ici, on a surtout parlé de comptes bancaires. Mais pour un compte de courtage, c'est plus compliqué, non ?

THOMAS: Nettement plus compliqué, oui. Une ligne de compte chèques, c'est une date, un montant, une description. Une ligne de courtage, c'est un type d'opération, un titre, une quantité, un prix, des frais, une devise, parfois un taux de change.

ÉLISE: Et chaque courtier l'écrit à sa façon, j'imagine.

THOMAS: Évidemment. L'un écrit « achat », l'autre « buy », un troisième met un code à trois lettres. Alors l'application a une table de correspondance pour les types d'opérations : achat, vente, dividende, intérêts, frais, retenue d'impôt, transfert, fractionnement.

ÉLISE: Et le titre lui-même ? Comment l'application sait de quelle action on parle ?

THOMAS: C'est la question de l'identification. Le plus fiable, c'est le code I S I N, un identifiant international à douze caractères. Malheureusement, beaucoup de relevés ne donnent que le symbole boursier, ou même juste le nom.

ÉLISE: Et un symbole, ça peut être ambigu ?

THOMAS: Très. Le même symbole peut désigner deux sociétés différentes sur deux bourses différentes. Et le nom, n'en parlons pas : « Banque Royale », « R B C », « Royal Bank of Canada »…

ÉLISE: Donc on fait comment ?

THOMAS: La première fois, l'application propose une correspondance, et l'utilisateur confirme. Ensuite, elle mémorise : ce symbole, chez ce courtier, c'est cet actif-là. Une seule confirmation par titre, pour toujours.

ÉLISE: Et pas de recherche en ligne pour retrouver le titre ?

THOMAS: Non. On peut fournir avec l'application une petite liste des titres les plus courants, mise à jour avec l'application elle-même. Mais aucune requête ne part au moment de l'import.

ÉLISE: Et pour les dividendes ? Moi, je vois souvent deux lignes : le dividende, et une retenue d'impôt juste à côté.

THOMAS: Bien vu. C'est typique des dividendes américains dans un compte non enregistré. L'application regroupe les deux lignes en une seule transaction équilibrée : le dividende brut, la retenue, et le montant net qui arrive dans la partie liquide.

ÉLISE: Comme ça, au moment de la déclaration de revenus, on retrouve la retenue.

THOMAS: Exactement. Et ça nous servira dans l'épisode sur la fiscalité, parce que cette retenue peut donner droit à un crédit pour impôt étranger.

ÉLISE: Hmm, attends. Et si le courtier ne propose aucun export ? Ça arrive encore ?

THOMAS: Ça arrive, oui. Dans ce cas, il reste la saisie manuelle, rendue aussi rapide que possible : un formulaire intelligent, qui reprend le dernier prix connu, propose les titres déjà détenus, et calcule les frais. Et pour les comptes qui bougent peu, une simple mise à jour de solde une fois par trimestre suffit souvent.

## Les doublons

ÉLISE: On a parlé des doublons tout à l'heure. Concrètement, comment ça se passe ?

THOMAS: Imagine que tu télécharges ton relevé du premier au trente et un mars. Puis, deux semaines plus tard, un relevé du quinze mars au quinze avril.

ÉLISE: Il y a deux semaines en commun.

THOMAS: Voilà. Avec du O F X, c'est simple : les identifiants uniques disent quelles transactions existent déjà. Avec du C S V ou du P D F, on n'a pas d'identifiant, alors on compare la date, le montant et la description.

ÉLISE: Mais deux cafés au même prix, le même jour, au même endroit, ce sont deux vraies transactions !

THOMAS: Exactement, et c'est pour ça qu'on ne supprime jamais un doublon automatiquement quand il y a un doute. On regarde aussi l'ordre des transactions dans le fichier, et le nombre d'occurrences. Si le nouveau fichier contient deux cafés identiques et que la base n'en a qu'un, on en ajoute un.

ÉLISE: Et dans les cas vraiment ambigus ?

THOMAS: On demande. Une petite liste : « ces trois transactions ressemblent à des transactions existantes, les ignorer ? » Et l'utilisateur tranche.

## Le parcours d'import

ÉLISE: Bon, si je résume le parcours du point de vue de l'utilisateur, ça donne quoi ?

THOMAS: Tu glisses un fichier sur la fenêtre. L'application reconnaît le format, et si possible la banque, grâce aux modèles mémorisés.

ÉLISE: D'accord.

THOMAS: Elle affiche un aperçu : le nombre de nouvelles transactions, les doublons écartés, et le résultat de la réconciliation. Tu confirmes, et c'est enregistré.

ÉLISE: Et si je me rends compte d'une erreur le lendemain ?

THOMAS: Chaque import forme un lot, avec un identifiant. Tu peux annuler l'import entier en un clic, et toutes ses transactions disparaissent, proprement, avec une trace dans le journal.

ÉLISE: Et le fichier d'origine, on le garde ?

THOMAS: Au choix de l'utilisateur. Si on le garde, il est chiffré dans la base, comme on l'a dit dans le modèle de menace. Sinon, on ne garde qu'une empreinte, pour savoir qu'il a déjà été importé.

ÉLISE: Petite question technique : l'application n'a pas d'accès réseau, d'accord. Mais elle a accès à tout mon disque ?

THOMAS: Non, et c'est important. Dans le bac à sable de macOS, l'application ne peut lire que les fichiers que tu lui donnes explicitement, en les glissant ou en les choisissant dans une fenêtre d'ouverture.

ÉLISE: Et si je veux qu'elle surveille mon dossier de téléchargements, pour aller plus vite ?

THOMAS: C'est possible, mais seulement si tu lui accordes ce dossier une fois, explicitement. Et elle ne verra que ce dossier-là.

ÉLISE: Une dernière question avant l'exemple. Quelqu'un qui arrive avec dix ans d'historique dans une autre application, il recommence à zéro ?

THOMAS: Surtout pas. C'est même le moment où beaucoup de gens abandonnent une nouvelle application. Alors on prévoit des imports de migration : les exports de Portfolio Performance, de Banktivity, de Wealthfolio, ou le bon vieux Q I F de Quicken.

ÉLISE: Ah, c'est là que le Q I F reprend du service.

THOMAS: Exactement ! Et pour ce premier import massif, l'application est plus bavarde : elle montre un rapport complet, compte par compte, avec les soldes reconstitués à comparer avec ceux de l'ancienne application.

ÉLISE: Comme ça, on part sur des bases saines, et on sait tout de suite si quelque chose cloche.

THOMAS: Voilà. Mieux vaut passer une heure à vérifier le premier jour que douter de ses chiffres pendant des années.

## Un exemple concret

ÉLISE: Faisons un exemple, comme hier. Un début de mois typique pour Marie, notre utilisatrice de Montréal.

THOMAS: Le premier du mois, elle se connecte sur le site de sa banque, dans son navigateur, comme d'habitude. Elle télécharge le O F X de son compte chèques et le C S V de son compte de courtage.

ÉLISE: Et pour son régime de retraite ?

THOMAS: Le relevé P D F trimestriel, qu'elle reçoit par courriel. Elle glisse les trois fichiers d'un coup dans l'application.

ÉLISE: Et ensuite ?

THOMAS: Le O F X passe tout seul : quarante-deux transactions, dont six déjà connues. Le C S V est reconnu grâce au modèle du mois dernier. Et le P D F est lu, réconcilié au cent près, avec un seul doute sur une ligne de frais.

ÉLISE: Qu'elle vérifie en dix secondes.

THOMAS: Voilà. En tout, deux minutes par mois. Et aucun mot de passe bancaire n'a été confié à personne.

ÉLISE: Honnêtement, deux minutes par mois, c'est un prix que je suis prête à payer.

## Conclusion

THOMAS: On résume ?

ÉLISE: Allez. On ne se connecte jamais à la banque : l'utilisateur télécharge ses relevés lui-même, et l'application rend l'import presque instantané.

THOMAS: Le O F X est le meilleur format, grâce à ses identifiants uniques. Le C S V devient supportable grâce à la détection automatique, à l'aperçu et aux modèles mémorisés.

ÉLISE: Les relevés P D F sont lus sur le Mac, avec la reconnaissance de texte d'Apple quand il le faut, et validés par la réconciliation des soldes.

THOMAS: Les doublons sont détectés prudemment, et chaque import peut être annulé d'un bloc.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode cinq, on donne du sens à toutes ces transactions : la catégorisation et le dédoublonnage, avec des règles, et un apprentissage qui se fait uniquement sur l'appareil.

ÉLISE: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
