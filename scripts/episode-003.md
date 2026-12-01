# Coffre-Fort — Épisode 3 : Le modèle de données

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Et aujourd'hui, Élise, on s'attaque au modèle de données.

ÉLISE: Oui. Et je vais être honnête, quand j'ai vu le sujet, je me suis dit… euh, ça va être aride.

THOMAS: Ah, je savais que tu allais dire ça !

ÉLISE: Mais attends, laisse-moi finir. J'ai réalisé ensuite que c'est sûrement l'épisode le plus important de toute la série.

THOMAS: Exactement. Hier, avec le modèle de menace, on a décidé contre quoi on protège les données. Aujourd'hui, on décide de leur forme. Et si on se trompe ici, on le paie pendant des années.

ÉLISE: Pourquoi des années ?

THOMAS: Parce que les données, elles, restent. Le code, on peut le réécrire. Mais une base remplie depuis dix ans avec une mauvaise structure, c'est… disons que c'est un déménagement très pénible.

ÉLISE: D'accord. Alors on commence par où ?

## Une seule source de vérité : les transactions

THOMAS: On commence par une idée simple, mais qui change tout. Dans notre application, ce qu'on enregistre, ce sont les événements. Pas les soldes.

ÉLISE: Explique-moi la différence.

THOMAS: Beaucoup d'applications stockent un état : tu as tant sur ton compte, tant d'actions de telle société. Nous, on stocke l'historique : tel jour, j'ai déposé mille dollars. Tel jour, j'ai acheté dix actions. Tel jour, j'ai reçu un dividende.

ÉLISE: Et les soldes, alors ?

THOMAS: Ils sont recalculés à partir de l'historique. Toujours.

ÉLISE: Hmm. Ça ne fait pas beaucoup de calculs, ça ?

THOMAS: Moins que tu crois. Même avec vingt ans de transactions, on parle de quelques dizaines de milliers de lignes. Un Mac récent recalcule tout ça en une fraction de seconde. Et on peut garder un cache, tant qu'on peut le jeter et le reconstruire à tout moment.

ÉLISE: Et l'avantage, c'est quoi, concrètement ?

THOMAS: Le premier, c'est qu'on peut répondre à n'importe quelle question sur le passé. Quelle était ma valeur nette le premier janvier deux mille vingt ? Il suffit de rejouer les événements jusqu'à cette date.

ÉLISE: Ah, c'est malin. Et le deuxième ?

THOMAS: Le deuxième, c'est qu'une erreur ne se propage pas en silence. Si tu corriges une transaction de deux mille dix-neuf, tous les chiffres qui en dépendent se recalculent automatiquement.

ÉLISE: Ça me fait penser à la comptabilité, en fait.

THOMAS: C'est exactement ça. Les comptables travaillent comme ça depuis des siècles. Un grand livre, des écritures datées, et on ne gomme jamais : on corrige par une nouvelle écriture.

## Les comptes et les actifs

ÉLISE: Bon. Alors, ces transactions, elles s'appliquent à quoi ? Il nous faut bien des comptes, non ?

THOMAS: Oui. Premier élément du modèle : le compte. Un compte, c'est un contenant. Un compte chèques, un compte de courtage, un C E L I, un R E E R, mais aussi une hypothèque, une carte de crédit, ou même une maison.

ÉLISE: Attends, une maison, c'est un compte ?

THOMAS: Dans notre modèle, oui. C'est un contenant qui a une valeur dans le temps. Une maison, un véhicule, une collection de montres. On en reparlera dans l'épisode sur les actifs hors bourse.

ÉLISE: D'accord. Et les dettes ?

THOMAS: Des comptes aussi, avec un solde négatif. Comme ça, la valeur nette, c'est simplement la somme de tous les comptes. Pas de cas particulier.

ÉLISE: J'aime bien quand il n'y a pas de cas particulier. Et à l'intérieur d'un compte de courtage, il y a des titres.

