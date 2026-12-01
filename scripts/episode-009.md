# Coffre-Fort — Épisode 9 : Devises et effets de change

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Hier, on a appris à mesurer la performance, avec deux mesures différentes, et une décomposition entre cours, dividendes, frais… et devises.

ÉLISE: Et c'est justement ce dernier morceau qu'on creuse aujourd'hui. Les devises. Parce que je vais te faire une confidence : je n'ai jamais vraiment compris comment le change affecte mes placements.

THOMAS: Tu n'es vraiment pas la seule. Et pourtant, pour un Canadien qui détient des actions américaines, ou un Français installé au Québec qui garde un compte en euros, c'est une partie importante de la performance. Parfois la plus importante sur une année donnée.

ÉLISE: À ce point-là ?

THOMAS: Ça arrive. Une année où la bourse américaine monte modestement mais où le dollar américain grimpe fortement face au dollar canadien, une bonne partie du gain d'un investisseur canadien vient du change. Et l'inverse est aussi vrai.

ÉLISE: Bon, alors on commence par les bases.

## Le rendement en deux étages

THOMAS: La base, c'est que ton rendement en devise étrangère et ton rendement dans ta devise à toi sont deux choses différentes. Prenons une action américaine. Elle monte de dix pour cent en dollars américains sur l'année.

ÉLISE: D'accord.

THOMAS: Pendant la même année, le dollar américain baisse de cinq pour cent face au dollar canadien. Toi, Canadienne, tu as gagné combien ?

ÉLISE: Euh… dix moins cinq, cinq pour cent ?

THOMAS: Presque ! Le calcul exact multiplie : un virgule dix fois zéro virgule quatre-vingt-quinze, ça donne un virgule zéro quatre cinq. Donc plus quatre virgule cinq pour cent en dollars canadiens.

ÉLISE: Ah, c'est encore une multiplication, comme hier.

THOMAS: Toujours. Le rendement dans ta devise, c'est le rendement local multiplié par la variation du change. Deux étages. Et l'application les affiche séparément : plus dix pour cent pour l'action, moins cinq pour cent pour la devise, plus quatre virgule cinq pour cent au total.

ÉLISE: Et le petit écart, entre cinq et quatre virgule cinq ?

THOMAS: C'est un effet croisé : la baisse du dollar s'applique aussi au gain de l'action. Dans la décomposition, on le range avec l'effet de change, pour que la somme tombe juste.

ÉLISE: Et ça se calcule pour chaque placement ?

THOMAS: Pour chaque placement, et pour chaque période. On a besoin du cours de l'action en dollars américains, et du taux de change, aux deux dates. Et comme on garde le taux de chaque transaction, on peut aussi calculer l'effet de change depuis la date d'achat.

## Où trouver les taux de change

ÉLISE: Justement, les taux. Sans connexion, on les prend où ?

THOMAS: Les banques centrales les publient gratuitement. La Banque du Canada publie chaque jour ouvrable des taux de change indicatifs, et la Banque centrale européenne publie ses taux de référence de l'euro. On peut les télécharger en fichier.

ÉLISE: Et l'application les importe ?

THOMAS: Oui. Tu télécharges le fichier dans ton navigateur, tu le glisses dans l'application, et elle remplit sa table de taux. Une fois par mois suffit largement pour le suivi, puisque l'historique est complet.

ÉLISE: Mais ce ne sont pas les taux que ma banque m'applique vraiment.

THOMAS: Exactement, et c'est une distinction essentielle. Le taux de la banque centrale est un taux de référence, au milieu du marché. Quand tu convertis réellement de l'argent, ta banque ou ton courtier t'applique un taux moins favorable. La différence, c'est une marge, et c'est un frais.

ÉLISE: Un frais caché, en fait.

THOMAS: Un frais très bien caché, puisqu'il n'apparaît sur aucune ligne de ton relevé. Et c'est là que l'application peut t'aider.

## Le coût caché des conversions

ÉLISE: Comment ?

THOMAS: Quand tu importes une transaction de conversion, ou un achat d'action étrangère réglé en dollars canadiens, l'application connaît deux taux : celui que tu as réellement obtenu, déduit des montants, et celui de la banque centrale ce jour-là.

ÉLISE: Et la différence, c'est la marge.

THOMAS: Voilà. Et elle peut la chiffrer : « Cette conversion de dix mille dollars t'a coûté environ cent quatre-vingts dollars de marge de change. » Selon les institutions, ces marges sont souvent de l'ordre de un à deux et demi pour cent.

