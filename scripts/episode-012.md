# Coffre-Fort — Épisode 12 : Analyser son portefeuille, allocation, géographie, secteurs et transparence des FNB

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 20 minutes.*

---

## Ouverture

THOMAS: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Thomas.

ÉLISE: Et moi, Élise. Hier, on a parlé budget : les catégories, les enveloppes, les provisions pour les dépenses irrégulières, et le fameux taux d'épargne.

THOMAS: Et aujourd'hui, on change complètement de pièce dans la maison. On quitte la cuisine, si tu veux, et on monte au grenier, là où dorment les placements.

ÉLISE: Le grenier ? C'est un peu poussiéreux comme image, non ?

THOMAS: Justement. Beaucoup de gens ont des placements qu'ils n'ont pas regardés de près depuis des années. Ils savent combien ça vaut, à peu près. Mais ils ne savent pas vraiment ce qu'il y a dedans.

ÉLISE: D'accord, je plaide coupable. J'ai un compte avec trois F N B, et si tu me demandais quelle part de mon argent est placée au Japon, je serais incapable de te répondre.

THOMAS: Et c'est exactement le sujet de l'épisode douze : analyser son portefeuille. L'allocation entre les grandes classes d'actifs, l'exposition géographique, l'exposition sectorielle, et surtout, comment regarder à l'intérieur des F N B.

ÉLISE: Et pour s'inspirer, on regarde qui, cette fois ?

THOMAS: Plusieurs applications font ce travail chacune à leur façon. Sharesight a un rapport de diversification. Finary et getquin montrent la répartition par pays et par secteur, y compris à l'intérieur des fonds. Et Portfolio Performance, le logiciel libre, a un système de classifications très souple, avec une vue de rééquilibrage.

ÉLISE: Mais la plupart de ces applications vont chercher les compositions des fonds sur Internet, j'imagine.

THOMAS: Oui, et c'est tout le défi pour nous. On veut la même profondeur d'analyse, sans qu'aucune donnée ne sorte du Mac. On va voir que c'est possible.

## L'allocation par classe d'actifs

ÉLISE: Alors, on commence par quoi ? Le plus simple ?

THOMAS: Le plus simple, et honnêtement le plus important : l'allocation par classe d'actifs. Combien en actions, combien en obligations, combien en liquidités, combien en immobilier, et éventuellement le reste.

ÉLISE: Pourquoi le plus important ?

THOMAS: Parce que c'est ce qui détermine en grande partie comment ton portefeuille va se comporter. Un portefeuille à quatre-vingt-dix pour cent en actions et un portefeuille à quarante pour cent en actions ne vivent pas du tout la même année quand la bourse chute.

ÉLISE: Oui, ça, c'est intuitif. Mais concrètement, l'application le calcule comment ? Elle sait toute seule qu'un titre est une action ou une obligation ?

THOMAS: En partie. Rappelle-toi l'épisode trois, sur le modèle de données. Chaque actif a un type. Une action, c'est une action. Un compte d'épargne, ce sont des liquidités. Une maison, c'est de l'immobilier.

ÉLISE: Et un F N B équilibré, qui contient à la fois des actions et des obligations ?

THOMAS: Ah, voilà la vraie question. Pour lui, on ne peut pas mettre une seule étiquette. Il faut pouvoir dire : ce fonds, c'est soixante pour cent d'actions et quarante pour cent d'obligations.

ÉLISE: Donc une classification partielle.

THOMAS: Exactement. C'est une idée qu'on emprunte directement à Portfolio Performance. Un actif peut être réparti entre plusieurs catégories, avec des poids qui font cent pour cent au total.

ÉLISE: Et si je n'ai pas classé un actif ?

THOMAS: Alors il apparaît dans une case « non classé », bien visible. On ne devine pas à ta place, et surtout, on ne le cache pas. Un graphique qui fait semblant d'être complet, c'est pire qu'un graphique honnête avec une part grise.

ÉLISE: J'aime bien cette idée de la part grise. Ça te rappelle que tu as du travail. Et la maison ? Tu la mets dans l'allocation ?

THOMAS: Hmm, là, il y a un vrai choix. Coffre-Fort propose deux vues. La vue du portefeuille investi, sans la résidence principale, et la vue du patrimoine complet, avec elle.

ÉLISE: Pourquoi deux ?

