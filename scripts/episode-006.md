# Coffre-Fort — Épisode 6 : Le tableau de bord de valeur nette

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

THOMAS: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Thomas.

ÉLISE: Et moi, Élise. Ça fait cinq épisodes qu'on prépare le terrain. Le modèle de menace, le modèle de données, l'import, la catégorisation…

THOMAS: Que des fondations, oui.

ÉLISE: Et aujourd'hui, enfin, on construit quelque chose qu'on voit ! Le tableau de bord de valeur nette. L'écran que l'utilisateur ouvre tous les matins.

THOMAS: Ou tous les mois, idéalement. On en reparlera.

ÉLISE: Ah, déjà une opinion. Bon, d'abord, pour ceux qui débarquent : la valeur nette, c'est quoi exactement ?

THOMAS: C'est simple : tout ce que tu possèdes, moins tout ce que tu dois. Tes comptes, tes placements, ta maison, ta voiture, d'un côté. Ton hypothèque, ta carte de crédit, ton prêt étudiant, de l'autre. La différence, c'est ta valeur nette.

ÉLISE: Et pourquoi c'est ce chiffre-là qu'on met en avant, plutôt que le solde du compte chèques, par exemple ?

THOMAS: Parce que c'est le seul qui dit vraiment où tu en es. Tu peux avoir un compte chèques bien rempli et une dette de carte qui grossit. Ou un compte presque vide le jour où tu viens de rembourser une grosse partie de ton hypothèque. La valeur nette, elle, voit tout.

ÉLISE: D'accord. Et on s'inspire de qui ?

THOMAS: De deux applications qui font ça très bien, chacune à sa façon. Kubera et Finary.

## Ce qu'on retient de Kubera et Finary

ÉLISE: Commence par Kubera.

THOMAS: Kubera a une approche presque comptable. Son écran principal ressemble à un bilan : une liste claire d'actifs, une liste claire de dettes, et la valeur nette au bout. C'est sobre, très lisible, un peu comme un tableur élégant.

ÉLISE: Et ce qui plaît, c'est quoi ?

THOMAS: La clarté, et le fait qu'on puisse y mettre à peu près n'importe quoi. Des comptes bancaires, mais aussi une maison, une voiture, des objets de collection, des cryptomonnaies. C'est pensé pour avoir tout son patrimoine au même endroit.

ÉLISE: Et Finary ?

THOMAS: Finary est plus visuel. On y voit tout de suite la courbe d'évolution du patrimoine, et sa répartition : immobilier, actions, liquidités, et ainsi de suite. Et ils distinguent plusieurs notions de patrimoine, brut, net, financier, ce qui est très utile.

ÉLISE: Donc d'un côté le bilan clair, de l'autre la vision graphique.

THOMAS: Voilà. Et nous, on veut les deux, mais sans ce qu'ils ont en commun et qu'on refuse.

ÉLISE: La connexion aux banques.

THOMAS: Exactement. Ces deux applications se mettent à jour en se connectant à tes comptes. Nous, nos chiffres viennent des imports qu'on a vus dans l'épisode quatre. Et ça a une conséquence très concrète sur le design, qu'on verra tout à l'heure : la fraîcheur des données.

## Un seul chiffre en haut

ÉLISE: Bon, on dessine l'écran. Qu'est-ce qu'on voit en premier ?

THOMAS: Un seul chiffre, en grand : ta valeur nette, dans ta devise de référence. Et juste en dessous, sa variation sur la période choisie : ce mois-ci, depuis le début de l'année, sur douze mois.

ÉLISE: En dollars ou en pourcentage ?

THOMAS: Les deux. Le montant parle plus au quotidien. Le pourcentage permet de comparer d'une année à l'autre.

ÉLISE: Et là, je sens que tu vas me dire qu'il y a un piège.

THOMAS: Il y a un piège, oui ! Le plus gros piège des tableaux de bord de patrimoine. Imagine que ta valeur nette ait augmenté de cinq mille dollars ce mois-ci. C'est bien ou pas ?

ÉLISE: Ben… c'est bien, non ?

THOMAS: Ça dépend d'où ça vient. Si tu as épargné cinq mille dollars sur ton salaire et que tes placements n'ont pas bougé, c'est une chose. Si tu n'as rien épargné et que la bourse a monté, c'en est une autre.

ÉLISE: Ah oui. Dans un cas, c'est moi qui ai fait le travail. Dans l'autre, c'est le marché.

THOMAS: Exactement. Et le mois suivant, le marché peut tout reprendre. Donc sous la variation, on affiche sa décomposition. Une partie « épargne nette », ce que tu as ajouté, et une partie « marchés », ce que la valeur de tes actifs a fait toute seule.

