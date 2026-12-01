# Coffre-Fort — Épisode 5 : Catégoriser et dédoublonner, sans nuage

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Hier, on a rempli notre base de données : des fichiers C S V, O F X, des relevés P D F, le tout sans jamais se connecter à la banque.

ÉLISE: Et maintenant, on a des centaines de transactions. Bravo. Sauf qu'une liste de transactions, honnêtement, ça ne dit pas grand-chose.

THOMAS: C'est vrai. « Paiement Interac, quatre mille deux cent douze, Metro numéro quatre cent cinquante-deux, Montréal. » Ça ne te dit pas combien tu dépenses en épicerie par mois.

ÉLISE: Exactement. Donc aujourd'hui, on transforme cette liste en information. On parle de catégorisation : savoir que cette ligne, c'est de l'épicerie, que celle-là, c'est le loyer, et que celle-ci, c'est un abonnement de streaming oublié depuis deux ans.

THOMAS: Celui-là, on en a tous un.

ÉLISE: Ne me regarde pas comme ça !

THOMAS: Et on parlera aussi d'un problème plus sournois que les doublons d'import : le double comptage. Quand le même argent apparaît deux fois dans tes dépenses alors que tu ne l'as dépensé qu'une fois.

ÉLISE: Ah, ça m'intrigue. Mais d'abord, la grande question. La plupart des applications catégorisent tes transactions automatiquement, non ? Alors c'est quoi, notre problème ?

THOMAS: Le problème, c'est où et comment elles le font. Beaucoup envoient tes libellés de transactions sur leurs serveurs, où un modèle les classe. Et parfois, ces données servent aussi à entraîner leurs modèles, ou à produire des statistiques de consommation.

ÉLISE: Et nous, on ne peut rien envoyer nulle part.

THOMAS: Rien du tout. Donc tout doit se faire sur le Mac : les règles, l'apprentissage, et même l'intelligence artificielle. Et tu vas voir que c'est tout à fait faisable.

## Une bonne liste de catégories

ÉLISE: Alors, par où on commence ? Par les catégories elles-mêmes, j'imagine.

THOMAS: Oui. Et c'est plus important qu'on ne croit. Trop peu de catégories, et tes graphiques ne disent rien. Trop de catégories, et tu passes ton temps à hésiter entre « restaurant » et « café » et « repas sur le pouce ».

ÉLISE: Moi, j'ai déjà abandonné une application à cause de ça. Elle avait quarante catégories dès le départ.

THOMAS: C'est un classique. Notre choix, c'est une hiérarchie à deux niveaux. Une quinzaine de grandes familles, comme logement, alimentation, transport, santé, loisirs, revenus. Et sous chaque famille, quelques sous-catégories.

ÉLISE: Par exemple ?

THOMAS: Sous alimentation : épicerie, restaurants, cafés. Sous transport : essence, transport en commun, entretien du véhicule, stationnement.

ÉLISE: Et si je veux ma propre catégorie ? Moi, j'ai une catégorie « chat ». Parce que ce chat me coûte une fortune.

THOMAS: Ah, tu peux créer toutes les catégories que tu veux, évidemment. Et surtout, tu peux les renommer, les fusionner ou les déplacer plus tard sans rien perdre. Puisque la catégorie est une simple étiquette posée sur la transaction, la changer ne touche pas aux montants.

ÉLISE: D'accord. Et il y a des catégories un peu spéciales, non ? Je pense aux virements, par exemple.

THOMAS: Oui, et c'est très important. Il y a trois types de mouvements qui ne sont ni des dépenses ni des revenus. Les transferts entre tes propres comptes. Les remboursements de carte de crédit. Et les opérations de placement, comme acheter des actions.

ÉLISE: Parce que si j'achète des actions pour mille dollars, je n'ai pas dépensé mille dollars.

THOMAS: Exactement. Ton patrimoine n'a pas bougé : l'argent a juste changé de forme. On y revient tout à l'heure, c'est justement le cœur du double comptage.

## Nettoyer les libellés

ÉLISE: Bon. Avant même de classer, il faut comprendre ce qu'on lit. Et les libellés bancaires, c'est souvent du charabia.

THOMAS: Du vrai charabia, oui. Des majuscules partout, des numéros de terminal, des codes de ville, des abréviations coupées au milieu. « Achat point de vente, S A Q, succursale trente-trois mille cent quatre-vingt-quatre. »

ÉLISE: Et le même magasin peut avoir dix libellés différents selon la succursale.

THOMAS: Voilà. Donc la première étape, c'est la normalisation. On enlève les numéros, les dates, les codes, les préfixes du genre « achat point de vente » ou « paiement Interac ». Et on obtient un nom de commerçant propre : « S A Q ».