THOMAS: Parce que si ta maison vaut six cent mille dollars et ton portefeuille cent mille, la vue complète te dira que tu es à quatre-vingt-cinq pour cent en immobilier. C'est vrai, mais ça ne t'aide pas beaucoup à décider quoi faire de ton compte de courtage.

ÉLISE: D'accord. Les deux vérités sont utiles, mais pas pour la même question.

## L'allocation cible et le rééquilibrage

ÉLISE: Bon, je connais ma répartition actuelle. Et maintenant ?

THOMAS: Maintenant, la question devient : est-ce que c'est celle que tu voulais ?

ÉLISE: Ah. Il faudrait que je sache ce que je voulais.

THOMAS: Voilà. C'est l'allocation cible. Tu dis à l'application, par exemple : je vise soixante-dix pour cent d'actions, vingt-cinq pour cent d'obligations et cinq pour cent de liquidités. C'est toi qui la fixes, pas l'application.

ÉLISE: Pourquoi pas l'application ? Elle pourrait proposer quelque chose.

THOMAS: Parce que ça dépend de ton horizon, de ta tolérance au risque, de ta situation. Ce serait du conseil personnalisé, et on a dit dès le premier épisode qu'on n'en faisait pas. L'application peut te montrer des exemples de répartitions courantes, mais la décision t'appartient.

ÉLISE: D'accord. Donc je fixe ma cible. Et l'application compare.

THOMAS: Elle compare et elle affiche l'écart. Par exemple : actions, cible soixante-dix, réel soixante-dix-huit, écart de plus huit points.

ÉLISE: Et là, elle me dit de vendre ?

THOMAS: Non, elle te dit qu'il y a un écart. Et elle peut calculer ce qu'il faudrait faire pour revenir à la cible, si tu le souhaites. C'est la vue de rééquilibrage, qu'on retrouve dans Portfolio Performance.

ÉLISE: Mais attends, attends. Huit points d'écart, c'est beaucoup ou pas ?

THOMAS: Bonne question. Il n'y a pas de seuil magique. Une approche répandue, c'est de définir des bandes de tolérance. Par exemple, on ne s'inquiète pas tant que l'écart reste sous cinq points.

ÉLISE: Cinq points pour tout le monde ?

THOMAS: Pas forcément. Pour une petite catégorie, cinq points, c'est énorme. Si tu vises cinq pour cent de liquidités, un écart de cinq points, c'est soit zéro, soit le double. Alors on peut aussi utiliser une bande relative, par exemple vingt-cinq pour cent de la cible.

ÉLISE: Donc pour mes cinq pour cent de liquidités, la bande serait d'un point et quart.

THOMAS: Exactement. Et l'application te laisse choisir la règle. Elle t'explique simplement ce que chacune implique.

ÉLISE: Et il y a une façon intelligente de rééquilibrer ? Parce que vendre, ça peut coûter de l'impôt.

THOMAS: Oui, et c'est là qu'on peut être utile. La première idée, c'est de rééquilibrer avec l'argent neuf. Tu as cinq cents dollars à investir ce mois-ci ? L'application peut te montrer dans quelle catégorie ils réduiraient le plus l'écart.

ÉLISE: Sans rien vendre.

THOMAS: Sans rien vendre. Et quand une vente est vraiment nécessaire, elle peut signaler que tel compte est un C E L I ou un R E E R, où une vente n'a pas de conséquence fiscale immédiate, alors que tel autre est un compte non enregistré. On reviendra sur la fiscalité en détail dans l'épisode seize.

ÉLISE: Je note. Mais encore une fois, l'application ne passe aucun ordre.

THOMAS: Jamais. Elle n'a d'ailleurs aucune connexion à ton courtier. Elle te donne une liste de calculs, tu décides, et c'est toi qui passes l'ordre chez ton courtier. Ensuite, tu importes ton relevé, comme on l'a vu dans l'épisode quatre.

## L'exposition géographique

ÉLISE: Bon. On passe à ma question du début ? Combien de mon argent est au Japon ?

THOMAS: Allons-y. Et là, ça devient plus subtil qu'on ne le pense. Parce que « où est une entreprise », ça peut vouloir dire trois choses différentes.

ÉLISE: Trois ? Vas-y.

THOMAS: Un : où l'action est cotée. Deux : où l'entreprise a son siège social. Et trois : où elle réalise son chiffre d'affaires.

