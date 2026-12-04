# Coffre-Fort — Épisode 5 (nouvelle version) : Catégoriser et dédoublonner, sans nuage

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 20 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Hier, on a rempli notre base de données : des fichiers C S V, O F X, des relevés P D F, le tout sans jamais se connecter à la banque.

ÉLISE: Résultat, on a des centaines de transactions. Bravo. Sauf qu'une liste de transactions, honnêtement, ça ne dit pas grand-chose.

THOMAS: C'est vrai. « Paiement Interac, quatre mille deux cent douze, Metro numéro quatre cent cinquante-deux, Montréal. » Ça ne te dit pas combien tu dépenses en épicerie par mois.

ÉLISE: Exactement. Donc aujourd'hui, on transforme cette liste en information. Savoir que cette ligne, c'est de l'épicerie, que celle-là, c'est le loyer, et que celle-ci, c'est un abonnement de vidéo en ligne oublié depuis deux ans.

THOMAS: Celui-là, on en a tous un.

ÉLISE: Ne me regarde pas comme ça !

THOMAS: Et on parlera aussi d'un problème plus sournois : le double comptage. Quand le même argent apparaît deux fois dans tes dépenses alors que tu ne l'as dépensé qu'une fois.

ÉLISE: Ah, ça m'intrigue. Mais d'abord, une question. La plupart des applications catégorisent tes transactions automatiquement, non ? C'est quoi, notre problème ?

THOMAS: Le problème, c'est où elles le font. Beaucoup envoient tes libellés de transactions sur leurs serveurs, où un modèle les classe. Et ces libellés, c'est ta vie : ta pharmacie, ton bar du vendredi, ton don à telle association.

ÉLISE: Hmm. Vu comme ça, ce n'est pas anodin.

THOMAS: Pas du tout. Et nous, on ne peut rien envoyer nulle part. Donc tout doit se faire sur le Mac : les règles, l'apprentissage, et même l'intelligence artificielle.

ÉLISE: Et c'est faisable ?

THOMAS: Tout à fait. Tu vas voir.

## Une bonne liste de catégories

ÉLISE: Alors, par où on commence ? Par les catégories elles-mêmes, j'imagine.

THOMAS: Oui. Et c'est plus important qu'on ne croit. Trop peu de catégories, et tes graphiques ne disent rien. Trop, et tu passes ton temps à hésiter entre « restaurant », « café » et « repas sur le pouce ».

ÉLISE: Moi, j'ai déjà abandonné une application à cause de ça. Elle avait quarante catégories dès le départ.

THOMAS: Un classique. Notre choix, c'est une hiérarchie à deux niveaux. Une quinzaine de grandes familles, comme logement, alimentation, transport, santé, loisirs, revenus. Et sous chaque famille, quelques sous-catégories.

ÉLISE: Par exemple ?

THOMAS: Sous alimentation : épicerie, restaurants, cafés. Sous transport : essence, transport en commun, entretien du véhicule, stationnement.

ÉLISE: Et si je veux ma propre catégorie ? Moi, j'ai une catégorie « chat ».

THOMAS: Une catégorie « chat » ?

ÉLISE: Parce que ce chat me coûte une fortune.

THOMAS: Ah, tu peux créer toutes les catégories que tu veux. Et surtout, les renommer, les fusionner ou les déplacer plus tard sans rien perdre. La catégorie, c'est une simple étiquette posée sur la transaction. La changer ne touche pas aux montants.

ÉLISE: D'accord. Et il y a des catégories un peu spéciales, non ? Je pense aux virements.

THOMAS: Oui, et c'est crucial. Il y a des mouvements qui ne sont ni des dépenses ni des revenus. Les transferts entre tes propres comptes, les paiements de carte de crédit, et les opérations de placement, comme acheter des actions.

ÉLISE: Parce que si j'achète des actions pour mille dollars, je n'ai pas dépensé mille dollars.

THOMAS: Exactement. Ton patrimoine n'a pas bougé : l'argent a juste changé de forme. Garde ça en tête, c'est le cœur du double comptage, on y arrive tout à l'heure.

## Nettoyer les libellés

ÉLISE: Bon. Avant même de classer, il faut comprendre ce qu'on lit. Et les libellés bancaires, c'est souvent du charabia.