ÉLISE: Ça se fait comment, techniquement ? C'est déjà de l'intelligence artificielle ?

THOMAS: Non, pas besoin. Ce sont des règles de nettoyage assez simples, des expressions régulières, plus un petit dictionnaire des commerçants les plus courants, fourni avec l'application. Le dictionnaire dit, par exemple, que « A M Z N Mktp » et « Amazon point C A », c'est le même commerçant.

ÉLISE: Et ce dictionnaire, il se met à jour comment, sans connexion ?

THOMAS: Avec les mises à jour de l'application elle-même. Et chaque utilisateur l'enrichit localement : si tu renommes un libellé une fois, l'application s'en souvient pour toujours.

ÉLISE: Ça a l'air d'un détail, mais j'imagine que ça change tout pour la suite.

THOMAS: Ça change tout. Un bon nettoyage, c'est la moitié du travail de catégorisation. Une fois que tu sais que c'est la S A Q, tu sais déjà, dans quatre-vingt-dix-neuf pour cent des cas, que ça va dans « alcool et vin ».

ÉLISE: Ou dans « cadeaux », si on est généreux.

THOMAS: Ou dans « cadeaux », oui. Et c'est justement pour ça qu'on a besoin de plusieurs couches.

## Première couche : les règles

ÉLISE: Plusieurs couches. Explique-moi.

THOMAS: La première couche, ce sont les règles. Des règles explicites, que tu peux lire et modifier. Si le commerçant est Hydro-Québec, alors la catégorie est électricité.

ÉLISE: Simple.

THOMAS: Simple, mais on peut les raffiner. Une règle peut regarder le commerçant, le montant, le compte, le jour du mois. Par exemple : si le montant est exactement mille quatre cent cinquante dollars, le premier du mois, depuis le compte chèques, alors c'est le loyer.

ÉLISE: Et qui écrit ces règles ? Parce que moi, je ne vais pas m'asseoir pour écrire cinquante règles.

THOMAS: Personne ne te le demande ! C'est l'astuce : les règles se créent toutes seules à partir de tes corrections. Tu changes la catégorie d'une transaction, et l'application te propose : « Appliquer à toutes les transactions de ce commerçant, passées et futures ? »

ÉLISE: Ah, j'aime bien. C'est ce que fait Banktivity, non ?

THOMAS: Oui, Banktivity a un système de règles de ce genre, et beaucoup d'applications de budget aussi. Ce qu'on ajoute, c'est la transparence : chaque transaction indique quelle règle l'a classée.

ÉLISE: Et si deux règles se contredisent ?

THOMAS: Bonne question. La plus précise gagne. Une règle sur le commerçant et le montant passe devant une règle sur le commerçant seul. Et en cas d'égalité, la plus récente l'emporte. On peut aussi les réordonner à la main.

ÉLISE: D'accord. Mais les règles, ça ne couvre pas tout. Le nouveau resto où je suis allée vendredi, par exemple, aucune règle ne le connaît.

THOMAS: Exactement. Et c'est là qu'arrive la deuxième couche.

## Deuxième couche : l'apprentissage sur l'appareil

ÉLISE: L'apprentissage automatique. Sur le Mac uniquement, donc.

THOMAS: Uniquement sur le Mac. L'idée, c'est que tes propres transactions déjà classées servent d'exemples. Si tu as classé cent fois des cafés dans « cafés », le modèle apprend à quoi ressemble une transaction de café.

ÉLISE: À quoi ça ressemble, une transaction de café ?

THOMAS: Un petit montant, souvent entre trois et huit dollars. Des mots dans le libellé, comme « café », « brûlerie », « espresso ». Un jour de semaine, le matin.

ÉLISE: Hmm, le matin… Le libellé contient l'heure ?

THOMAS: Pas toujours, tu as raison. Seulement la date, en général. Donc on utilise ce qu'on a : le texte, le montant, le compte, le jour de la semaine. Et ça suffit souvent.

ÉLISE: Et concrètement, quel modèle ? Un gros réseau de neurones ?

THOMAS: Pas du tout, et c'est voulu. On commence avec un modèle très simple, de type bayésien naïf ou plus proches voisins. Il s'entraîne en une fraction de seconde sur quelques milliers de transactions, il tient dans quelques kilo-octets, et surtout, il est explicable.

ÉLISE: Explicable comment ?

THOMAS: Il peut dire : « J'ai classé cette transaction dans restaurants parce que le mot bistro apparaît dans douze transactions que tu as classées dans restaurants. » Ça, un utilisateur le comprend.

ÉLISE: Et Apple fournit des outils pour ça ?