ÉLISE: Hmm. Donne-moi un exemple.

THOMAS: Prends un grand fabricant de boissons gazeuses américain. Siège aux États-Unis, action cotée à New York. Mais une grande partie de ses ventes se fait hors des États-Unis.

ÉLISE: Donc selon le critère, il est très américain ou à moitié international.

THOMAS: Voilà. Et les fournisseurs de F N B, presque tous, classent par pays du siège ou de la cotation principale. C'est la convention la plus courante, et c'est celle que Coffre-Fort utilise par défaut.

ÉLISE: Mais c'est la meilleure ?

THOMAS: Je ne suis pas sûr qu'il y en ait une meilleure. Elle a le mérite d'être simple et disponible. Le chiffre d'affaires par pays, c'est plus parlant économiquement, mais ces données sont difficiles à obtenir et elles changent chaque année. Alors on reste honnête : on affiche la convention utilisée, juste sous le graphique.

ÉLISE: D'accord. Et comment on présente ça ? Une carte du monde ?

THOMAS: Une carte, c'est joli, mais ça trompe souvent. Les grands pays avec peu d'investissements prennent beaucoup de place. Alors on préfère des barres horizontales par région, puis par pays si on clique. Amérique du Nord, Europe, Asie-Pacifique développée, marchés émergents.

ÉLISE: Et il y a un point sur lequel l'application peut vraiment m'aider ?

THOMAS: Oui : le biais domestique. Les investisseurs de presque tous les pays ont tendance à surpondérer leur propre pays. Au Canada, c'est très marqué.

ÉLISE: Ah oui ? À quel point ?

THOMAS: Le Canada représente autour de trois pour cent de la capitalisation boursière mondiale. Et pourtant, beaucoup de portefeuilles canadiens ont un tiers, voire plus, en actions canadiennes.

ÉLISE: Sérieusement ? Dix fois plus que son poids ?

THOMAS: Ça arrive. Et attention, ce n'est pas forcément une erreur. Il y a des raisons valables : pas de risque de change, le crédit d'impôt pour dividendes, le fait de dépenser en dollars canadiens. Mais c'est mieux de le savoir.

ÉLISE: Donc l'application me montre mon poids au Canada à côté du poids du Canada dans le monde.

THOMAS: Exactement, comme point de repère. Pas comme objectif. On affiche une référence mondiale, que tu peux d'ailleurs saisir ou mettre à jour toi-même à partir de la fiche d'un fonds indiciel mondial. Encore une fois, sans connexion.

ÉLISE: Et c'est différent de l'exposition aux devises dont on a parlé dans l'épisode neuf ?

THOMAS: Oui, et c'est un piège classique. Un F N B coté à Toronto, en dollars canadiens, peut contenir des actions américaines. Ta devise de cotation est canadienne, ton exposition géographique est américaine. Et s'il est couvert contre le risque de change, ton exposition aux devises redevient en partie canadienne.

ÉLISE: Trois couches. Le pays de cotation du fonds, le pays des entreprises, la devise réelle.

THOMAS: Et l'application garde les trois bien séparées. Elle ne les mélange jamais dans un même graphique.

## L'exposition sectorielle

ÉLISE: Bon, après les pays, les secteurs. Là, j'imagine que c'est plus simple ?

THOMAS: Un peu plus, parce qu'il existe une classification standard très utilisée : la norme G I C S, créée par M S C I et S and P. Elle découpe l'économie en onze secteurs.

ÉLISE: Onze. Lesquels ?

THOMAS: Je ne vais pas tous les réciter, mais on y trouve les technologies de l'information, la santé, la finance, l'énergie, les services publics, l'industrie, les matériaux, l'immobilier, les services de communication, et la consommation, divisée en deux : discrétionnaire et de base.

ÉLISE: Ça fait onze ?

THOMAS: Euh… oui, je crois que le compte est bon. Tu vérifieras sur tes doigts.

ÉLISE: C'est fait, ça marche. Mais pourquoi c'est utile, de savoir ça ?

THOMAS: Parce que deux portefeuilles qui ont l'air diversifiés peuvent en fait être concentrés dans le même secteur. Au Canada, par exemple, l'indice principal est historiquement très chargé en finance et en énergie. Les grandes banques, les pétrolières, les pipelines.

