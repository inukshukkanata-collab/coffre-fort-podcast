# Coffre-Fort — Épisode 16 : La fiscalité canadienne, comptes enregistrés et prix de base rajusté

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 20 minutes.*

---

## Ouverture

THOMAS: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui garde toutes vos données sur votre Mac. Je suis Thomas.

ÉLISE: Et moi, Élise. Hier, on a parlé des cours de marché sans fuite de données. Le mode hors ligne, les prix tirés des relevés, et ce module optionnel qui demande à la foule plutôt que pour soi.

THOMAS: Et aujourd'hui, comme promis, on attaque un gros morceau.

ÉLISE: Épisode seize : la fiscalité canadienne. C E L I, R E E R, CELIAPP, R E E E, les gains en capital, et le prix de base rajusté.

THOMAS: J'avoue, j'ai un peu le trac. Une seule erreur ici peut coûter cher.

ÉLISE: Alors posons le cadre tout de suite. On ne fait pas de conseil fiscal personnalisé. On explique les règles générales, et surtout comment une application peut les suivre pour toi, proprement.

THOMAS: Exactement. Et pour les cas particuliers, il y a ton comptable, ou l'Agence du revenu.

ÉLISE: Mais attends, avant d'aller plus loin. Pourquoi une application de patrimoine devrait se mêler de fiscalité ? Kubera, par exemple, ne s'en occupe presque pas.

THOMAS: Parce qu'au Canada, la fiscalité change la valeur réelle de ce que tu possèdes. Cent mille dollars dans un C E L I et cent mille dollars dans un R E E R, ce n'est pas la même richesse.

ÉLISE: Ah oui ?

THOMAS: Oui. Le R E E R, tu paieras de l'impôt en le retirant. Le C E L I, non. Donc une valeur nette qui les additionne sans nuance, elle te raconte une petite histoire.

ÉLISE: D'accord, ça me convainc. On commence par où ?

THOMAS: Par les enveloppes. Parce que tout part de là.

## Les comptes enregistrés, des enveloppes avec des règles

ÉLISE: Alors, rappelle-moi le modèle de données. On en a parlé à l'épisode trois.

THOMAS: Chaque compte a un type fiscal. Compte non enregistré, C E L I, R E E R, CELIAPP, R E E E, et quelques autres comme le F E R R à la retraite. Ce type, c'est une simple étiquette dans la base. Mais toute la logique fiscale s'y accroche.

ÉLISE: Et chaque type a ses propres règles.

THOMAS: Voilà. Tu peux voir chaque enveloppe comme une boîte avec trois questions. Combien j'ai le droit d'y mettre ? Est-ce que ce que j'y mets me donne une déduction ? Et est-ce que ce que j'en retire est imposé ?

ÉLISE: Bon, alors faisons le tour. Le C E L I ?

THOMAS: Pas de déduction quand tu cotises. Les revenus et les gains à l'intérieur ne sont pas imposés. Et les retraits sont libres d'impôt.

ÉLISE: Le R E E R ?

THOMAS: L'inverse, en gros. Tu déduis ta cotisation de ton revenu, ça baisse ton impôt maintenant. Ça fructifie à l'abri. Et tu paies l'impôt plus tard, au retrait.

ÉLISE: Et le CELIAPP, c'est le petit nouveau.

THOMAS: Le compte d'épargne libre d'impôt pour l'achat d'une première propriété. Et lui, il cumule le meilleur des deux. Déductible comme un R E E R, et retrait libre d'impôt comme un C E L I, à condition que ce soit pour acheter ta première maison.

ÉLISE: Sérieusement ? Les deux avantages à la fois ?

THOMAS: Oui, c'est pour ça qu'il est si populaire. Mais il a des limites strictes, on y revient.

ÉLISE: Et le R E E E, pour les études des enfants.

THOMAS: Là, la vedette, ce n'est pas la déduction, il n'y en a pas. C'est la subvention du gouvernement qui s'ajoute à tes cotisations.

ÉLISE: D'accord. Et pour l'application, concrètement, ça change quoi ?

THOMAS: Trois choses. D'abord, chaque transaction sur un compte enregistré est lue avec ses règles. Un dépôt dans un C E L I, c'est une cotisation qui consomme des droits. Un retrait, ça en redonne, mais plus tard.

ÉLISE: Ensuite ?