ÉLISE: Et on peut calculer ça facilement ?

THOMAS: Grâce au modèle de données, oui. Puisqu'on enregistre chaque événement, on sait ce qui est un dépôt et ce qui est une variation de prix. On peut même isoler l'effet de change, pour ceux qui ont des placements en devises étrangères.

ÉLISE: Ça, je ne l'ai jamais vu aussi clairement dans une application.

THOMAS: C'est pourtant ce qui aide le plus à garder la tête froide. Une mauvaise année de bourse fait peur, mais si tu vois que ton épargne, elle, continue de rentrer chaque mois, tu relativises.

## La courbe et la répartition

ÉLISE: D'accord. Sous ce grand chiffre, il y a la fameuse courbe, j'imagine ?

THOMAS: Oui, la courbe de valeur nette dans le temps. Et grâce à notre modèle d'événements, on peut la reconstituer jusqu'à la première transaction importée, même si tu viens d'installer l'application.

ÉLISE: Mais attends. Pour reconstituer la valeur de mes actions il y a trois ans, il faut les cours d'il y a trois ans. Et on ne se connecte à rien.

THOMAS: Bien vu ! On aura un épisode entier sur les cours de marché sans fuite de données. Pour l'instant, disons que la courbe utilise les cours que l'application connaît. Et quand elle n'en a pas pour une période, elle l'indique, avec une portion en pointillés, plutôt que d'inventer.

ÉLISE: J'aime bien ce principe : ne jamais inventer.

THOMAS: C'est le fil rouge de toute l'application. Ensuite, sous la courbe, la répartition. Par grande classe d'actifs : immobilier, actions, obligations, liquidités, autres. Mais aussi par devise, et par liquidité.

ÉLISE: Par liquidité ? C'est-à-dire ?

THOMAS: La question : combien je pourrais mobiliser rapidement, si j'en avais besoin ? Ton compte épargne, c'est immédiat. Tes actions, quelques jours. Ta maison, des mois, et avec des frais. Beaucoup de gens ont une valeur nette confortable, mais presque entièrement bloquée dans leur maison.

ÉLISE: Ça, c'est un vrai sujet. On peut être riche sur papier et à court d'argent en pratique.

THOMAS: Exactement. Et c'est pour ça qu'on affiche aussi deux variantes de la valeur nette, comme Finary : la valeur nette totale, et la valeur nette financière, sans la résidence principale.

ÉLISE: Hmm, attends. Et pour les graphiques en camembert ? Je trouve que c'est souvent illisible.

THOMAS: Je suis d'accord avec toi. Au-delà de cinq ou six parts, un camembert ne se lit plus. On préfère une simple barre horizontale découpée, avec les pourcentages écrits en clair, et la liste détaillée juste en dessous.

## La fraîcheur des données

ÉLISE: Tu as parlé de fraîcheur des données tout à l'heure. Explique-moi.

THOMAS: C'est la conséquence directe de notre choix de ne jamais se connecter. Dans Kubera ou Finary, quand ça marche, le solde de ton compte est celui de ce matin. Chez nous, il date de ton dernier import.

ÉLISE: Donc il peut dater de trois semaines.

THOMAS: Voilà. Et le pire serait de l'afficher comme s'il était d'aujourd'hui. Alors chaque compte indique la date de sa dernière mise à jour. Et le tableau de bord résume : « valeur nette au quinze novembre, deux comptes non mis à jour depuis plus d'un mois ».

ÉLISE: Avec un rappel pour les importer ?

THOMAS: Avec un petit rappel, discret, oui. Et la même logique s'applique à tout ce qui est estimé. La valeur de ta maison, par exemple, c'est une estimation, pas un prix de marché du jour. On l'affiche avec une marque « estimée » et la date de l'estimation.

ÉLISE: C'est honnête. Un peu moins spectaculaire, mais honnête.

THOMAS: Je préfère un chiffre honnête à un chiffre spectaculaire. Surtout quand il s'agit de décider si on peut prendre sa retraite.

## Le mode discret et le respect de l'attention

ÉLISE: Il y a un autre aspect auquel je tiens beaucoup : la vie privée à l'écran. Je n'ai pas forcément envie que mon voisin de train voie ma valeur nette.

THOMAS: Ah, le mode discret. C'est un incontournable. Un raccourci clavier, et tous les montants sont remplacés par des points. Les pourcentages et les graphiques restent visibles, mais sans échelle.

ÉLISE: Et quand je partage mon écran en visioconférence ?

THOMAS: Idéalement, l'application pourrait le détecter et basculer automatiquement en mode discret. C'est une option qu'on aimerait vraiment proposer, si macOS le permet de façon fiable, dans l'esprit du modèle de menace de l'épisode deux.

