# Coffre-Fort — Épisode 7 : Les actifs hors bourse

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Hier, on a dessiné le tableau de bord de valeur nette. Un grand chiffre, sa décomposition, la répartition, la fraîcheur des données.

ÉLISE: Et en l'écoutant, je me suis fait une réflexion. Pour mes actions, il y a un cours de bourse. Pour mon compte en banque, il y a un solde. Mais pour ma maison ? Ma voiture ? La montre de mon grand-père ?

THOMAS: Il n'y a rien. Aucun chiffre officiel, mis à jour chaque jour. Et pourtant, pour beaucoup de gens, c'est la plus grosse partie de leur patrimoine.

ÉLISE: Surtout la maison.

THOMAS: Surtout la maison. Au Canada comme en France, la résidence principale est souvent le premier actif des ménages. Donc si on l'estime mal, toute la valeur nette est fausse.

ÉLISE: Et les applications connectées, elles font comment ?

THOMAS: Certaines, surtout aux États-Unis, se branchent sur des services d'estimation immobilière en ligne. Mais ça veut dire envoyer ton adresse à un service tiers. Et chez nous…

ÉLISE: On n'envoie rien. Je commence à connaître la chanson.

THOMAS: Exactement. Donc aujourd'hui, on parle de tout ce qui n'a pas de cours de bourse : immobilier, véhicules, objets de collection, et quelques cas plus exotiques. Et des dettes qui vont avec. Avec un principe central : estimer honnêtement, sans se raconter d'histoires.

## L'honnêteté des estimations

ÉLISE: Qu'est-ce que tu entends par « se raconter des histoires » ?

THOMAS: La tendance naturelle à surestimer ce qu'on possède. Ta maison, tu l'aimes, tu as refait la cuisine, tu es convaincu qu'elle vaut plus que celle du voisin.

ÉLISE: Coupable.

THOMAS: Tout le monde l'est ! Et ta voiture, tu te souviens de son prix d'achat, pas de ce qu'on t'en donnerait aujourd'hui. Alors l'application doit t'aider à rester réaliste, sans te faire la morale.

ÉLISE: Comment ?

THOMAS: Trois mécanismes. Le premier, c'est un niveau de confiance pour chaque valeur : précise, estimée ou approximative. Un solde bancaire est précis. Ta maison est estimée. La montre de ton grand-père est approximative.

ÉLISE: Et ça change quoi, concrètement ?

THOMAS: Sur le tableau de bord, on voit quelle part de ta valeur nette repose sur des estimations. Si soixante pour cent de ton patrimoine est « estimé », tu sais que le chiffre a une marge d'erreur.

ÉLISE: D'accord. Le deuxième ?

THOMAS: La date de l'estimation, toujours visible, comme on l'a dit hier. Une estimation de maison qui date de trois ans, ça mérite une mise à jour. Et l'application te le rappelle une fois par an, gentiment.

ÉLISE: Et le troisième ?

THOMAS: La méthode. Chaque estimation dit d'où elle vient. Prix d'achat, évaluation municipale, comparaison avec des ventes récentes, avis d'un professionnel, ou simple intuition. Ça aussi, c'est une forme d'honnêteté : tu sais sur quoi repose le chiffre.

## L'immobilier

ÉLISE: Bon, attaquons le gros morceau. L'immobilier. Quelles méthodes d'estimation l'application propose ?

THOMAS: Plusieurs, et on peut les comparer côte à côte. La plus simple : le prix d'achat. C'est un point de départ, mais il vieillit vite.

ÉLISE: Ensuite ?

THOMAS: L'évaluation municipale. Au Québec, chaque propriétaire reçoit une valeur au rôle d'évaluation foncière, mise à jour tous les trois ans. Elle est gratuite et officielle.

ÉLISE: Mais elle colle rarement au prix du marché, non ?

THOMAS: Rarement, oui. Elle est établie à une date de référence antérieure, et dans un marché qui monte, elle est souvent en dessous. C'est une donnée utile, mais pas un prix de vente.

ÉLISE: Et la comparaison avec les ventes récentes ?

THOMAS: C'est la méthode des courtiers, et souvent la meilleure pour un particulier. Tu notes trois ou quatre ventes récentes de biens comparables dans ton quartier, avec leur surface et leur prix. L'application calcule un prix moyen au mètre carré, ou au pied carré, et l'applique à ton bien.

ÉLISE: Et ces ventes, je les trouve où, sans connexion ?