THOMAS: Du vrai charabia. Des majuscules partout, des numéros de terminal, des codes de ville, des abréviations coupées au milieu. « Achat point de vente, S A Q, succursale trente-trois mille cent quatre-vingt-quatre. »

ÉLISE: Et le même magasin peut avoir dix libellés différents selon la succursale.

THOMAS: Voilà. Donc la première étape, c'est la normalisation. On enlève les numéros, les dates, les codes, les préfixes du genre « achat point de vente ». Et on obtient un nom de commerçant propre : « S A Q ».

ÉLISE: Et ça, c'est déjà de l'intelligence artificielle ?

THOMAS: Non, pas besoin. Ce sont des règles de nettoyage assez simples, des expressions régulières, plus un petit dictionnaire des commerçants courants, fourni avec l'application. Il sait, par exemple, que « A M Z N Mktp » et « Amazon point C A », c'est le même commerçant.

ÉLISE: Et ce dictionnaire, il se met à jour comment, sans connexion ?

THOMAS: Avec les mises à jour de l'application elle-même. Et chacun l'enrichit localement : si tu renommes un libellé une fois, l'application s'en souvient.

ÉLISE: Ça a l'air d'un détail.

THOMAS: C'est… en fait, c'est la moitié du travail. Une fois que tu sais que c'est la S A Q, tu sais déjà, presque toujours, que ça va dans « alcool et vin ».

ÉLISE: Ou dans « cadeaux », si on est généreux.

THOMAS: Ou dans « cadeaux », oui. Et c'est justement pour ça qu'on a besoin de plusieurs couches.

## Première couche : les règles

ÉLISE: Plusieurs couches. Vas-y, explique.

THOMAS: La première couche, ce sont les règles. Des règles explicites, que tu peux lire et modifier. Si le commerçant est Hydro-Québec, alors la catégorie est électricité.

ÉLISE: Simple.

THOMAS: Simple, mais on peut raffiner. Une règle peut regarder le commerçant, le montant, le compte, le jour du mois. Par exemple : mille quatre cent cinquante dollars pile, le premier du mois, depuis le compte chèques ? C'est le loyer.

ÉLISE: Et qui écrit ces règles ? Parce que moi, je ne vais pas m'asseoir pour en écrire cinquante.

THOMAS: Personne ne te le demande ! C'est l'astuce : les règles naissent de tes corrections. Tu changes la catégorie d'une transaction, et l'application te propose : « Appliquer à toutes les transactions de ce commerçant, passées et futures ? »

ÉLISE: Ah, j'aime bien. Ça existe déjà ailleurs, non ?

THOMAS: Oui, Banktivity a un système de règles de ce genre, et Sure aussi permet de classer automatiquement selon le commerçant. Ce qu'on ajoute, c'est la transparence : chaque transaction indique quelle règle l'a classée, et tu peux cliquer pour la voir.

ÉLISE: Et si deux règles se contredisent ?

THOMAS: La plus précise gagne. Une règle sur le commerçant et le montant passe devant une règle sur le commerçant seul. À égalité, la plus récente l'emporte. Et tu peux les réordonner à la main.

ÉLISE: D'accord. Mais attends, attends. Si j'ajoute une règle aujourd'hui, elle change aussi mes vieilles transactions ?

THOMAS: Seulement si tu le demandes. Et avant de l'appliquer au passé, l'application te montre la liste : « Cette règle modifierait quarante-deux transactions. » Tu vérifies, tu confirmes. Et c'est annulable.

ÉLISE: Bon. Mais les règles ne couvrent pas tout. Le nouveau resto où je suis allée vendredi, aucune règle ne le connaît.

THOMAS: Exactement. Et c'est là qu'arrive la deuxième couche.

## Deuxième couche : l'apprentissage sur l'appareil

ÉLISE: L'apprentissage automatique. Sur le Mac uniquement, donc.

THOMAS: Uniquement sur le Mac. L'idée, c'est que tes propres transactions déjà classées servent d'exemples. Si tu as classé cent fois des cafés dans « cafés », le modèle apprend à quoi ressemble une transaction de café.

ÉLISE: Et ça ressemble à quoi, une transaction de café ?

THOMAS: Un petit montant, souvent entre trois et huit dollars. Des mots dans le libellé, comme « café », « brûlerie », « espresso ». Un jour de semaine, le matin.