THOMAS: Oui, et c'est le deuxième élément : l'actif. Une action, un fonds négocié en bourse, une obligation, une cryptomonnaie. L'actif, c'est la fiche descriptive : son nom, son code I S I N quand il existe, son symbole boursier, sa devise de cotation, sa classe d'actif.

ÉLISE: Et pourquoi séparer le compte et l'actif ?

THOMAS: Parce que tu peux détenir le même fonds dans trois comptes différents. Ton C E L I, ton R E E R et ton compte non enregistré. C'est le même actif, mais trois positions distinctes, avec trois traitements fiscaux distincts.

ÉLISE: Ah oui, c'est vrai. Et pour la répartition de ton portefeuille, tu veux quand même le voir une seule fois.

THOMAS: Voilà. D'ailleurs, Portfolio Performance fait une distinction que j'aime beaucoup : d'un côté les comptes de dépôt, où vit l'argent liquide, et de l'autre les comptes-titres, où vivent les actions. Un achat, c'est de l'argent qui sort de l'un et des titres qui entrent dans l'autre.

ÉLISE: Et on reprend cette idée ?

THOMAS: On la reprend, oui. Chaque compte de courtage aura sa partie liquide et sa partie titres.

## Des transactions en partie double

ÉLISE: Revenons aux transactions. Tu as dit « de l'argent qui sort, des titres qui entrent ». Ça veut dire qu'une transaction touche plusieurs choses à la fois ?

THOMAS: Exactement. C'est le principe de la partie double. Une transaction, c'est un en-tête, avec une date et une description, et plusieurs lignes. Et la somme des lignes doit s'équilibrer.

ÉLISE: Donne-moi un exemple.

THOMAS: Tu achètes dix actions à cent dollars, avec dix dollars de frais. Ligne un : plus dix actions dans la partie titres. Ligne deux : moins mille dix dollars dans la partie liquide. Ligne trois : dix dollars dans la catégorie frais.

ÉLISE: Et si les lignes ne s'équilibrent pas ?

THOMAS: L'application refuse d'enregistrer. C'est un garde-fou formidable. La moitié des erreurs de saisie, ou d'import, sont attrapées comme ça.

ÉLISE: Sérieusement ? La moitié ?

THOMAS: Bon, je n'ai pas de statistique officielle… mais en pratique, une colonne mal lue dans un fichier, un signe inversé, des frais oubliés, ça déséquilibre presque toujours la transaction.

ÉLISE: D'accord, je te l'accorde. Et quels types de transactions on prévoit ?

THOMAS: Les classiques : dépôt, retrait, achat, vente, dividende, intérêts, frais, impôt retenu à la source. Puis les transferts entre comptes. Et enfin les opérations sur titres.

ÉLISE: Les opérations sur titres, c'est quoi ?

THOMAS: Ce que la société décide sans te demander ton avis. Un fractionnement, une fusion, un changement de nom, un retour de capital. Si une action est fractionnée en quatre, tes dix actions deviennent quarante, et ton coût par action est divisé par quatre.

ÉLISE: Et ça, beaucoup d'applications le gèrent mal, non ?

THOMAS: C'est une source classique de graphiques aberrants, oui. Une chute de soixante-quinze pour cent du jour au lendemain, alors que rien ne s'est passé. Nous, on en fait un type d'événement à part entière.

## L'argent ne se compte pas en virgule flottante

ÉLISE: Bon, petite parenthèse technique, mais je crois qu'elle est importante. Comment on stocke les montants ?

THOMAS: Ah, merci de poser la question ! Règle absolue : jamais de nombres à virgule flottante pour l'argent.

ÉLISE: Pourquoi ? Pour l'auditeur qui ne code pas.

THOMAS: Parce que les ordinateurs représentent mal certains nombres décimaux. Dix cents plus vingt cents, en virgule flottante, ça ne donne pas exactement trente cents. Ça donne trente cents et une poussière.