THOMAS: Toi, tu les trouves, sur les sites immobiliers, dans ton navigateur, comme d'habitude. Et tu les saisis dans l'application. Elle ne va rien chercher elle-même. C'est un peu plus de travail, mais une fois par an, c'est raisonnable.

ÉLISE: Hmm. Et il y a une dernière option, je suppose : l'indexation ?

THOMAS: Oui. Tu pars de la dernière estimation solide, et tu appliques un indice de prix immobiliers, que tu importes toi-même depuis un fichier public. Ça permet d'avoir une valeur raisonnable entre deux vraies estimations.

ÉLISE: Et il y a un détail auquel on ne pense jamais : vendre une maison, ça coûte cher.

THOMAS: Ah, tu as raison, c'est important. Entre le courtier, les frais juridiques, parfois la pénalité de remboursement anticipé de l'hypothèque, on parle souvent de plusieurs pour cent du prix. Alors l'application affiche aussi une valeur « nette de frais de vente », avec un pourcentage que tu ajustes.

ÉLISE: Ça fait redescendre sur terre.

THOMAS: C'est le but. Et c'est la valeur la plus juste si on se demande, par exemple, combien on aurait vraiment en vendant pour déménager à la retraite.

## L'hypothèque et l'amortissement

ÉLISE: Hier, tu as promis de parler de l'hypothèque.

THOMAS: Promesse tenue. Une hypothèque, dans notre modèle, c'est un compte de dette. Et on peut calculer localement tout son tableau d'amortissement, à partir de quatre informations : le capital, le taux, la durée d'amortissement et la fréquence des paiements.

ÉLISE: Et il y a une particularité canadienne, non ?

THOMAS: Oui, et elle piège beaucoup de calculateurs étrangers. Au Canada, pour les prêts hypothécaires à taux fixe, la loi impose que l'intérêt soit calculé avec une capitalisation semestrielle, et non mensuelle. La différence est petite, mais sur vingt-cinq ans, elle se voit.

ÉLISE: Et l'application en tient compte ?

THOMAS: Évidemment. On choisit le pays et le type de prêt, et le calcul suit les bonnes règles. Ensuite, chaque paiement importé depuis le compte chèques est automatiquement découpé en capital et en intérêts.

ÉLISE: Comme on disait hier : le capital fait monter la valeur nette, les intérêts sont une dépense.

THOMAS: Exactement. Et on peut faire des simulations. Que se passe-t-il si je rembourse dix mille dollars de plus cette année ? Combien d'intérêts j'économise, et combien d'années je gagne ?

ÉLISE: Et le renouvellement ? Au Canada, on renouvelle souvent tous les cinq ans.

THOMAS: Oui, la date de fin de terme est enregistrée, et l'application te la rappelle quelques mois avant. C'est un moment où beaucoup de gens se contentent de signer l'offre de leur banque, alors qu'ils pourraient comparer.

## Véhicules et objets de valeur

ÉLISE: Passons à la voiture. Là, au moins, c'est simple : elle perd de la valeur.

THOMAS: C'est simple dans le principe, oui. Une voiture neuve perd souvent une part importante de sa valeur dans les premières années, puis la baisse ralentit. L'application propose un modèle de dépréciation par défaut, un pourcentage par année, que tu peux ajuster.

ÉLISE: Mais un modèle, ça reste un modèle.

THOMAS: Tout à fait. C'est pour ça que tu peux, une fois par an, le corriger avec la réalité : tu regardes quelques annonces de voitures comparables, et tu ajustes. Le modèle sert à ne pas laisser une valeur figée pendant cinq ans.

ÉLISE: Et les objets de collection ? Une montre, un tableau, une cave à vin ?

THOMAS: Là, aucune formule ne marche. C'est une valeur saisie à la main, avec sa date, sa méthode, et tout ce qui la justifie : photos, factures, certificats, rapport d'expertise. Tout ça stocké chiffré dans la base, comme les relevés.

ÉLISE: Ça peut servir pour l'assurance, d'ailleurs. En cas de vol ou d'incendie.

THOMAS: Très bonne remarque, c'est même l'un des meilleurs usages. Un inventaire de ses biens de valeur, avec photos et factures, prêt à montrer à l'assureur. Mais attention à une confusion fréquente.

ÉLISE: Laquelle ?

THOMAS: La valeur d'assurance n'est pas la valeur de revente. Une évaluation pour l'assurance mesure souvent le coût de remplacement, à neuf, en magasin. Si tu devais revendre, tu en tirerais souvent bien moins. Alors l'application permet de noter les deux, et c'est la valeur de revente qui compte dans la valeur nette.

ÉLISE: Et on peut aussi choisir de ne pas compter certains objets ?