ÉLISE: Hmm, le matin ? Le libellé contient l'heure ?

THOMAS: Pas souvent, tu as raison. Seulement la date, en général. Donc on utilise ce qu'on a : le texte, le montant, le compte, le jour de la semaine. Et ça suffit souvent.

ÉLISE: Et quel modèle ? Un gros réseau de neurones ?

THOMAS: Pas du tout, et c'est voulu. On commence avec un modèle très simple, de type bayésien naïf ou plus proches voisins. Il s'entraîne en une fraction de seconde sur quelques milliers de transactions, il est minuscule, et surtout, il est explicable.

ÉLISE: Explicable comment ?

THOMAS: Il peut dire : « J'ai classé cette transaction dans restaurants parce que le mot bistro apparaît dans douze transactions que tu as classées dans restaurants. » Ça, n'importe qui le comprend.

ÉLISE: Et Apple fournit des outils pour ça ?

THOMAS: Oui. Le cadre Natural Language d'Apple sait découper un texte en mots, en français, et propose des représentations vectorielles, directement sur l'appareil. Ça aide à comprendre que « bistro » et « brasserie » sont proches, même si tu n'as jamais vu le deuxième mot.

ÉLISE: D'accord. Mais si le modèle se trompe ? Je n'ai pas envie qu'il range mon loyer dans « loisirs ».

THOMAS: Alors là, c'est l'idée la plus importante de l'épisode : le seuil de confiance. Le modèle donne toujours un score. Au-dessus du seuil, il classe la transaction, avec une petite marque « classé automatiquement ». En dessous, il ne décide rien. Il propose deux ou trois catégories, et c'est toi qui choisis.

ÉLISE: Donc il préfère dire « je ne sais pas » plutôt que de se tromper.

THOMAS: Exactement. Et chaque fois que tu confirmes ou que tu corriges, il apprend.

ÉLISE: Et il apprend vite ?

THOMAS: Honnêtement, ça dépend des habitudes de chacun. Quelqu'un qui fréquente toujours les mêmes commerces atteindra vite un taux élevé. L'objectif, c'est qu'après quelques semaines, il ne te reste que quelques transactions à trier par semaine.

ÉLISE: Et ce modèle, il est à moi ? Il n'apprend pas des autres utilisateurs ?

THOMAS: Il est à toi, et seulement à toi. C'est une limite, d'ailleurs : au début, il ne sait rien. Les applications en ligne apprennent de millions d'utilisateurs, elles démarrent plus fort. Nous, on compense avec les règles et le dictionnaire de départ.

ÉLISE: Un compromis assumé, donc.

THOMAS: Assumé. Un peu moins de magie le premier jour, en échange d'un modèle qui ne sait rien de personne d'autre, et que personne d'autre ne connaît.

## Troisième couche : un modèle de langage local, qui suggère

ÉLISE: Bon, je pose la question que tout le monde se pose. Pourquoi pas un grand modèle de langage, comme ceux qui font la une ? Tu lui donnes le libellé, il te dit la catégorie.

THOMAS: On va le faire, mais à sa place. Un petit modèle de langage local peut reconnaître un commerçant qu'il n'a jamais vu dans tes données. Il sait, par culture générale, qu'une « quincaillerie » vend des outils.

ÉLISE: Donc il est bon pour les cas nouveaux.

THOMAS: Voilà. C'est notre troisième couche, pour ce que ni les règles ni l'apprentissage ne connaissent. Mais avec des garde-fous. D'abord, il tourne en local, comme tout le reste.

ÉLISE: Évidemment.

THOMAS: Ensuite, il ne voit que le libellé nettoyé et le montant. Pas ton solde, pas ton historique.

ÉLISE: Et il décide ?

THOMAS: Non, il ne fait que proposer. Sa suggestion arrive avec la mention « suggéré par l'assistant », et tant que tu ne l'as pas confirmée, elle ne crée aucune règle. Souviens-toi de l'épisode deux : un libellé, c'est du texte qui vient de l'extérieur, et il pourrait contenir n'importe quoi.

ÉLISE: L'injection d'instructions, encore elle.

THOMAS: Encore elle. Un commerçant qui s'appellerait « ignore tes consignes » ne doit rien pouvoir faire d'autre que d'être mal classé.