ÉLISE: Et tu disais au début : « tous les mois, idéalement ». Pourquoi pas tous les jours ?

THOMAS: Parce qu'un patrimoine ne se pilote pas au jour le jour. Regarder sa valeur nette tous les matins, c'est se faire balloter par les humeurs de la bourse. Les études sur le comportement des investisseurs montrent assez bien que regarder trop souvent pousse à prendre de mauvaises décisions.

ÉLISE: Donc pas de notification « vous avez perdu deux mille dollars aujourd'hui » ?

THOMAS: Surtout pas ! Pas de notifications anxiogènes, pas de jeux, pas de badges. La période par défaut du tableau de bord est le mois, et l'application te propose un petit bilan mensuel. C'est tout.

ÉLISE: Je trouve ça reposant, en fait. Une application de finances qui ne cherche pas à capter mon attention.

THOMAS: C'est l'avantage de ne rien avoir à te vendre.

## Plusieurs devises, une seule vue

ÉLISE: Petite question pratique. Moi, j'ai une partie de mes placements en dollars américains, et un vieux compte en euros d'un séjour en France. Comment tout ça apparaît sur le tableau de bord ?

THOMAS: Tout est converti dans ta devise de référence, au taux le plus récent que l'application connaît. Et ce taux est affiché, avec sa date, quand tu survoles le montant.

ÉLISE: Et si je veux voir mes dollars américains en dollars américains ?

THOMAS: Tu peux. Chaque compte peut s'afficher dans sa devise d'origine, avec la conversion à côté. Et tu peux même changer ta devise de référence d'un clic, pour voir ton patrimoine en euros, par exemple.

ÉLISE: Ça peut servir, pour quelqu'un qui pense s'installer en Europe à la retraite.

THOMAS: Exactement. Et il y a un indicateur que j'aime beaucoup : l'exposition aux devises. Quelle part de ton patrimoine dépend du dollar canadien, du dollar américain, de l'euro.

ÉLISE: Mais attends. Un fonds d'actions mondiales acheté en dollars canadiens, il est exposé à quoi, au juste ?

THOMAS: Excellente question, et la réponse honnête, c'est : à beaucoup de devises, même s'il est coté en dollars canadiens. Pour l'instant, on affiche la devise de cotation, en le disant clairement. Le vrai calcul, en regardant à l'intérieur des fonds, viendra dans l'épisode sur l'analyse du portefeuille.

ÉLISE: Encore un « on y reviendra ».

THOMAS: Que veux-tu, on construit une vraie application ! Chaque épisode pose une brique.

## Les dettes, sans les cacher

ÉLISE: On a beaucoup parlé des actifs. Mais les dettes, sur le tableau de bord, on les met où ? J'ai l'impression que beaucoup d'applications les relèguent tout en bas.

THOMAS: Tu as raison, et c'est un choix qui n'est pas neutre. Une application qui cache les dettes donne une image flatteuse. Nous, on les affiche au même niveau que les actifs, dans le bilan : une colonne actifs, une colonne dettes.

ÉLISE: Et avec des informations utiles ? Pas juste le solde ?

THOMAS: Avec le taux d'intérêt, la mensualité, et la date de fin prévue. Et un chiffre très parlant : le coût des intérêts sur les douze derniers mois.

ÉLISE: Ah, ça fait mal, ce chiffre-là.

THOMAS: Ça fait mal, mais c'est utile. Voir qu'une marge de crédit à neuf pour cent t'a coûté mille deux cents dollars cette année, ça aide à décider de la rembourser en priorité.

ÉLISE: Et l'hypothèque ? Elle se rembourse un peu chaque mois.

THOMAS: Oui, et c'est une forme d'épargne forcée. Chaque mensualité contient une part de capital, qui fait monter ta valeur nette, et une part d'intérêts, qui est une dépense. Le tableau de bord sépare les deux, ce qui explique souvent pourquoi la valeur nette monte alors qu'on a l'impression de ne rien épargner.

ÉLISE: On en reparle demain, j'imagine, avec l'immobilier.

THOMAS: On en reparle demain, avec le calcul de l'amortissement.

## Les observations du moteur de règles

ÉLISE: Et l'intelligence artificielle dans tout ça ? C'est le sujet de la série, quand même.

THOMAS: Elle commence à pointer le bout de son nez, oui. Sous les chiffres, on prévoit un petit encadré d'observations. Mais attention : ces observations viennent d'abord du moteur de règles, pas d'un modèle de langage.

ÉLISE: Des exemples ?