THOMAS: Ensuite, l'application tient un registre des droits de cotisation, enveloppe par enveloppe. Et enfin, elle peut afficher une valeur nette après impôt estimée, en plus de la valeur brute.

ÉLISE: Hmm. Une valeur après impôt, c'est forcément une hypothèse. Tu ne connais pas le taux auquel tu retireras ton R E E R dans vingt ans.

THOMAS: Tu as raison, et c'est pour ça que ce n'est jamais le chiffre principal. C'est une deuxième ligne, avec un taux d'imposition estimé que tu choisis toi-même, et affiché à côté du chiffre.

ÉLISE: Ça me va. Pas de chiffre magique.

## Les droits de cotisation, un registre tenu à la main

ÉLISE: Alors parlons des droits. Parce que c'est là que les gens se trompent le plus.

THOMAS: Commençons par le C E L I. Chaque année, un plafond s'ajoute à tes droits. Pour deux mille vingt-six, c'est sept mille dollars, comme l'an dernier.

ÉLISE: Et si on n'utilise pas tout ?

THOMAS: Les droits inutilisés se reportent, indéfiniment. Quelqu'un qui avait dix-huit ans en deux mille neuf, à la création du C E L I, et qui n'a jamais cotisé, a cent neuf mille dollars de droits cette année.

ÉLISE: Wow. D'accord.

THOMAS: Et maintenant le piège classique. Tu retires cinq mille dollars de ton C E L I en mars. Tu récupères ces droits quand ?

ÉLISE: Euh… tout de suite ?

THOMAS: Non. Le premier janvier de l'année suivante.

ÉLISE: Ah, voilà le piège.

THOMAS: Exactement. Si tu remets les cinq mille dollars en juin, et que tu avais déjà tout utilisé, tu es en cotisation excédentaire. Et l'excédent est imposé à un pour cent par mois, tant qu'il reste là.

ÉLISE: Un pour cent par mois, ça fait douze pour cent par an. C'est énorme.

THOMAS: C'est fait pour faire mal. Et c'est exactement le genre d'erreur qu'un logiciel peut éviter, parce qu'il voit toutes tes transactions.

ÉLISE: Mais attends. Il ne voit que les transactions que tu as importées. Si tu as un vieux C E L I dans une autre banque, que tu as oublié de déclarer à l'application…

THOMAS: Très bonne objection. C'est pour ça qu'on ne calcule jamais les droits à partir de zéro. On part d'un point d'ancrage officiel.

ÉLISE: Lequel ?

THOMAS: Ton avis de cotisation, celui que l'Agence du revenu t'envoie après ta déclaration. Il indique tes droits de cotisation au R E E R pour l'année suivante. Et dans ton dossier en ligne, tu trouves aussi tes droits au C E L I au premier janvier.

ÉLISE: Et l'application se connecte à ton dossier de l'Agence du revenu ?

THOMAS: Jamais. Aucune connexion, c'est notre règle. Tu saisis le chiffre, ou tu glisses le P D F de ton avis dans l'application, et la reconnaissance de texte locale, celle de l'épisode quatre, en extrait le montant. Tu confirmes d'un clic.

ÉLISE: D'accord. Donc l'ancrage officiel, plus les mouvements de l'année.

THOMAS: Voilà. Droits au premier janvier, moins les cotisations de l'année, et on garde à part les retraits, qui ne reviendront que l'an prochain. Et l'application affiche les trois chiffres, pour que tu puisses refaire le calcul de tête.

ÉLISE: Et le R E E R, c'est pareil ?

THOMAS: Le principe, oui, mais le calcul des nouveaux droits est différent. C'est dix-huit pour cent de ton revenu gagné de l'année précédente, jusqu'à un plafond. Pour deux mille vingt-six, ce plafond est de trente-trois mille huit cent dix dollars.

ÉLISE: Et si tu as un régime de retraite au travail ?

THOMAS: Alors il y a un facteur d'équivalence qui réduit tes droits. Et franchement, c'est là qu'on arrête de jouer au comptable : on ne recalcule pas ça. On prend le chiffre de ton avis de cotisation, point.

ÉLISE: J'aime bien cette humilité.

THOMAS: C'est une règle d'architecture. Quand une source officielle existe, elle prime sur notre calcul. Notre calcul sert à vérifier, pas à remplacer.