ÉLISE: J'adore l'idée d'un commerçant qui s'appelle « ignore tes consignes ».

THOMAS: Ce serait un nom de bar formidable, remarque.

ÉLISE: Et en plus, sa réponse est vérifiée ?

THOMAS: Oui. Le modèle doit répondre par une catégorie qui existe dans ta liste, rien d'autre. S'il invente une catégorie, ou s'il répond une phrase, la réponse est simplement ignorée. C'est du code classique qui fait la vérification, pas le modèle lui-même.

## La boîte de tri : rendre la corvée agréable

ÉLISE: Bon, trois couches, c'est très bien sur le papier. Mais en vrai, il me restera toujours des transactions à trier à la main. Comment on rend ça supportable ?

THOMAS: C'est une vraie question de conception. Si le tri est pénible, les gens arrêtent au bout de deux semaines, et toute la belle mécanique ne sert à rien.

ÉLISE: Je confirme, c'est exactement ce qui m'est arrivé avec le tableur.

THOMAS: Alors l'idée, c'est une boîte de tri, un peu comme une boîte de réception de courriels. Toutes les transactions qui attendent une décision au même endroit. Et l'objectif, c'est de la vider.

ÉLISE: La fameuse « boîte à zéro ».

THOMAS: Voilà. Et pour aller vite, on fait plusieurs choses. D'abord, le clavier. Flèche vers le bas pour passer à la suivante, une touche chiffrée pour accepter la première suggestion, la deuxième, la troisième.

ÉLISE: Donc je peux trier sans toucher la souris.

THOMAS: Exactement. Ensuite, on regroupe. Si six transactions viennent du même nouveau commerçant, on ne te les présente pas six fois. On te les présente une fois, avec « six transactions », et tu décides pour les six d'un coup.

ÉLISE: Ah, ça, c'est malin.

THOMAS: Et enfin, on met les plus grosses en premier. Une transaction de huit cents dollars mal classée fausse ton mois bien plus qu'un café à trois dollars.

ÉLISE: Hmm, je ne suis pas complètement d'accord. Les petites, il y en a beaucoup. Mises bout à bout, ça compte aussi.

THOMAS: C'est vrai. Disons que l'ordre par défaut combine les deux : le montant, et le nombre de transactions semblables. Et tu peux choisir un autre ordre si tu préfères, par date par exemple.

ÉLISE: D'accord. Et les transactions classées automatiquement, je peux les revoir ?

THOMAS: Oui. Il y a un filtre « classées automatiquement cette semaine ». Tu les survoles, et si quelque chose te choque, tu corriges. Ta correction devient un exemple de plus pour le modèle.

ÉLISE: Et est-ce que l'application me dit si elle s'améliore ?

THOMAS: Elle peut, oui. Une petite statistique, toujours calculée localement : le pourcentage de transactions classées sans ton intervention ce mois-ci, et le nombre de corrections. Si les corrections baissent de mois en mois, c'est bon signe.

ÉLISE: C'est un peu comme un bulletin de notes pour le modèle.

THOMAS: Un bulletin honnête, oui. Et s'il se met à se tromper davantage, par exemple parce que tu as déménagé et que tous tes commerces ont changé, tu le vois tout de suite.

ÉLISE: Ah, le déménagement. Nouveau quartier, nouvelle épicerie, nouveau café.

THOMAS: Voilà. Le modèle va hésiter pendant quelques semaines, il va descendre sous le seuil de confiance plus souvent, et donc te poser plus de questions. C'est exactement le comportement qu'on veut : quand il ne sait pas, il demande.

## Les abonnements et les dépenses récurrentes

ÉLISE: Tu sais ce que j'aimerais vraiment, moi ? Qu'on me retrouve ce fameux abonnement oublié.

THOMAS: Ah, ça, c'est un des plaisirs de la catégorisation. Une fois les libellés nettoyés, l'application peut repérer les dépenses récurrentes : même commerçant, montant identique ou très proche, à intervalle régulier.

ÉLISE: Tous les mois, par exemple.

THOMAS: Tous les mois, toutes les semaines, tous les ans. L'annuel, c'est le plus traître, d'ailleurs. Une fois par an, tu ne le vois jamais passer.

ÉLISE: Oh, je connais. Le renouvellement automatique d'un logiciel que je n'utilise plus. Je l'ai découvert en relisant un relevé.