THOMAS: Oui, et beaucoup de gens le font. La montre de ton grand-père, tu ne la vendras jamais. Tu peux l'inventorier, pour l'assurance et la succession, mais l'exclure de la valeur nette. C'est un simple interrupteur.

## Les cas particuliers

ÉLISE: Et il y a des cas plus exotiques, tu disais ?

THOMAS: Quelques-uns, oui. Les cryptomonnaies dans un portefeuille matériel, d'abord. L'application ne s'y connecte pas, évidemment. Tu saisis la quantité détenue, et la valeur se calcule avec le cours que tu importes.

ÉLISE: Et surtout, on ne saisit jamais sa phrase de récupération dans l'application.

THOMAS: Jamais, jamais. Ni phrase de récupération, ni clé privée. Une application de suivi n'en a aucun besoin. Et si une application te la demande un jour, fuis.

ÉLISE: C'est noté. Ensuite ?

THOMAS: Les prêts à des proches. Tu as prêté cinq mille dollars à ton frère : c'est un actif, en théorie. L'application te laisse l'inscrire, avec un niveau de confiance que tu choisis, et éventuellement un échéancier de remboursement.

ÉLISE: Avec un niveau de confiance « approximatif », dans le cas de mon frère.

THOMAS: Je ne commenterai pas ta famille.

ÉLISE: Sage décision.

THOMAS: Il y a aussi les actions d'une entreprise non cotée, par exemple des options d'achat d'actions d'une jeune pousse où tu travailles. Leur valeur est très incertaine. On les classe à part, et par défaut, on ne les compte pas dans la valeur nette financière.

ÉLISE: Et les régimes de retraite d'employeur ? Moi, j'ai un régime à prestations déterminées.

THOMAS: Ah, c'est un cas passionnant. Un régime à prestations déterminées ne te donne pas un solde, il te promet une rente. Deux façons de le représenter : soit comme un actif, avec la valeur de transfert indiquée sur ton relevé annuel, soit comme un revenu futur dans les projections de retraite.

ÉLISE: Et on choisit ?

THOMAS: On choisit, et l'application explique la différence. Mais on évite de le compter deux fois, une fois comme actif et une fois comme revenu futur. Encore le double comptage !

## Un bien à l'étranger

ÉLISE: Une situation qu'on rencontre souvent chez nos auditeurs : un appartement en France, hérité ou acheté avant de s'installer au Québec. Ou l'inverse.

THOMAS: Oui, et ça ajoute deux couches de complexité : la devise et le contexte local. L'appartement est évalué en euros, avec des références françaises, et son prêt éventuel aussi.

ÉLISE: Donc on l'enregistre en euros ?

THOMAS: Exactement. Le compte immobilier a sa devise, l'euro, et toutes ses estimations sont saisies en euros. La conversion en dollars canadiens ne se fait qu'à l'affichage, avec le taux du jour, comme on l'a vu hier.

ÉLISE: Comme ça, si l'euro monte, je vois l'effet de change séparément de l'effet du marché immobilier.

THOMAS: Voilà. Si ton appartement n'a pas changé de valeur en euros mais que ta valeur nette a monté, tu sais que c'est le change, et pas l'immobilier parisien.

ÉLISE: Et pour l'estimation, on a des sources publiques aussi en France ?

THOMAS: Oui. Il existe en France une base publique des prix de vente immobiliers, que l'on peut consulter en ligne. Comme toujours, c'est toi qui la consultes dans ton navigateur, et tu saisis les ventes comparables dans l'application.

ÉLISE: Et la fiscalité, avec un bien dans deux pays ?

THOMAS: Ça, c'est un vaste sujet, et on lui consacre un épisode entier plus tard dans la série, sur les comptes transfrontaliers. Pour l'instant, l'important, c'est que le modèle de données sache qu'un bien est situé dans un pays et libellé dans une devise. Tout le reste en découle.

## Saisir sans corvée

ÉLISE: Je vais être franche : tout ce qu'on vient de décrire, ça demande de la saisie manuelle. Et la saisie manuelle, c'est ce qui fait abandonner les gens.

THOMAS: Tu as complètement raison, et c'est la critique la plus juste qu'on puisse faire à notre approche. Alors on a pensé la saisie pour qu'elle prenne le moins de temps possible.

ÉLISE: Par exemple ?

THOMAS: D'abord, des modèles par type d'actif. Tu choisis « maison », et l'application ne te demande que ce qui compte : adresse facultative, date et prix d'achat, méthode d'estimation, hypothèque associée. Rien de plus.

ÉLISE: L'adresse facultative ?