ÉLISE: Et pour le R E E R, il y a aussi une tolérance, non ?

THOMAS: Oui. Tu peux dépasser de deux mille dollars sans pénalité, sur l'ensemble de ta vie. Au-delà, c'est encore un pour cent par mois.

ÉLISE: Et la date limite ? C'est toujours un peu flou pour les gens.

THOMAS: Les cotisations faites dans les soixante premiers jours de l'année peuvent être déduites pour l'année précédente. L'application place donc chaque cotisation dans la bonne année fiscale, et elle te demande à laquelle tu l'attribues quand c'est ambigu.

## CELIAPP et R E E E, les comptes à objectif

ÉLISE: Bon, le CELIAPP. Tu disais qu'il a des limites strictes.

THOMAS: Huit mille dollars par année, et quarante mille dollars au total, sur toute la vie. Et tu peux reporter les droits inutilisés, mais seulement jusqu'à huit mille dollars. Donc au maximum seize mille dollars une même année.

ÉLISE: D'accord. Et il y a une durée ?

THOMAS: Oui, le compte peut rester ouvert au plus quinze ans. Ou jusqu'à la fin de l'année de tes soixante et onze ans. Après, l'argent doit sortir, être transféré dans un R E E R, ou servir à l'achat.

ÉLISE: Donc l'application doit surveiller une échéance.

THOMAS: Exactement. Et c'est un bon exemple de règle simple et utile pour le moteur de recommandation. « Ton CELIAPP a été ouvert il y a treize ans. Il te reste deux ans pour l'utiliser ou le transférer. »

ÉLISE: Ça, c'est le genre de rappel qu'on oublie dans un tiroir.

THOMAS: Et autre subtilité : contrairement au C E L I, un retrait non admissible du CELIAPP ne te redonne pas de droits. Les quarante mille dollars, c'est un plafond de cotisations, pas un solde.

ÉLISE: Hmm, attends, je reformule pour être sûre. Si je cotise huit mille et que je les retire sans acheter de maison, je paie de l'impôt sur le retrait, et mes droits sont quand même consommés.

THOMAS: C'est ça. Tu as bien résumé.

ÉLISE: Et le R E E E ?

THOMAS: Là, c'est la subvention qui compte. Le gouvernement fédéral ajoute vingt pour cent sur les deux mille cinq cents premiers dollars cotisés chaque année pour un enfant. Donc cinq cents dollars par an.

ÉLISE: Et ça s'arrête quand ?

THOMAS: Le plafond à vie de cette subvention de base est de sept mille deux cents dollars par enfant. Et au Québec, il y a en plus un incitatif provincial, dix pour cent sur les mêmes deux mille cinq cents dollars, donc deux cent cinquante dollars par an de plus.

ÉLISE: Et le plafond de cotisation ?

THOMAS: Cinquante mille dollars à vie par bénéficiaire. Pas de plafond annuel.

ÉLISE: Donc l'application peut te dire : cette année, tu as cotisé mille huit cents dollars pour ta fille, il te manque sept cents dollars pour toucher toute la subvention.

THOMAS: Exactement. Et c'est encore une fois un constat, pas un ordre. Peut-être que tu n'as pas les moyens cette année, et c'est très bien.

ÉLISE: Et pour les années manquées ? Je crois qu'on peut rattraper.

THOMAS: Oui, en partie, mais les règles de rattrapage sont plus fines, avec un maximum de subvention par année. Pour ça, l'application dit honnêtement : « Années non cotisées détectées, vérifie le montant de rattrapage auprès de ton fournisseur. » Elle ne fait pas semblant de tout savoir.

ÉLISE: Bon. Je commence à voir un motif. Pour chaque règle, soit l'application la connaît parfaitement, soit elle te renvoie vers la source.

THOMAS: C'est exactement le motif. Pas de zone grise maquillée en certitude.

## Le prix de base rajusté, le vrai casse-tête

ÉLISE: On arrive au morceau que j'attendais. Le prix de base rajusté. Moi, la première fois que j'ai vendu un F N B acheté en plusieurs fois, j'ai passé une soirée entière sur un tableur.

THOMAS: Tu n'es pas la seule. Alors on reprend depuis le début. Quand tu vends un placement dans un compte non enregistré, tu réalises un gain ou une perte en capital. Le gain, c'est le produit de la vente, moins ton coût.