ÉLISE: Une poussière, ce n'est pas grave, si ?

THOMAS: Sur une opération, non. Sur cent mille opérations, avec des arrondis qui s'accumulent, tu finis par avoir un solde qui ne correspond plus à ton relevé. Et ça, c'est la confiance qui s'effondre.

ÉLISE: Alors on fait comment ?

THOMAS: On utilise un type décimal exact. Swift en fournit un. Et surtout, un montant n'est jamais un simple nombre : c'est toujours un nombre et une devise, ensemble.

ÉLISE: Comme ça, on ne peut pas additionner des dollars américains et des euros par accident.

THOMAS: Voilà. Le compilateur lui-même nous en empêche.

## Plusieurs devises

ÉLISE: Justement, parlons des devises. Parce que notre auditeur type, il a sûrement un compte en dollars canadiens, quelques actions américaines, peut-être un vieux compte en euros.

THOMAS: Et c'est là que ça devient intéressant. Chaque compte a une devise. Chaque actif a une devise de cotation. Et l'utilisateur choisit une devise de référence pour l'affichage.

ÉLISE: Et les taux de change, on les prend où ? On ne se connecte à rien, je te rappelle.

THOMAS: Je n'ai pas oublié ! Les taux sont stockés localement, dans une table. Date, devise de départ, devise d'arrivée, taux. On peut les saisir à la main, ou les importer d'un fichier publié par une banque centrale, téléchargé par l'utilisateur lui-même.

ÉLISE: D'accord. Mais il y a une subtilité, non ? Le taux du jour de l'achat, et le taux d'aujourd'hui, ce n'est pas la même chose.

THOMAS: C'est même la subtilité principale. Pour afficher la valeur actuelle, on utilise le taux d'aujourd'hui. Mais pour la fiscalité canadienne, le coût d'achat se calcule en dollars canadiens, au taux du jour de chaque transaction.

ÉLISE: Donc on garde le taux dans la transaction elle-même ?

THOMAS: Exactement. On ne le recalcule jamais après coup. Comme ça, si tu modifies ta table de taux, tes transactions passées ne bougent pas.

## Les lots fiscaux

ÉLISE: Bon, on arrive au morceau que j'attendais. Les lots fiscaux. Moi, je l'avoue, ça m'a toujours un peu intimidée.

THOMAS: C'est pourtant assez intuitif. Un lot, c'est un achat. Si tu achètes des actions de la même société en mars, puis en juin, tu as deux lots, avec deux prix différents.

ÉLISE: Et le jour où je vends la moitié ?

THOMAS: Là, il faut une règle pour décider quel coût tu sors. Et cette règle dépend du pays.

ÉLISE: Ah. Ce n'est pas universel ?

THOMAS: Pas du tout. Au Canada, on utilise le prix de base rajusté : une moyenne pondérée de tous tes achats du même titre, tous comptes non enregistrés confondus. En France, pour les actions, c'est aussi un prix moyen pondéré. Aux États-Unis, par défaut, c'est le premier entré, premier sorti, mais on peut aussi choisir précisément quels lots on vend.

ÉLISE: Donc on garde quoi, dans notre modèle ? La moyenne ou les lots ?

THOMAS: Les lots. Toujours. Parce qu'à partir des lots, on peut calculer la moyenne. Mais à partir de la moyenne, on ne peut pas retrouver les lots.

ÉLISE: C'est le même principe que pour les soldes, en fait. On garde l'information la plus fine, et on calcule le reste.

THOMAS: Exactement. Tu as tout compris.

## Un exemple complet

ÉLISE: Alors, faisons un exemple, pour que ce soit concret. Je te laisse les chiffres.

THOMAS: D'accord. Imaginons Marie, qui vit à Montréal. En mars, elle achète dix actions d'une société américaine à cent cinquante dollars américains. Le dollar américain vaut ce jour-là un dollar trente-cinq canadien.