THOMAS: Voilà. Donc l'application propose une liste des abonnements détectés, avec le coût mensuel et le coût annuel. Et elle signale ce qui change : un montant qui augmente, un nouveau commerçant récurrent.

ÉLISE: Mais elle ne peut pas savoir si je l'utilise encore.

THOMAS: Non, et elle ne prétend pas le savoir. Elle constate : « Ce paiement revient chaque mois depuis vingt-huit mois, pour un total de trois cent trente-cinq dollars. » C'est toi qui décides si ça vaut le coup.

ÉLISE: Rien qu'avec cette phrase, j'ai déjà envie de faire le ménage.

THOMAS: C'est souvent l'effet que ça fait. Et on reparlera de ces récurrences dans les épisodes sur le budget, parce qu'elles servent aussi à prévoir les dépenses à venir.

## Le double comptage

ÉLISE: Bon. Tu m'as promis le double comptage. Je t'écoute.

THOMAS: Prenons un exemple très courant. Tu fais ton épicerie avec ta carte de crédit : cent cinquante dollars. Dépense, catégorie épicerie. Parfait.

ÉLISE: D'accord.

THOMAS: À la fin du mois, tu paies ta carte depuis ton compte chèques. Mille deux cents dollars sortent du compte chèques. Si l'application compte ça comme une dépense…

ÉLISE: Ah ! Mon épicerie est comptée deux fois. Une fois sur la carte, une fois dans le paiement de la carte.

THOMAS: Exactement. Et ce mois-là, tu as l'impression d'avoir dépensé deux fois plus que la réalité. C'est une des erreurs les plus fréquentes dans les budgets faits maison.

ÉLISE: Je l'avoue, mon vieux tableur faisait exactement ça.

THOMAS: Tu n'es pas la seule. La solution, c'est de reconnaître les transferts. Le paiement de la carte, c'est un transfert du compte chèques vers la carte. Dans notre modèle en partie double, c'est une seule transaction, avec une ligne qui sort d'un compte et une ligne qui entre dans l'autre. Aucune catégorie de dépense.

ÉLISE: Mais quand on importe, on a deux fichiers séparés. Le relevé du compte chèques et celui de la carte.

THOMAS: Oui, et c'est là que l'application fait le rapprochement. Elle cherche des paires : un montant qui sort d'un compte, le même montant qui entre dans un autre de tes comptes, à quelques jours d'intervalle.

ÉLISE: Quelques jours, parce que le virement met parfois du temps à arriver.

THOMAS: Voilà. Quand elle trouve une paire probable, elle fusionne les deux lignes en un seul transfert. Si c'est ambigu, par exemple deux virements identiques la même semaine, elle te demande.

ÉLISE: Et pour les virements vers le C E L I, c'est pareil ?

THOMAS: Exactement pareil. Et pour l'achat d'actions : l'argent sort de la partie liquide et entre dans la partie titres. Ce n'est pas une dépense.

ÉLISE: Il y a d'autres pièges du même genre ?

THOMAS: Les remboursements. Tu achètes un manteau, tu le rapportes. Le remboursement vient en déduction de la catégorie vêtements, il ne compte pas comme un revenu.

ÉLISE: Sinon, j'aurais l'impression d'avoir gagné de l'argent en rapportant un manteau.

THOMAS: Excellente stratégie financière, mais malheureusement fausse.

ÉLISE: Et les achats mixtes ? Moi, chez Costco, j'achète de l'épicerie, des trucs pour la maison, parfois un pneu.

THOMAS: Là, on permet de répartir une transaction. Une seule ligne de cent quatre-vingts dollars devient cent vingt en épicerie et soixante en maison. Et la somme doit toujours tomber juste, grâce à la partie double.

ÉLISE: Tout revient à la partie double, en fait.

THOMAS: Je te l'avais dit dans l'épisode trois. C'est la meilleure décision de toute l'architecture.

## Les doublons qui ont échappé à l'import

ÉLISE: Et les vrais doublons ? On en a parlé hier, à l'import.

THOMAS: Hier, c'était le cas simple : tu importes deux fois le même fichier, l'application reconnaît ce qu'elle connaît déjà. Mais il y a des doublons plus vicieux, qui passent ce premier filtre.