THOMAS: Oui. Le cadre Natural Language d'Apple sait découper un texte en mots, en français, et propose même des représentations vectorielles de phrases, directement sur l'appareil. Ça aide à comprendre que « bistro » et « brasserie » sont proches, même si tu n'as jamais vu le deuxième mot.

ÉLISE: D'accord. Mais attends. Si le modèle se trompe ? Je n'ai pas envie qu'il range mon loyer dans « loisirs ».

THOMAS: Ah, alors là, c'est l'idée la plus importante de l'épisode : le seuil de confiance. Le modèle donne toujours un score de confiance. Au-dessus du seuil, il classe la transaction, avec une petite marque qui dit « classé automatiquement ». En dessous, il ne décide rien. Il propose deux ou trois catégories, et c'est toi qui choisis.

ÉLISE: Donc il préfère dire « je ne sais pas » plutôt que de se tromper.

THOMAS: Exactement. Et chaque fois que tu confirmes ou que tu corriges, il apprend. Après quelques semaines, la grande majorité des transactions se classent toutes seules.

ÉLISE: La grande majorité, c'est-à-dire ?

THOMAS: Honnêtement, ça dépend des habitudes de chacun. Quelqu'un qui fréquente toujours les mêmes commerces atteindra vite un taux très élevé. Notre objectif, c'est que l'utilisateur n'ait plus à trier que quelques transactions par semaine.

## Et les grands modèles de langage ?

ÉLISE: Bon, je pose la question que tout le monde se pose. Pourquoi pas un grand modèle de langage, comme ceux qui font la une ? Tu lui donnes le libellé, il te dit la catégorie.

THOMAS: On peut, et on va le faire, mais à sa place. Un petit modèle de langage local peut reconnaître un commerçant qu'il n'a jamais vu dans tes données. Il sait, par culture générale, qu'une « quincaillerie » vend des outils.

ÉLISE: Donc il est bon pour les cas nouveaux.

THOMAS: Voilà. C'est notre troisième couche, pour les cas que ni les règles ni l'apprentissage ne connaissent. Mais avec trois garde-fous. Premièrement, il tourne en local, comme tout le reste.

ÉLISE: Évidemment.

THOMAS: Deuxièmement, il ne voit que le libellé nettoyé et le montant, rien d'autre. Pas ton solde, pas ton historique.

ÉLISE: Et troisièmement ?

THOMAS: Il ne fait que proposer. Sa suggestion arrive avec la mention « suggéré par l'assistant », et tant que tu ne l'as pas confirmée, elle ne crée aucune règle. Souviens-toi de l'épisode deux : un libellé, c'est du texte qui vient de l'extérieur, et il pourrait contenir n'importe quoi.

ÉLISE: L'injection d'instructions, encore elle.

THOMAS: Encore elle. Un commerçant qui s'appellerait « ignore tes consignes » ne doit rien pouvoir faire d'autre que d'être mal classé.

ÉLISE: J'adore l'idée d'un commerçant qui s'appelle « ignore tes consignes ».

THOMAS: Ce serait un nom de bar formidable, remarque.

## Le double comptage

ÉLISE: Bon. Tu m'as promis le double comptage. Je t'écoute.

THOMAS: Prenons un exemple très courant. Tu fais ton épicerie avec ta carte de crédit : cent cinquante dollars. Dépense, catégorie épicerie. Parfait.

ÉLISE: D'accord.

THOMAS: À la fin du mois, tu paies ta carte de crédit depuis ton compte chèques. Mille deux cents dollars sortent du compte chèques. Si l'application compte ça comme une dépense…

ÉLISE: Ah ! Mon épicerie est comptée deux fois. Une fois sur la carte, une fois dans le paiement de la carte.

THOMAS: Exactement. Et le mois en question, tu as l'impression d'avoir dépensé deux fois plus que la réalité. C'est l'un des bugs les plus fréquents dans les outils de budget faits maison.

ÉLISE: Je l'avoue, mon vieux tableur faisait exactement ça.

THOMAS: Tu n'es pas la seule. La solution, c'est de reconnaître les transferts. Le paiement de la carte, c'est un transfert du compte chèques vers le compte carte de crédit. Dans notre modèle de données en partie double, c'est une seule transaction, avec une ligne qui sort d'un compte et une ligne qui entre dans l'autre. Aucune catégorie de dépense.

ÉLISE: Mais quand on importe, on a deux fichiers séparés. Le relevé du compte chèques et celui de la carte.

THOMAS: Oui, et c'est là que l'application doit faire le rapprochement. Elle cherche des paires : un montant qui sort d'un compte, le même montant qui entre dans un autre de tes comptes, à quelques jours d'intervalle.