ÉLISE: Sur dix mille dollars, ça fait vite cent ou deux cents dollars.

THOMAS: Et si tu fais l'aller-retour, achat puis vente, tu la paies deux fois. Beaucoup d'investisseurs ne s'en rendent jamais compte.

ÉLISE: Et il existe des moyens de payer moins ?

THOMAS: Oui, plusieurs, et l'application peut les mentionner sans pousser personne. D'abord, garder un compte en dollars américains chez son courtier, pour ne pas reconvertir à chaque dividende ou à chaque vente. Ensuite, certains courtiers proposent des conversions moins chères au-delà d'un certain montant.

ÉLISE: Et il y a cette technique au nom bizarre, au Canada…

THOMAS: La gymnastique de Norbert ! Elle consiste à acheter un titre qui se négocie à la fois en dollars canadiens et en dollars américains, puis à le revendre dans l'autre devise. On paie alors des frais de transaction, au lieu de la marge de change.

ÉLISE: Ça marche vraiment ?

THOMAS: Ça marche, c'est une technique connue et légale. Mais il faut que le courtier le permette, que le montant soit assez élevé pour que ça vaille la peine, et accepter quelques jours de délai. L'application peut simplement montrer, chiffres à l'appui, ce que te coûtent tes conversions actuelles. Le reste, c'est ta décision.

## Ton exposition réelle aux devises

ÉLISE: On a dit dans l'épisode six qu'il y avait une différence entre la devise de cotation et l'exposition réelle. Tu peux expliquer ?

THOMAS: Oui, c'est un piège très courant. Prends un fonds négocié en bourse d'actions mondiales, coté à Toronto, en dollars canadiens.

ÉLISE: Donc c'est un placement en dollars canadiens.

THOMAS: C'est ce qu'on croit ! Mais à l'intérieur, il détient des actions américaines, européennes, japonaises. Quand le yen baisse, la valeur des actions japonaises en dollars canadiens baisse aussi, et le prix de ton fonds en tient compte.

ÉLISE: Donc même en n'achetant que des fonds en dollars canadiens, je peux être très exposée aux devises étrangères.

THOMAS: Exactement. La devise de cotation te dit dans quelle monnaie tu paies. L'exposition te dit de quelles monnaies dépend la valeur. Ce sont deux choses différentes.

ÉLISE: Et l'application peut calculer l'exposition réelle ?

THOMAS: Si elle connaît la composition des fonds, oui. On en parlera dans l'épisode sur l'analyse du portefeuille, avec la transparence des fonds. Pour l'instant, retiens qu'il faut deux colonnes : devise de cotation, et exposition économique.

ÉLISE: Et les fonds couverts contre le change ? On en voit beaucoup.

THOMAS: Ah, bonne question. Un fonds couvert utilise des contrats pour neutraliser, en grande partie, l'effet des devises. Si tu détiens un fonds d'actions américaines couvert, tu obtiens à peu près le rendement de la bourse américaine en dollars américains, sans l'effet du change.

ÉLISE: C'est mieux, alors ?

THOMAS: Pas forcément. La couverture a un coût, souvent intégré aux frais du fonds et à des écarts de suivi. Et le change n'est pas seulement un risque : pour beaucoup d'investisseurs, détenir des devises étrangères diversifie leur patrimoine, surtout s'ils prévoient de dépenser en partie à l'étranger.

ÉLISE: Comme quelqu'un qui passe ses hivers en Floride.

THOMAS: Exactement. Pour lui, des dollars américains, c'est presque une dépense future déjà payée. L'application ne tranche pas. Elle montre l'exposition, et le coût de la couverture, quand on le connaît.

## La fiscalité des devises

ÉLISE: Et côté impôts ? J'imagine que le change complique aussi les choses.

THOMAS: Oui, et c'est là que le modèle de données de l'épisode trois montre toute son utilité. Au Canada, le gain en capital se calcule en dollars canadiens, avec le taux de change de chaque transaction.

ÉLISE: Donc on garde le taux d'origine.

THOMAS: Voilà. Si tu achètes une action à cent dollars américains avec un taux de un trente-cinq, ton coût est de cent trente-cinq dollars canadiens. Si tu la revends au même prix, cent dollars américains, mais avec un taux de un quarante, tu reçois cent quarante dollars canadiens.

ÉLISE: Donc j'ai un gain en capital de cinq dollars, alors que l'action n'a pas bougé ?