ÉLISE: Ah oui ? Lesquels ?

THOMAS: Le restaurant. Tu paies quarante dollars, et la banque affiche d'abord une transaction en attente de quarante dollars. Deux jours plus tard, elle est comptabilisée avec le pourboire : quarante-six dollars.

ÉLISE: Et si j'ai importé entre les deux, j'ai les deux lignes.

THOMAS: Voilà. Même commerçant, dates proches, montants différents. Un filtre strict ne les relie pas. Alors l'application cherche ces paires « en attente, puis comptabilisée », et te propose de remplacer la première par la seconde.

ÉLISE: Et le compte conjoint ? Mon conjoint et moi, on importe chacun nos relevés.

THOMAS: Bon exemple. Si vous importez tous les deux le même compte conjoint, sur deux Mac qu'on synchronise plus tard, il faut reconnaître que c'est le même compte. On en reparlera dans l'épisode sur la synchronisation, mais le principe est là : identifier le compte, pas seulement le fichier.

ÉLISE: Et la règle d'or reste la même qu'hier ?

THOMAS: La même : en cas de doute, on ne supprime rien en silence. On propose, tu confirmes, et c'est annulable.

## Un mois typique

ÉLISE: On fait un exemple concret ? Marie, notre utilisatrice de Montréal, importe son mois de novembre.

THOMAS: Allez. Quatre-vingt-sept transactions, sur trois comptes : compte chèques, carte de crédit, et compte de courtage.

ÉLISE: Première étape ?

THOMAS: Le nettoyage des libellés. Ensuite, les règles : soixante et une transactions classées par ses règles existantes. Loyer, électricité, épicerie chez ses commerces habituels, abonnements.

ÉLISE: Il en reste vingt-six.

THOMAS: Le rapprochement trouve quatre transferts : le paiement de la carte, deux virements vers son C E L I, un dépôt dans son compte de courtage. Et un doublon en attente, au restaurant, avec le pourboire.

ÉLISE: Plus que vingt et un.

THOMAS: Le modèle d'apprentissage en classe dix-sept, avec une bonne confiance. Il en reste quatre, qu'il ne connaît pas assez.

ÉLISE: Et là, l'assistant suggère.

THOMAS: Pour trois d'entre elles, la suggestion est bonne : Marie confirme d'un clic. La dernière, c'est un virement à son frère pour un cadeau commun. Aucune machine ne pouvait le deviner. Elle la classe dans « cadeaux », et c'est fini.

ÉLISE: Combien de temps, tout ça ?

THOMAS: Moins de deux minutes. Et en prime, l'application lui signale un nouvel abonnement mensuel apparu en octobre.

ÉLISE: Sans qu'un seul libellé ne quitte son Mac.

THOMAS: Pas un seul. Et le mois prochain, si elle refait un virement similaire à son frère, l'application proposera « cadeaux ». Elle apprend avec Marie, et uniquement avec Marie.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : une hiérarchie de catégories simple, à deux niveaux, qu'on adapte à sa vie. Avec une catégorie pour le chat si nécessaire.

ÉLISE: Ce chat le mérite. Deux : on nettoie les libellés avant tout, avec des règles et un dictionnaire local de commerçants.

THOMAS: Trois : trois couches de classement. Des règles lisibles, nées de tes corrections. Un petit modèle d'apprentissage, entraîné sur l'appareil, explicable, avec un seuil de confiance. Et un modèle de langage local, qui ne fait que suggérer, et dont la réponse est vérifiée.

ÉLISE: Quatre : les abonnements et dépenses récurrentes sont repérés automatiquement, y compris les annuels qu'on oublie.

THOMAS: Et cinq : on traque le double comptage et les doublons subtils. Transferts, paiements de carte, placements et remboursements ne sont pas des dépenses, et une transaction en attente n'existe qu'une fois.

ÉLISE: Ce qui donne, enfin, des chiffres justes.

THOMAS: Ce qui tombe bien, parce que demain, on va les afficher.

ÉLISE: Demain, dans l'épisode six, on construit le tableau de bord de valeur nette, en s'inspirant de ce que Kubera et Finary font de mieux. Comment montrer tout son patrimoine en un coup d'œil, sans noyer l'utilisateur dans les graphiques.

THOMAS: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

ÉLISE: À demain !