ÉLISE: Et ce coût, c'est le prix de base rajusté.

THOMAS: Voilà. Et au Canada, pour des titres identiques, on utilise le coût moyen. Pas le premier entré, premier sorti comme dans d'autres pays. Le coût moyen de toutes tes parts du même titre, dans tous tes comptes non enregistrés.

ÉLISE: Attends, attends. Dans tous tes comptes ?

THOMAS: Oui. Si tu as le même F N B chez deux courtiers différents, en non enregistré, c'est un seul prix de base moyen. Et aucun des deux courtiers ne le sait.

ÉLISE: Ah, c'est pour ça que les relevés des courtiers sont parfois faux.

THOMAS: Entre autres raisons. Et c'est un argument fort pour une application qui voit tout, localement. Elle est la seule à pouvoir faire le bon calcul.

ÉLISE: D'accord, fais-moi un exemple. Avec des vrais chiffres.

THOMAS: Prends un truc tout bête. Tu achètes cent parts à vingt dollars, avec dix dollars de courtage. Ton coût total, c'est deux mille dix dollars.

ÉLISE: Le courtage s'ajoute au coût, donc.

THOMAS: Oui, les frais d'achat font partie du prix de base. Ensuite, quelques mois plus tard, tu achètes cinquante parts à vingt-six dollars, encore dix dollars de courtage. Ça fait mille trois cent dix dollars.

ÉLISE: Donc au total…

THOMAS: Cent cinquante parts, pour trois mille trois cent vingt dollars. Prix de base moyen : environ vingt-deux dollars et treize cents par part.

ÉLISE: Et maintenant je vends.

THOMAS: Tu vends soixante parts à trente dollars, avec dix dollars de frais. Produit net : mille sept cent quatre-vingt-dix dollars. Le coût de ces soixante parts, au prix moyen, c'est environ mille trois cent vingt-huit dollars.

ÉLISE: Donc un gain d'à peu près quatre cent soixante-deux dollars.

THOMAS: Exactement. Et ce qui est important, c'est la suite : les quatre-vingt-dix parts qui restent gardent le même prix moyen, vingt-deux dollars et treize cents. Une vente ne change pas le prix moyen par part. Seuls les achats le changent.

ÉLISE: Bon, jusque-là, un tableur s'en sort. Où est le vrai casse-tête ?

THOMAS: Dans les événements invisibles. Le premier, ce sont les remboursements de capital. Certains F N B te versent une partie de ton propre argent, et ce montant réduit ton prix de base.

ÉLISE: Et le deuxième ?

THOMAS: Les distributions de gains en capital réinvesties. Le fonds réalise des gains en fin d'année, il te les attribue, tu paies l'impôt dessus, mais tu ne vois jamais l'argent : il est réinvesti, souvent sans nouvelles parts.

ÉLISE: Ah, les fameuses distributions fantômes.

THOMAS: Voilà. Et si tu oublies de les ajouter à ton prix de base, tu paieras l'impôt deux fois sur le même gain. Une fois l'année de la distribution, et une deuxième fois à la vente.

ÉLISE: Sérieusement ? Et ces montants, on les trouve où ?

THOMAS: Le gestionnaire du fonds les publie chaque année, après la fin de l'année fiscale. Et c'est là qu'on retrouve notre principe de l'épisode d'hier : l'application ne va pas les chercher toute seule sur Internet. Tu importes le fichier, ou tu saisis les montants depuis ton feuillet fiscal, et l'application les applique.

ÉLISE: Et elle peut au moins te prévenir qu'il en manque ?

THOMAS: Oui, et c'est là qu'elle est utile. « Tu détiens ce F N B depuis trois ans. Aucun ajustement de fin d'année n'a été enregistré. Il en existe peut-être. » C'est un rappel, avec la liste des titres concernés.

ÉLISE: Et techniquement, comment on stocke tout ça ?

THOMAS: Dans le modèle de l'épisode trois, chaque événement est une ligne du journal : achat, vente, remboursement de capital, distribution réinvestie, fractionnement d'actions. Et le prix de base n'est jamais stocké comme un chiffre figé. Il est recalculé à partir du journal, dans l'ordre chronologique.

ÉLISE: Pourquoi pas stocké ?