ÉLISE: Et aux États-Unis, c'est la technologie.

THOMAS: Ces dernières années, très nettement. Donc quelqu'un qui a un fonds canadien et un fonds américain se croit diversifié, et c'est vrai en partie, mais il a deux gros paris sectoriels très différents.

ÉLISE: D'accord. Et là, l'application fait quoi ?

THOMAS: Elle montre la répartition par secteur, en barres, avec une petite référence à côté, encore une fois : le poids de chaque secteur dans un indice mondial. Et elle permet de passer de la vue « secteurs » à la vue « titres » d'un clic. Tu vois quels titres pèsent le plus dans ta technologie, par exemple.

ÉLISE: Et si je ne suis pas d'accord avec la classification ? Je ne sais pas, une entreprise que je considère comme industrielle et que la norme met ailleurs ?

THOMAS: Tu peux la reclasser, pour ton analyse à toi. Comme dans Portfolio Performance, les classifications sont modifiables. Tu peux même créer les tiennes. Par exemple, une classification « thèmes », avec « transition énergétique » ou « dividendes », ou une classification par niveau de risque.

ÉLISE: Ah, ça, c'est sympa. Ma propre grille de lecture.

THOMAS: Exactement. L'application fournit des classifications standard pour démarrer, et tu les adaptes. Toutes stockées localement, évidemment.

## Regarder à l'intérieur des FNB

ÉLISE: On arrive au gros morceau, non ? La transparence des F N B.

THOMAS: Le gros morceau. Parce que jusqu'ici, on a fait comme si on connaissait le pays et le secteur de chaque placement. Pour une action individuelle, c'est facile. Mais un F N B, c'est un panier qui peut contenir des centaines, voire des milliers de titres.

ÉLISE: Et si je ne regarde pas dedans, l'application voit juste « un F N B ».

THOMAS: Voilà. Elle te dira que tu as cent pour cent en « F N B d'actions mondiales », ce qui ne t'apprend rien. Ce qu'on veut, c'est ce qu'on appelle l'analyse par transparence. En anglais, on parle souvent de « look-through ».

ÉLISE: Et ça consiste en quoi, concrètement ?

THOMAS: On ouvre le panier. Si tu as dix mille dollars dans un F N B, et que ce F N B a quatre pour cent dans une certaine entreprise, alors tu as indirectement quatre cents dollars dans cette entreprise. On fait ça pour chaque titre, pour chaque fonds, et on additionne.

ÉLISE: D'accord, le principe est simple. Mais il faut connaître la composition de chaque fonds.

THOMAS: Et c'est là que la plupart des applications vont la chercher sur Internet, chez un fournisseur de données. Nous, on ne peut pas. Alors on fait autrement.

ÉLISE: Comment ?

THOMAS: Les émetteurs de F N B publient la liste complète des positions de leurs fonds sur leur site, souvent chaque jour, et presque toujours sous forme de fichier téléchargeable, en C S V ou en tableur. Tu vas sur la page du fonds, tu cliques sur « télécharger les positions », et tu glisses le fichier dans Coffre-Fort.

ÉLISE: Donc c'est moi qui fais le téléchargement, avec mon navigateur, et l'application ne fait que lire le fichier.

THOMAS: Exactement. L'application n'a aucun accès réseau, on en reparlera dans l'épisode trente et un sur le bac à sable. Elle lit le fichier, reconnaît les colonnes, nom du titre, pays, secteur, poids, et enregistre la composition avec sa date.

ÉLISE: Sa date ? C'est important ?

THOMAS: Très. Une composition, c'est une photo à un instant donné. Si ton fichier a un an, le fonds a peut-être changé. Alors l'application affiche toujours la date, et elle te prévient gentiment quand une composition a plus de six mois, par exemple. Tu choisis le délai.

ÉLISE: Mais attends. Chaque émetteur a son propre format de fichier, non ?

THOMAS: Oui, malheureusement. Les colonnes ne s'appellent pas pareil, il y a parfois des lignes d'en-tête en plus, des totaux en bas, des poids en pourcentage ou en décimal. C'est le même problème que pour les relevés bancaires dans l'épisode quatre. On a un importateur avec des profils par émetteur, et un assistant pour faire correspondre les colonnes quand le format est inconnu.

ÉLISE: Et l'IA locale peut aider, là ?