THOMAS: Exactement. Pour le fisc canadien, c'est un gain, entièrement dû au change. Et l'inverse est vrai : une action qui monte en dollars américains peut donner une perte en dollars canadiens si le dollar américain a assez baissé.

ÉLISE: C'est contre-intuitif, mais logique.

THOMAS: Et ce n'est pas tout. Les dividendes américains, dans un compte non enregistré, subissent généralement une retenue d'impôt de quinze pour cent à la source, grâce à la convention fiscale entre les deux pays, à condition d'avoir rempli le formulaire prévu chez son courtier.

ÉLISE: Et dans un R E E R ?

THOMAS: Dans un R E E R, la convention prévoit en général une exemption de cette retenue sur les dividendes américains détenus directement. Mais pas dans un C E L I, où la retenue s'applique et ne se récupère pas.

ÉLISE: Ah, ça, c'est un détail qui compte pour savoir où placer quoi.

THOMAS: C'est même l'un des leviers classiques d'optimisation. L'application peut le signaler sous forme de constat, par exemple : « Tes dividendes américains dans ton C E L I ont subi deux cent dix dollars de retenue non récupérable cette année. » Sans conseil personnalisé, juste le chiffre.

ÉLISE: Et il y a une déclaration particulière pour les biens à l'étranger, non ?

THOMAS: Oui, au Canada, si le coût total de certains biens étrangers dépasse cent mille dollars canadiens, il faut produire une déclaration de renseignements. L'application peut calculer ce coût à partir de tes données, et te prévenir quand tu approches du seuil.

ÉLISE: Une alerte utile, pour une fois.

THOMAS: Une alerte qui peut t'éviter une pénalité, oui. On approfondira toute la fiscalité dans les épisodes seize à dix-huit.

## Les comptes multidevises

ÉLISE: Revenons au quotidien. Moi, j'ai un compte en euros à la banque, et mon courtier a un compte en dollars canadiens et un en dollars américains. Comment l'application gère ça ?

THOMAS: Chaque compte a une seule devise, c'est la règle du modèle. Si ton courtier a deux sous-comptes, un par devise, l'application crée deux comptes, regroupés sous le même courtier.

ÉLISE: Et quand je convertis de l'un à l'autre ?

THOMAS: C'est un transfert entre deux comptes de devises différentes. Une ligne sort mille dollars canadiens, une ligne entre sept cent vingt dollars américains, par exemple. Et la transaction enregistre le taux effectif, qui permet de calculer la marge dont on parlait.

ÉLISE: Mais la partie double, avec deux devises, elle ne s'équilibre plus ?

THOMAS: Excellente remarque ! Elle s'équilibre devise par devise, grâce à une ligne de conversion. C'est la technique des comptables pour les opérations multidevises. L'utilisateur ne la voit pas, mais elle garantit que rien ne se perd en route.

ÉLISE: Et sur le tableau de bord, tout est converti dans ma devise de référence.

THOMAS: Au taux le plus récent connu, avec sa date. Et un graphique d'exposition : quelle part de ton patrimoine est en dollars canadiens, en dollars américains, en euros.

## Les pièges dans les données

ÉLISE: Tu as dit tout à l'heure qu'on garde le taux de chaque transaction. Mais en pratique, les relevés des courtiers, ils sont fiables là-dessus ?

THOMAS: Pas toujours, et c'est une source d'erreurs étonnamment fréquente. Premier piège : la date. Un achat d'action se fait un jour, mais il est réglé un jour ouvrable plus tard. Certains relevés donnent la date de l'opération, d'autres la date de règlement.

ÉLISE: Et le taux change entre les deux.

THOMAS: Un peu, oui. Pour le calcul fiscal, les règles précisent généralement quelle date et quel taux utiliser. L'application choisit une convention, l'affiche clairement, et l'applique partout de la même façon. Le pire, ce n'est pas d'avoir choisi l'une ou l'autre, c'est de mélanger les deux.

ÉLISE: Deuxième piège ?

THOMAS: Les dividendes. Un dividende américain arrive en dollars américains, la retenue est prélevée en dollars américains, et parfois le courtier convertit automatiquement le montant net en dollars canadiens. Ça fait trois chiffres, dans deux devises, sur une ou deux lignes du relevé.

ÉLISE: Et si l'importation se trompe ?

THOMAS: Alors tes revenus de dividendes sont faux, ta retenue est fausse, et ta marge de change aussi. C'est pour ça que l'importateur décompose chaque dividende en trois parties : le montant brut, la retenue, et la conversion éventuelle. Et il vérifie que le tout correspond au solde du compte.