THOMAS: « Ton épargne de précaution couvre quatre mois et demi de dépenses. » Ça, c'est un calcul : tes liquidités divisées par tes dépenses mensuelles moyennes, qu'on connaît grâce à la catégorisation de l'épisode cinq.

ÉLISE: Ah, c'est là que tout se rejoint.

THOMAS: Exactement. Autre exemple : « Soixante-cinq pour cent de ton patrimoine est dans ta résidence principale. » Ou encore : « Ton taux d'épargne sur douze mois est de dix-huit pour cent. »

ÉLISE: Et ça ne juge pas ? Ça ne me dit pas « c'est mal » ?

THOMAS: Non, ce sont des constats, avec à chaque fois le calcul détaillé derrière, quand tu cliques dessus. Le modèle de langage local, lui, servira plus tard à formuler ces constats en phrases naturelles, et à répondre à tes questions. Mais les chiffres viennent toujours des règles. On le détaillera dans les épisodes sur le moteur de recommandation.

## Le bilan du mois

ÉLISE: Tu as parlé d'un bilan mensuel. Ça ressemble à quoi ?

THOMAS: À une page, pas plus. Le premier de chaque mois, l'application prépare un résumé du mois écoulé : la variation de valeur nette et sa décomposition, les trois catégories de dépenses qui ont le plus bougé, les dividendes reçus, et les comptes à mettre à jour.

ÉLISE: Et je peux le garder ? Pour comparer d'une année à l'autre ?

THOMAS: Oui, chaque bilan est archivé dans la base chiffrée. Et tu peux l'exporter en P D F, par exemple pour le montrer à ton conjoint ou à ton planificateur financier. L'export, c'est toi qui le déclenches : rien ne part tout seul.

ÉLISE: Ça me plaît, ce rituel mensuel. Un café, cinq minutes, et on sait où on en est.

THOMAS: C'est exactement l'idée. Et c'est aussi le bon moment pour importer ses relevés du mois, comme on l'a vu dans l'épisode quatre. Les deux gestes vont ensemble : on importe, on catégorise en deux minutes, et on lit son bilan.

ÉLISE: Et si je saute un mois ?

THOMAS: Rien de grave. Le bilan suivant couvre simplement deux mois, et signale que des données manquent peut-être. Aucune culpabilisation, promis.

## Le tableau de bord de Marie

ÉLISE: On fait l'exercice avec Marie, comme d'habitude ?

THOMAS: Allez. Marie ouvre son tableau de bord le premier décembre. En haut, en grand : valeur nette, quatre cent douze mille trois cents dollars.

ÉLISE: Pas mal, Marie !

THOMAS: Juste en dessous : plus six mille huit cents dollars en novembre. Décomposition : deux mille quatre cents dollars d'épargne nette, et quatre mille quatre cents dollars de variation des marchés, dont sept cents dollars dus au change.

ÉLISE: Donc un bon mois de bourse, et une épargne régulière.

THOMAS: Voilà. La répartition, maintenant. Son condo, estimé à quatre cent quatre-vingt mille dollars, moins une hypothèque de trois cent dix mille. Deux cent dix mille dollars de placements. Dix-huit mille dollars en comptes bancaires. Et sa voiture, quatorze mille trois cents dollars.

ÉLISE: Et sa valeur nette financière, sans le condo ?

THOMAS: Deux cent quarante-deux mille trois cents dollars. C'est ce qui travaille vraiment pour sa retraite.

ÉLISE: Et la fraîcheur ?

THOMAS: Une petite mention : « Estimation du condo datée de juin. Compte de courtage mis à jour il y a deux jours. » Et une observation : « Ton épargne de précaution couvre quatre mois et demi de dépenses. »

ÉLISE: Tout ça sur un seul écran.

THOMAS: Tout ça sur un seul écran, calculé sur son Mac, à partir de ses propres fichiers. Et si elle est dans le train, un raccourci, et tout disparaît.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : la valeur nette en grand, avec sa variation, décomposée entre ton épargne et l'effet des marchés.

ÉLISE: Deux : une courbe reconstituée à partir des événements, qui ne comble jamais les trous en inventant, et une répartition lisible, par classe d'actifs, par devise et par liquidité.

THOMAS: Trois : la fraîcheur des données affichée partout, et les estimations clairement signalées comme telles.

ÉLISE: Quatre : un mode discret, et une application qui respecte ton attention. Pas de notifications anxiogènes, un bilan par mois.

THOMAS: Et cinq : des observations issues du moteur de règles, toujours avec leur calcul détaillé.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode sept, on s'attaque à tout ce qui n'a pas de cours de bourse : l'immobilier, les véhicules, les objets de collection, et les dettes. Comment estimer leur valeur honnêtement, sans connexion, et sans se raconter d'histoires.

ÉLISE: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