THOMAS: Elle peut proposer la correspondance des colonnes, oui. Mais ensuite, des règles vérifient : est-ce que les poids font à peu près cent pour cent ? Est-ce qu'il y a des doublons ? Si la somme fait soixante-douze pour cent, l'application refuse de faire semblant et te le signale.

ÉLISE: Et ça m'oblige à télécharger des fichiers pour chacun de mes fonds ?

THOMAS: Oui, mais pour la plupart des gens, ça veut dire trois, quatre, cinq fichiers, quelques fois par an. Ce n'est pas énorme. Et si tu ne le fais pas, l'application utilise une répartition simplifiée que tu peux saisir à la main : par exemple, ce fonds, c'est quarante-cinq pour cent États-Unis, vingt-cinq pour cent Canada, et ainsi de suite. Ces chiffres figurent sur la fiche descriptive du fonds.

ÉLISE: Donc deux niveaux de précision : la répartition résumée, ou la composition complète titre par titre.

THOMAS: C'est ça. Et le graphique indique toujours d'où viennent ses chiffres.

ÉLISE: Et les F N B tout-en-un ? Ceux qui contiennent eux-mêmes d'autres F N B ?

THOMAS: Ah, les fonds de fonds. Bonne question. Beaucoup de F N B équilibrés populaires au Canada sont construits comme ça : un fonds qui contient quatre ou cinq autres fonds, un pour le Canada, un pour les États-Unis, un pour les marchés développés, un pour les émergents.

ÉLISE: Donc il faut ouvrir le panier, puis les paniers à l'intérieur du panier.

THOMAS: Exactement, des poupées russes. L'application descend niveau par niveau, tant qu'elle a les compositions. Et elle garde une protection pour ne pas tourner en rond si jamais un fichier mal construit faisait référence à lui-même.

## Chevauchements et concentration : un exemple concret

ÉLISE: Bon, on a ouvert tous les paniers. Qu'est-ce qu'on y découvre, en pratique ?

THOMAS: Le plus souvent, des chevauchements. Prends un exemple. Appelons-la Julie. Elle a quatre placements. Un F N B d'actions mondiales tout-en-un. Un F N B qui suit le S and P cinq cents, l'indice des grandes entreprises américaines. Un F N B technologique, parce qu'elle trouvait ça prometteur. Et des actions de son employeur, une grande banque canadienne.

ÉLISE: Quatre placements, ça a l'air diversifié.

THOMAS: Ça a l'air. Mais quand on ouvre les paniers, on découvre que les trois F N B contiennent tous les mêmes très grandes entreprises technologiques américaines. Elles sont dans le fonds mondial, elles sont en tête du S and P cinq cents, et elles composent une bonne partie du fonds technologique.

ÉLISE: Donc elle les a trois fois.

THOMAS: Trois fois. Et au total, après addition, ses dix plus grosses positions indirectes représentent peut-être un quart de son portefeuille. Alors qu'elle pensait détenir des milliers d'entreprises.

ÉLISE: Elle détient bien des milliers d'entreprises, techniquement.

THOMAS: Techniquement, oui. Mais quelques-unes pèsent très lourd. C'est la différence entre le nombre de titres et la concentration réelle.

ÉLISE: Et la banque ?

THOMAS: C'est l'autre point intéressant. La banque est aussi dans son F N B mondial, en petite quantité, parce que c'est une grande entreprise canadienne. Donc son exposition réelle à son employeur, c'est ses actions en direct, plus un peu via le fonds.

ÉLISE: Et en plus, son salaire vient de la même banque.

THOMAS: Exactement. Ça, l'application ne peut pas le calculer toute seule, mais elle peut le rappeler, sous forme de question : « Une part de ce portefeuille est liée à ton employeur. Souhaites-tu en tenir compte ? » Et c'est Julie qui juge.

ÉLISE: D'accord. Et comment on lui montre tout ça, sans l'assommer ?

THOMAS: Trois vues. D'abord, la liste des positions réelles, après transparence, triées par poids, avec, pour chaque titre, d'où il vient : tant via tel fonds, tant via tel autre, tant en direct.

ÉLISE: Comme une facture détaillée.

THOMAS: Voilà. Ensuite, une matrice de chevauchement entre les fonds : quel pourcentage de ce fonds se retrouve dans cet autre fonds. Et enfin, un indicateur de concentration, par exemple le poids cumulé des dix premières positions.