ÉLISE: Le fameux rapprochement.

THOMAS: Toujours lui ! Troisième piège, plus subtil : les jours sans taux. Les banques centrales ne publient pas le week-end ni les jours fériés. Si tu as une transaction un samedi, ou un jour férié au Canada mais pas aux États-Unis…

ÉLISE: On prend le taux de la veille ?

THOMAS: En général, le dernier taux publié avant la date. Là encore, c'est une convention, affichée et constante. Et l'application signale quand elle a dû combler un trou, pour que tu saches que ce taux-là est approximatif.

## Peut-on prévoir les devises ?

ÉLISE: Une question que tout le monde se pose : est-ce que l'application pourrait me dire quand convertir ? Genre, « le dollar américain est cher, attends un peu » ?

THOMAS: Non, et c'est un choix délibéré. Les mouvements de change à court terme sont extrêmement difficiles à prévoir, même pour des professionnels avec des moyens énormes. Une application locale qui prétendrait le faire te vendrait une illusion.

ÉLISE: Même avec l'intelligence artificielle ?

THOMAS: Même avec. Le moteur de recommandation, on le verra plus tard dans la série, sert à analyser ta situation à toi : tes frais, ta répartition, tes échéances. Pas à jouer les devins sur les marchés.

ÉLISE: Mais alors, qu'est-ce qu'elle peut faire d'utile ?

THOMAS: Te montrer des faits. Par exemple, où se situe le taux actuel par rapport à sa moyenne des dernières années, à titre d'information. Ou te rappeler que si tu as une grosse dépense prévue en dollars américains dans deux ans, convertir progressivement réduit le risque de tout convertir au pire moment.

ÉLISE: Convertir par étapes, comme on investit par étapes.

THOMAS: C'est la même logique, oui. On ne cherche pas le meilleur moment, on évite le pire. Et surtout, on réduit la marge payée en choisissant bien le moyen de conversion. Ça, c'est un gain certain, alors que la prévision ne l'est jamais.

ÉLISE: J'aime bien cette idée : se concentrer sur ce qu'on contrôle.

THOMAS: C'est un fil rouge de toute l'application. Les frais, les impôts, les marges de change, la discipline : ce sont les leviers qu'on contrôle vraiment. Les marchés et les devises, beaucoup moins.

## Marie et ses dollars américains

ÉLISE: Et Marie, elle est exposée ?

THOMAS: Assez, oui. Sur ses deux cent dix mille dollars de placements, environ quatre-vingt mille sont des actions et fonds américains, cotés en dollars américains.

ÉLISE: Et le change lui a rapporté combien, cette année ?

THOMAS: Mille quatre cents dollars, comme on l'a vu hier dans sa décomposition. Le dollar américain a légèrement monté face au dollar canadien sur ses douze mois.

ÉLISE: Et ses conversions ?

THOMAS: Elle a converti trente mille dollars canadiens en dollars américains cette année, en trois fois. L'application estime la marge de change totale à environ cinq cent cinquante dollars.

ÉLISE: Presque autant que ses frais de gestion de fonds de l'an dernier !

THOMAS: Voilà le genre de constat qu'elle ne voyait pas avant. Et un autre : soixante-quinze dollars de retenue d'impôt américain non récupérable dans son C E L I, sur un fonds américain qu'elle pourrait détenir ailleurs.

ÉLISE: Ce qu'elle décidera, ou pas, avec ces informations.

THOMAS: Exactement. L'application éclaire, elle ne décide pas.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : ton rendement dans ta devise, c'est le rendement local multiplié par la variation du change. Deux étages, affichés séparément.

ÉLISE: Deux : les taux de référence viennent des banques centrales, importés en fichier, et l'écart avec le taux réellement obtenu révèle la marge de change cachée.

THOMAS: Trois : la devise de cotation n'est pas l'exposition réelle. Un fonds en dollars canadiens peut dépendre de dizaines de devises.

ÉLISE: Quatre : au Canada, les gains se calculent en dollars canadiens au taux de chaque transaction, et la retenue sur les dividendes américains dépend du type de compte.

THOMAS: Et cinq : un compte par devise, des conversions enregistrées comme des transferts, et une partie double qui s'équilibre devise par devise.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode dix, on parle de dividendes et de revenus passifs, en s'inspirant de getquin : le calendrier des versements, le rendement, le réinvestissement, et une bonne dose d'honnêteté sur ce que « revenu passif » veut vraiment dire.

ÉLISE: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