THOMAS: Facultative, oui. Elle ne sert qu'à toi, pour t'y retrouver si tu as plusieurs biens. Et même si elle reste chiffrée sur ton Mac, rien ne t'oblige à la donner.

ÉLISE: D'accord. Et ensuite ?

THOMAS: Ensuite, un rythme. Pour les actifs hors bourse, une mise à jour par an suffit largement. L'application regroupe tout dans une petite revue annuelle : « Voici tes six actifs estimés, voici leur dernière valeur, veux-tu les mettre à jour ? » Dix minutes, une fois par an.

ÉLISE: Une fois par an, je peux le faire. C'est moins long que de remplir sa déclaration de revenus.

THOMAS: Beaucoup moins long ! Et pour les justificatifs, il suffit de glisser une photo ou un P D F sur la fiche de l'actif. Pas de formulaire.

## Les dettes du quotidien

ÉLISE: On a parlé de l'hypothèque. Mais il y a d'autres dettes.

THOMAS: Oui : cartes de crédit, marges de crédit, prêts auto, prêts étudiants. Pour chacune, le solde vient des imports. On ajoute le taux et la mensualité, et l'application calcule la date de fin et le coût total des intérêts.

ÉLISE: Et elle peut suggérer un ordre de remboursement ?

THOMAS: Le moteur de règles peut présenter deux stratégies classiques, sans en imposer une. Rembourser d'abord la dette au taux le plus élevé, ce qui coûte le moins cher au total. Ou rembourser d'abord la plus petite dette, pour la satisfaction de la voir disparaître.

ÉLISE: L'avalanche et la boule de neige.

THOMAS: Exactement, les deux noms qu'on leur donne souvent. Mathématiquement, l'avalanche gagne. Psychologiquement, la boule de neige aide certaines personnes à tenir. L'application montre les chiffres des deux, et te laisse choisir.

## Les actifs de Marie

ÉLISE: Et Marie, dans tout ça ?

THOMAS: Marie a acheté son condo en deux mille dix-neuf, pour trois cent quatre-vingt-quinze mille dollars. Son évaluation municipale est de quatre cent cinquante-deux mille. Et avec quatre ventes comparables récentes dans son immeuble et sa rue, l'application calcule environ quatre cent quatre-vingt mille.

ÉLISE: Trois méthodes, trois chiffres.

THOMAS: Voilà, affichés côte à côte. Elle retient les ventes comparables, quatre cent quatre-vingt mille, marqué « estimé, juin ». Et la valeur nette de frais de vente, avec cinq pour cent de frais, tombe à quatre cent cinquante-six mille.

ÉLISE: Et son hypothèque ?

THOMAS: Trois cent dix mille dollars de solde, à taux fixe, avec un renouvellement en deux mille vingt-huit. L'application lui montre que plus de la moitié de sa mensualité part encore en intérêts. Ça surprend toujours.

ÉLISE: Et sa voiture ?

THOMAS: Achetée trente-deux mille dollars en deux mille vingt-deux. Le modèle de dépréciation donne environ quatorze mille cinq cents. Elle a regardé quelques annonces et ajusté à quatorze mille trois cents.

ÉLISE: Et elle a une montre, Marie ?

THOMAS: Celle de sa grand-mère, justement. Évaluée neuf mille dollars pour l'assurance, environ sept mille à la revente. Elle l'a inventoriée, avec photos et facture, mais exclue de sa valeur nette. C'est un souvenir, pas un placement.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : chaque valeur hors bourse porte un niveau de confiance, une date et une méthode. On sait toujours sur quoi repose le chiffre.

ÉLISE: Deux : pour l'immobilier, plusieurs méthodes côte à côte, prix d'achat, évaluation municipale, ventes comparables et indexation, avec une valeur nette de frais de vente.

THOMAS: Trois : l'hypothèque calculée localement, avec les règles canadiennes, et chaque paiement découpé en capital et en intérêts.

ÉLISE: Quatre : véhicules dépréciés selon un modèle ajustable, objets de valeur inventoriés avec leurs justificatifs, et la liberté de les exclure de la valeur nette.

THOMAS: Et cinq : les cas particuliers traités avec prudence. Cryptomonnaies sans jamais de clé privée, prêts aux proches, actions non cotées, et régimes de retraite sans double comptage.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode huit, on mesure enfin la performance de ses placements. Rendement pondéré dans le temps ou taux de rendement interne : deux façons de calculer, deux réponses différentes, et on verra pourquoi Portfolio Performance et Sharesight affichent les deux.

ÉLISE: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