ÉLISE: Il y a une mesure standard pour ça ?

THOMAS: Il y en a plusieurs. Les économistes utilisent souvent l'indice de Herfindahl, la somme des carrés des poids. Mais honnêtement, pour un humain, « tes dix premières positions font vingt-six pour cent » est beaucoup plus parlant. Alors on affiche ça en premier, et l'indice savant reste disponible pour les curieux.

ÉLISE: Et si on ramène tout ça à une seule leçon ?

THOMAS: Le nombre de fonds ne dit rien de ta diversification. Ce qui compte, c'est ce qu'il y a dedans, et à quel point ça se recoupe.

## Le rôle de l'IA locale et du moteur de règles

ÉLISE: Et l'IA, dans tout ça ? On a beaucoup parlé de calculs.

THOMAS: Parce que l'essentiel, ce sont des calculs, et ils doivent être exacts. Les sommes, les poids, la transparence, la concentration : tout ça, c'est fait par du code classique, vérifiable, jamais par un modèle de langage.

ÉLISE: Donc l'IA arrive après.

THOMAS: Elle arrive après, pour deux choses. D'abord, le moteur de règles, qu'on détaillera dans l'épisode vingt-cinq, produit des constats. Par exemple : « Une seule entreprise représente plus de huit pour cent de ton portefeuille après transparence. » Ou : « Trois de tes fonds se chevauchent à plus de soixante pour cent. »

ÉLISE: Des constats chiffrés.

THOMAS: Chiffrés, datés, avec le calcul qui les justifie. Et ensuite, le modèle local les reformule en langage naturel, et répond à tes questions. Tu peux lui demander : « Pourquoi mon exposition aux États-Unis est-elle si élevée ? » Et il te répond en citant les fonds et les chiffres qui l'expliquent.

ÉLISE: Mais il ne me dit pas quoi acheter.

THOMAS: Non. Il peut dire : « Ton exposition aux États-Unis est de soixante-deux pour cent, contre environ soixante pour cent dans un indice mondial. » Il ne dira pas : « Vends ton fonds technologique. » La nuance est importante.

ÉLISE: Hmm, je ne suis pas complètement d'accord. Parfois, on aimerait bien qu'on nous dise quoi faire, non ?

THOMAS: Je comprends. Et l'application peut t'aider à réfléchir : elle peut simuler. « Si tu dirigeais tes prochaines contributions vers tel type de fonds, voilà comment évoluerait ton allocation. » C'est un outil de calcul, pas une recommandation d'achat. La décision reste la tienne, et les hypothèses sont visibles.

ÉLISE: D'accord, ça me va. Une simulation, ce n'est pas un ordre.

THOMAS: Et dernier point important : le modèle n'invente jamais un chiffre. Chaque nombre qu'il cite doit provenir des calculs. Si sa phrase contient un chiffre qui n'existe pas dans les résultats, la phrase est rejetée. On approfondira ces garde-fous dans l'épisode vingt-huit.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : l'allocation par classe d'actifs, c'est la base, avec des classifications partielles pour les fonds mixtes et une part « non classé » toujours visible.

ÉLISE: Deux : l'allocation cible, c'est toi qui la fixes. L'application mesure l'écart, propose des bandes de tolérance, et montre comment rééquilibrer d'abord avec l'argent neuf.

THOMAS: Trois : l'exposition géographique dépend de la convention, siège, cotation ou chiffre d'affaires, et il faut la distinguer de l'exposition aux devises. Avec une référence mondiale pour repérer le biais domestique.

ÉLISE: Quatre : l'exposition sectorielle, avec la norme G I C S et ses onze secteurs, et tes propres classifications si tu veux.

THOMAS: Et cinq : la transparence des F N B, à partir des fichiers de positions que tu télécharges toi-même chez l'émetteur, pour révéler les chevauchements et la concentration réelle.

ÉLISE: Et le message à retenir : le nombre de fonds ne dit rien de la diversification.

THOMAS: Exactement.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode treize, on reste dans le portefeuille, mais on parle d'argent qui disparaît discrètement : le détecteur de frais. Les ratios de frais de gestion, les frais de courtage, et ce qu'ils coûtent vraiment sur vingt ans.

ÉLISE: Ça promet. Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