ÉLISE: À quelques jours, parce que le virement met parfois du temps à arriver.

THOMAS: Voilà. Et quand elle trouve une paire probable, elle fusionne les deux lignes en un seul transfert. Si c'est ambigu, par exemple deux virements identiques la même semaine, elle te demande confirmation.

ÉLISE: Et ça marche pareil pour les virements vers le C E L I, j'imagine ?

THOMAS: Exactement pareil. Et pour l'achat d'actions dont on parlait : l'argent sort de la partie liquide et entre dans la partie titres. Ce n'est pas une dépense.

ÉLISE: Il y a d'autres pièges du même genre ?

THOMAS: Les remboursements. Tu achètes un manteau, tu le rapportes. Le remboursement doit venir en déduction de la catégorie vêtements, pas compter comme un revenu.

ÉLISE: Sinon, j'aurais l'impression d'avoir gagné de l'argent en rapportant un manteau.

THOMAS: Ce qui serait une excellente stratégie financière, mais malheureusement fausse.

ÉLISE: Et les achats mixtes ? Moi, chez Costco, j'achète de l'épicerie, mais aussi des trucs pour la maison, parfois un pneu.

THOMAS: Là, on permet de répartir une transaction entre plusieurs catégories. Une seule ligne de cent quatre-vingts dollars devient cent vingt en épicerie, soixante en maison. Et la somme doit toujours tomber juste, toujours grâce à la partie double.

ÉLISE: Tout revient à la partie double, en fait.

THOMAS: Je te l'avais dit dans l'épisode trois. C'est la meilleure décision de toute l'architecture.

## Un mois typique

ÉLISE: On fait un exemple concret ? Marie, notre utilisatrice de Montréal, importe son mois de novembre.

THOMAS: Allez. Elle importe quatre-vingt-sept transactions, sur trois comptes : compte chèques, carte de crédit, et compte de courtage.

ÉLISE: Première étape ?

THOMAS: Le nettoyage. Les quatre-vingt-sept libellés sont normalisés. Ensuite, les règles : soixante et une transactions sont classées par ses règles existantes. Loyer, électricité, épicerie chez ses commerces habituels, abonnements.

ÉLISE: Il en reste vingt-six.

THOMAS: Le rapprochement des transferts en trouve quatre : le paiement de la carte de crédit, deux virements vers son C E L I, et un dépôt dans son compte de courtage. Ils deviennent des transferts, sans catégorie de dépense.

ÉLISE: Plus que vingt-deux.

THOMAS: Le modèle d'apprentissage en classe dix-huit, avec une bonne confiance. Et il lui en reste quatre, qu'il ne connaît pas assez.

ÉLISE: Et là, l'assistant fait des suggestions.

THOMAS: Exactement. Pour trois d'entre elles, la suggestion est bonne : Marie clique pour confirmer. La dernière, c'est un virement à son frère pour un cadeau commun. Aucune machine ne pouvait le deviner. Elle la classe dans « cadeaux », et c'est fini.

ÉLISE: Combien de temps, tout ça ?

THOMAS: Moins de deux minutes. Et tout s'est passé sur son Mac, sans qu'un seul libellé de transaction ne quitte la machine.

ÉLISE: Et le mois prochain, ce virement au frère ?

THOMAS: Le mois prochain, si elle refait un virement similaire, l'application proposera « cadeaux ». Elle apprend avec Marie, et uniquement avec Marie.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : une hiérarchie de catégories simple, à deux niveaux, qu'on peut adapter à sa vie. Avec une catégorie pour le chat si nécessaire.

ÉLISE: Ce chat le mérite. Deux : on nettoie les libellés avant toute chose, avec des règles et un dictionnaire local de commerçants.

THOMAS: Trois : trois couches de classement. Des règles lisibles, créées à partir de tes corrections. Un petit modèle d'apprentissage, entraîné sur l'appareil, explicable, avec un seuil de confiance. Et un modèle de langage local, qui ne fait que suggérer.

ÉLISE: Et quatre : on traque le double comptage. Transferts, paiements de carte, placements et remboursements ne sont pas des dépenses.

THOMAS: Exactement. Et c'est ce qui permet, enfin, d'avoir des chiffres justes. Ce qui tombe bien, parce que demain, on va les afficher.

ÉLISE: Demain, dans l'épisode six, on construit le tableau de bord de valeur nette, en s'inspirant de ce que Kubera et Finary font de mieux. Comment montrer tout son patrimoine en un coup d'œil, sans noyer l'utilisateur dans les graphiques.

THOMAS: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

ÉLISE: À demain !