ÉLISE: Donc mille cinq cents dollars américains, soit…

THOMAS: Deux mille vingt-cinq dollars canadiens. En septembre, elle en rachète dix, à cent soixante-dix dollars américains, avec un taux de un trente-huit. Ça fait deux mille trois cent quarante-six dollars canadiens.

ÉLISE: Elle a donc vingt actions, pour un coût total de quatre mille trois cent soixante et onze dollars canadiens.

THOMAS: Ce qui donne un prix de base rajusté de deux cent dix-huit dollars et cinquante-cinq cents par action.

ÉLISE: Et ensuite, elle vend ?

THOMAS: En décembre, elle vend cinq actions à deux cents dollars américains, avec un taux de un quarante. Elle reçoit mille quatre cents dollars canadiens.

ÉLISE: Et son coût, c'est cinq fois deux cent dix-huit cinquante-cinq…

THOMAS: Mille quatre-vingt-douze dollars et soixante-quinze cents. Donc un gain en capital de trois cent sept dollars et vingt-cinq cents.

ÉLISE: Et tout ça, l'application le calcule seule, à partir des trois transactions.

THOMAS: Oui. Et si Marie était soumise à une autre règle fiscale, les mêmes trois transactions donneraient un autre résultat, sans rien ressaisir. C'est toute la force de garder les lots et les taux d'origine.

## Le schéma, en pratique

ÉLISE: Bon, et techniquement, ça ressemble à quoi, sur le disque ?

THOMAS: Une base SQLite chiffrée, comme on l'a dit dans l'épisode précédent. Avec une poignée de tables : les comptes, les actifs, les transactions, leurs lignes, les taux de change et les cours.

ÉLISE: C'est tout ?

THOMAS: Pour le cœur, oui. Les lots, les positions, la valeur nette, tout ça est calculé, et éventuellement mis en cache dans des tables qu'on peut effacer sans rien perdre.

ÉLISE: Et quand on modifie une transaction, on garde une trace ?

THOMAS: Oui, un journal des modifications. Qui a changé quoi, quand, et la valeur d'avant. Et on ne supprime jamais vraiment : une transaction supprimée est marquée comme telle, ce qui permet d'annuler.

ÉLISE: Un petit détail qui compte : les identifiants.

THOMAS: Ah oui. Chaque objet reçoit un identifiant unique, généré sur l'appareil. Ça paraît anodin, mais c'est ce qui permettra plus tard de synchroniser le Mac et l'iPhone sans serveur, sans conflit de numérotation.

ÉLISE: Et le format de la base, il pourra évoluer ?

THOMAS: Il le faudra. Chaque version du schéma porte un numéro, et l'application applique des migrations, dans l'ordre, après une sauvegarde automatique. Et l'utilisateur peut toujours tout exporter dans un format ouvert, lisible encore dans vingt ans.

## Conclusion

ÉLISE: Bon, pour un épisode que je croyais aride, je trouve qu'on a couvert pas mal de terrain. On résume ?

THOMAS: Allez. Un : on enregistre des événements, pas des soldes, et tout le reste se recalcule.

ÉLISE: Deux : des comptes comme contenants, maisons et dettes comprises, et des actifs comme fiches descriptives, séparés des comptes.

THOMAS: Trois : des transactions en partie double, qui doivent s'équilibrer, avec les opérations sur titres comme événements à part entière.

ÉLISE: Quatre : jamais de virgule flottante, et toujours un montant avec sa devise, avec le taux de change d'origine gardé dans la transaction.

THOMAS: Et cinq : on garde les lots fiscaux, pour pouvoir appliquer la règle de n'importe quel pays.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode quatre, on remplit enfin cette base. Comment importer ses données sans jamais se connecter à sa banque : les fichiers C S V, O F X et Q I F, et même les relevés P D F, lus par reconnaissance de texte directement sur le Mac.

ÉLISE: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