THOMAS: Parce que si tu corriges une transaction de deux mille vingt-deux, tout ce qui suit doit être recalculé. Un chiffre stocké, c'est un chiffre qui finit par mentir. Et tu peux cliquer sur le prix de base pour voir chaque ligne qui l'a fait bouger.

ÉLISE: Comme une facture détaillée.

THOMAS: Exactement. Ton comptable doit pouvoir le refaire à la main.

## Gains en capital et perte apparente

ÉLISE: Bon, j'ai mon gain. Combien d'impôt je paie dessus ?

THOMAS: Au Canada, seule la moitié du gain en capital est ajoutée à ton revenu imposable. Sur nos quatre cent soixante-deux dollars, c'est deux cent trente et un dollars qui sont imposés, à ton taux marginal.

ÉLISE: Il n'y avait pas eu un projet pour augmenter ça ?

THOMAS: Oui, un projet de hausse à deux tiers pour les gros gains avait été annoncé en deux mille vingt-quatre. Puis il a été abandonné en deux mille vingt-cinq. Donc le taux d'inclusion reste de la moitié.

ÉLISE: Et ça montre bien un truc pour l'architecture.

THOMAS: Lequel ?

ÉLISE: Les règles fiscales changent. Si le taux est écrit en dur au milieu du code, le jour où il change, tu es coincé.

THOMAS: Tout à fait d'accord. Les paramètres fiscaux vivent dans un fichier de règles daté, séparé du code. Le taux d'inclusion, les plafonds, les pourcentages de subvention, chacun avec son année de validité et sa source.

ÉLISE: Et ce fichier, il est mis à jour comment, sans connexion ?

THOMAS: Avec chaque mise à jour de l'application, signée, comme n'importe quel autre fichier. Et tu peux l'ouvrir, le lire, le comparer avec le site de l'Agence du revenu. C'est un fichier texte, pas une boîte noire.

ÉLISE: D'accord. Et les pertes ?

THOMAS: Une perte en capital réduit tes gains de l'année. Et si tu en as plus que de gains, tu peux la reporter sur les trois années précédentes, ou indéfiniment dans le futur.

ÉLISE: Alors là, il y a un piège, je le sens.

THOMAS: Tu le sens bien. La perte apparente. Tu vends à perte, et tu rachètes le même titre dans les trente jours avant ou après la vente. Et tu le détiens encore à la fin de cette période.

ÉLISE: Et alors ?

THOMAS: Alors ta perte est refusée. Pas perdue, attention : elle s'ajoute au prix de base des nouvelles parts. Tu la récupéreras plus tard, à la vente finale.

ÉLISE: Hmm. Donc ce n'est pas si grave.

THOMAS: Pas dans ce cas-là. Mais voilà le vrai piège : la règle s'applique aussi si c'est ton conjoint qui rachète. Ou si c'est toi, mais dans ton C E L I ou ton R E E R.

ÉLISE: Ah. Et dans le C E L I…

THOMAS: Dans le C E L I ou le R E E R, la perte refusée ne peut s'ajouter à rien d'imposable. Elle disparaît pour de bon.

ÉLISE: Ça, c'est vicieux. Tu vends à perte dans ton compte non enregistré, et ton prélèvement automatique rachète le même F N B dans ton C E L I la semaine suivante.

THOMAS: Exactement le scénario. Et sans t'en rendre compte. Un logiciel qui voit tous tes comptes peut le détecter à coup sûr. Il regarde la fenêtre de soixante et un jours autour de chaque vente à perte, dans tous les comptes du ménage.

ÉLISE: Et même avant la vente, non ?

THOMAS: Oui, et c'est le plus utile. Tu prépares une vente à perte, l'application te dit : « Attention, un achat du même titre a eu lieu dans ton C E L I il y a douze jours. Cette perte serait refusée. »

THOMAS: Et petite nuance : « même titre » veut dire titre identique. Deux F N B qui suivent le même indice chez deux fournisseurs différents, c'est une zone grise, et l'application le dit comme ça. Elle signale, elle ne tranche pas.

## Le moteur de recommandation fiscal

ÉLISE: Bon, on a tous les morceaux. Comment le moteur de recommandation s'en sert ?

THOMAS: Avec des règles déterministes d'abord. On en reparlera en détail à l'épisode vingt-cinq. Mais en fiscalité, presque tout peut être une règle claire. Droits de C E L I disponibles, subvention du R E E E non captée, échéance du CELIAPP, risque de perte apparente, distribution fantôme manquante.

ÉLISE: Et l'IA locale, là-dedans ?

THOMAS: Elle explique. Elle ne calcule pas. Tu lui demandes « pourquoi mon prix de base a baissé cette année ? », et elle te répond avec les lignes du journal : « Parce que ton F N B t'a versé un remboursement de capital de trente-quatre dollars en décembre. »

ÉLISE: Et si elle se trompe ?

THOMAS: Chaque chiffre qu'elle cite vient du moteur de calcul, jamais de son imagination. C'est la règle qu'on a posée à l'épisode quatorze et qu'on détaillera à l'épisode vingt-huit.

ÉLISE: Je voudrais pousser un peu plus loin. Il y a des choix vraiment stratégiques. Par exemple, est-ce que je cotise au C E L I ou au R E E R cette année ? Est-ce que l'application te le dit ?

THOMAS: Là, je suis prudent. Elle ne te dit pas quoi faire. Mais elle peut te montrer les deux scénarios, côte à côte, avec tes hypothèses.

ÉLISE: Lesquelles ?

THOMAS: Ton taux marginal aujourd'hui, ton taux probable au retrait, ton horizon. En gros, si tu penses être dans une tranche plus basse à la retraite, le R E E R a souvent l'avantage. Si c'est l'inverse, ou si tu as besoin de souplesse, le C E L I.

ÉLISE: Et la décision reste à toi.

THOMAS: Toujours. Et l'application affiche les hypothèses en gros, juste au-dessus du résultat. Si tu changes le taux au retrait, tu vois la conclusion basculer. C'est plus honnête qu'une flèche verte qui dit « fais ça ».

ÉLISE: Une dernière question qui va intéresser nos auditeurs québécois. Le Québec a sa propre déclaration de revenus.

THOMAS: Oui, et c'est une vraie différence avec le reste du Canada. Pour les comptes enregistrés, les plafonds sont les mêmes. Mais il y a des crédits propres au Québec, comme l'incitatif du R E E E dont on parlait.

ÉLISE: Donc le fichier de règles a une couche par province ?

THOMAS: Exactement. Fédéral d'abord, puis une couche provinciale. Et on commence par le Québec et l'Ontario, en le disant clairement, plutôt que de prétendre couvrir tout le pays à moitié.

## Conclusion

THOMAS: On résume ?

ÉLISE: Vas-y.

THOMAS: Un : chaque compte a un type fiscal, et ce type porte trois questions. Combien je peux y mettre, est-ce déductible, et est-ce imposé au retrait. L'application affiche aussi une valeur nette après impôt estimée, avec des hypothèses visibles.

ÉLISE: Deux : les droits de cotisation partent d'un ancrage officiel, ton avis de cotisation, saisi ou lu localement dans un P D F. Et l'application suit les pièges, comme les retraits du C E L I qui ne reviennent que le premier janvier suivant.

THOMAS: Trois : le CELIAPP et le R E E E sont des comptes à objectif. On surveille les échéances, les plafonds à vie, et la subvention que tu laisses sur la table.

ÉLISE: Quatre : le prix de base rajusté se calcule au coût moyen, sur tous tes comptes non enregistrés, en recalculant à partir du journal. Sans oublier les remboursements de capital et les distributions fantômes.

THOMAS: Cinq : la moitié du gain en capital est imposable, et la règle de la perte apparente se surveille sur tous les comptes du ménage, C E L I et R E E R compris.

ÉLISE: Et six : les paramètres fiscaux vivent dans un fichier de règles daté et lisible. Le moteur signale, l'IA explique, et toi, tu décides.

THOMAS: Et le message à retenir : en fiscalité, un bon logiciel ne remplace pas ton comptable. Il lui apporte un dossier propre.

ÉLISE: Joli. Et demain ?

THOMAS: Demain, épisode dix-sept, on traverse l'Atlantique. La fiscalité française pour les expatriés et les comptes transfrontaliers. Le P E A, l'assurance-vie, et ce qu'il faut déclarer des deux côtés.

ÉLISE: Ah, ça va parler à beaucoup de monde, ici. Merci de nous avoir écoutés.

THOMAS: À demain, dans Coffre-Fort.

ÉLISE: À demain !
