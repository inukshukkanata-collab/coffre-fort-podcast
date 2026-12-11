# Coffre-Fort — Épisode 17 : La fiscalité française pour les expatriés et les comptes transfrontaliers

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 20 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui garde toutes vos données sur votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Hier, on a fait le tour de la fiscalité canadienne. Les comptes enregistrés, le registre des droits de cotisation, le prix de base rajusté et la perte apparente.

ÉLISE: Et on avait promis de traverser l'Atlantique.

THOMAS: Promesse tenue. Épisode dix-sept : la fiscalité française pour les expatriés et les comptes transfrontaliers. Le P E A, l'assurance-vie, et ce qu'il faut déclarer des deux côtés.

ÉLISE: Alors, je te préviens, ce sujet-là me touche directement. J'ai encore un P E A en France, ouvert quand j'avais vingt-cinq ans.

THOMAS: Ah oui ? Tu ne l'as jamais fermé ?

ÉLISE: Non. Je suis arrivée à Montréal, j'avais mille choses à faire, et le P E A est resté là, tranquille. Et honnêtement, je ne sais pas très bien ce que le fisc canadien en pense.

THOMAS: Eh bien tu n'es pas seule. C'est une situation très courante. Des dizaines de milliers de Français vivent au Québec, et beaucoup gardent des comptes en France.

ÉLISE: Même rappel qu'hier, alors. On ne fait pas de conseil fiscal personnalisé.

THOMAS: Exactement. Et ici encore plus qu'hier, parce qu'on a deux pays, deux administrations, et une convention entre les deux. On explique les grands principes, et surtout comment l'application peut tenir un dossier propre. Pour les décisions, il faut un fiscaliste qui connaît les deux systèmes.

ÉLISE: Et pourquoi c'est intéressant pour nous, côté logiciel ?

THOMAS: Parce que presque aucune application ne le fait bien. Finary est très française, Wealthica très canadienne. Mais un même compte vu par deux fiscs différents, personne ne l'affiche vraiment. Et c'est exactement là qu'une application locale, qui connaît tout ton patrimoine, peut aider.

ÉLISE: D'accord. On commence par où ?

THOMAS: Par la question qui décide de tout le reste. Où est-ce que tu es résidente fiscale ?

## La résidence fiscale, la question qui passe avant tout

ÉLISE: Bon, pour moi c'est simple. J'habite à Montréal, donc je suis résidente du Canada.

THOMAS: Dans ton cas, oui, probablement. Mais ce n'est pas toujours aussi simple. Chaque pays a ses propres critères. Le Canada regarde surtout tes liens de résidence : ton logement, ton conjoint, tes enfants. La France regarde ton foyer, ton activité principale, et le centre de tes intérêts économiques.

ÉLISE: Et si les deux pays disent « tu es chez moi » ?

THOMAS: Ça arrive. Et c'est là qu'intervient la convention fiscale entre la France et le Canada. Elle a été signée en mil neuf cent soixante-quinze, et modifiée plusieurs fois depuis.

ÉLISE: Elle tranche comment ?

THOMAS: Par une série de critères, dans l'ordre. D'abord, où as-tu un foyer d'habitation permanent ? Si tu en as un des deux côtés, on regarde le centre de tes intérêts vitaux, donc tes liens personnels et économiques. Puis le lieu de séjour habituel. Puis la nationalité.

ÉLISE: Et si ça ne suffit toujours pas ?

THOMAS: Alors les deux administrations se mettent d'accord entre elles. Mais c'est rare.

ÉLISE: D'accord. Et pour l'application, concrètement ?

THOMAS: La résidence fiscale devient une donnée du profil du ménage. Et c'est une donnée datée.

ÉLISE: Datée, pourquoi ?

THOMAS: Parce que l'année où tu déménages, tu as deux résidences successives. Toi, tu es arrivée quand ?

ÉLISE: En août, il y a quelques années.

THOMAS: Alors cette année-là, du premier janvier jusqu'à ton départ, tu étais résidente de France. Et après, résidente du Canada. Les revenus de janvier à août ne se lisent pas comme ceux de septembre à décembre.

ÉLISE: Ah oui, je n'y avais pas pensé. Donc dans le modèle de données, c'est une petite table avec des périodes.

THOMAS: Voilà. Une ligne par période : pays de résidence, date de début, date de fin. Et chaque transaction est lue à la lumière de la période où elle tombe.

ÉLISE: Et chaque personne du ménage a sa propre table ?

THOMAS: Oui, important. Dans un couple, l'un peut être arrivé un an avant l'autre. L'application ne doit pas supposer que tout le ménage bouge le même jour.

ÉLISE: Ça me plaît. Une donnée simple, mais qui conditionne tout.

## Le P E A vu depuis le Canada

ÉLISE: Alors, mon P E A. Dis-moi tout.

THOMAS: Bonne nouvelle d'abord. Depuis la loi Pacte, en deux mille dix-neuf, partir à l'étranger ne ferme plus automatiquement ton P E A. Tu peux le garder, sauf si tu pars dans un État que la France juge non coopératif. Le Canada n'en fait pas partie.

ÉLISE: Ouf. Et je peux continuer à verser dessus ?

THOMAS: La loi ne l'interdit pas en principe. Mais en pratique, ça dépend de ta banque. Certaines refusent les versements des non-résidents, d'autres bloquent carrément les achats. C'est à vérifier avec elle.

ÉLISE: D'accord. Mais côté impôts ?

THOMAS: Là, il faut penser avec deux paires de lunettes. Côté France, le P E A garde ses règles. Le plafond de versements de cent cinquante mille euros, l'âge du plan, et après cinq ans, des retraits sans impôt sur le revenu en France.

ÉLISE: Et côté Canada ?

THOMAS: Côté Canada, c'est la douche froide. Le P E A n'existe pas.

ÉLISE: Comment ça, il n'existe pas ?

THOMAS: Le fisc canadien ne reconnaît pas l'enveloppe. Pour lui, c'est un compte de placement ordinaire, à l'étranger. Et comme tu es résidente du Canada, tu es imposée sur tes revenus mondiaux.

ÉLISE: Attends, attends. Donc les dividendes que je touche dans mon P E A…

THOMAS: Sont imposables au Canada, l'année où tu les touches. Même s'ils restent dans le plan. Et quand tu vends une action avec un gain, à l'intérieur du P E A, c'est un gain en capital imposable au Canada cette année-là.

ÉLISE: Sérieusement ? Même si je ne retire rien ?

THOMAS: Oui. C'est le piège classique. Beaucoup de gens pensent que le P E A les protège partout. Il les protège en France, pas ailleurs.

ÉLISE: Bon. Et donc, à quoi sert l'application ici ?

THOMAS: À tenir les deux lectures en même temps. Le compte a un type, P E A, avec ses règles françaises : la date d'ouverture, le total des versements, le plafond. Et il a aussi une lecture canadienne : compte non enregistré, à l'étranger, avec un prix de base rajusté calculé en dollars canadiens.

ÉLISE: En dollars canadiens ? Mais tout est en euros dans le P E A.

THOMAS: Justement. Rappelle-toi l'épisode neuf, sur les devises. Pour le fisc canadien, chaque achat et chaque vente se convertit au taux de change du jour de l'opération. Donc ton gain en dollars peut être très différent de ton gain en euros.

ÉLISE: Ah oui. Si l'euro a monté entre l'achat et la vente…

THOMAS: Tu peux avoir un gain imposable au Canada, même si ton action n'a pas bougé en euros. Et l'inverse aussi.

ÉLISE: C'est vicieux, ça.

THOMAS: C'est surtout invisible si tu ne le calcules pas. Et c'est le genre de calcul que l'application fait très bien, localement, à partir du journal des transactions et d'une table de taux de change stockée sur le Mac.

ÉLISE: Une dernière chose. La France prend quelque chose sur mes dividendes ?

THOMAS: Sur les dividendes d'actions françaises versés à un non-résident, il y a en général une retenue à la source en France. La convention la plafonne à quinze pour cent, et le taux français pour les particuliers est de douze virgule huit pour cent. Dans un P E A, c'est un peu plus compliqué, et les banques ne pratiquent pas toutes de la même manière.

ÉLISE: Et cette retenue, je la perds ?

THOMAS: Pas forcément. Au Canada, tu peux généralement demander un crédit pour impôt étranger. Ce qui a déjà été payé en France vient réduire l'impôt canadien sur ce même revenu.

ÉLISE: Donc l'application doit garder la trace de chaque retenue.

THOMAS: Exactement. Sur chaque dividende : le montant brut, la retenue, le net, et le taux de change du jour. Sans ça, ton comptable devra tout reconstituer à la main.

## L'assurance-vie, la star française qui voyage mal

ÉLISE: Passons à l'assurance-vie. Parce qu'en France, c'est le placement préféré de tout le monde.

THOMAS: Oui, de très loin. Et pour de bonnes raisons, en France. Après huit ans, les gains bénéficient d'un abattement annuel, quatre mille six cents euros pour une personne seule, le double pour un couple. Et pour la succession, les capitaux versés aux bénéficiaires profitent d'un régime très favorable.

ÉLISE: Les fameux cent cinquante-deux mille cinq cents euros par bénéficiaire.

THOMAS: Voilà, pour les primes versées avant soixante-dix ans. Mais attention : une partie de ces avantages est réservée aux résidents de France. L'abattement de quatre mille six cents euros, par exemple, ne s'applique pas aux non-résidents.

ÉLISE: Ah. Et vu du Canada ?

THOMAS: Là, c'est plus délicat que pour le P E A. Le Canada a des règles précises pour les contrats d'assurance-vie. Un contrat canadien classique est généralement ce qu'on appelle une police exonérée : les gains s'accumulent sans impôt annuel.

ÉLISE: Et un contrat français ?

THOMAS: Un contrat français n'a pas été conçu pour respecter ces critères canadiens. Il risque d'être traité comme une police non exonérée. Et dans ce cas, les gains pourraient être imposables au Canada chaque année, même sans retrait.

ÉLISE: Tu dis « risque » et « pourraient ». Tu n'es pas sûr ?

THOMAS: Honnêtement, non. Et je pense que personne ne peut l'être sans regarder le contrat. Un fonds en euros et des unités de compte ne se traitent pas forcément de la même façon. C'est typiquement une question pour un fiscaliste transfrontalier.

ÉLISE: Hmm. Ça veut dire que l'application ne peut pas conclure.

THOMAS: Et elle ne doit pas faire semblant. Je préfère une application qui dit « je ne sais pas, voici la question à poser » plutôt qu'une application qui invente une réponse rassurante.

ÉLISE: Bon, mais alors elle fait quoi, concrètement ?

THOMAS: Trois choses. D'abord, elle stocke ce qu'il faut savoir sur le contrat. L'assureur, la date d'ouverture, les versements avec leur date, la répartition entre fonds en euros et unités de compte, et les bénéficiaires.

ÉLISE: Les versements avec leur date, à cause de la règle des soixante-dix ans ?

THOMAS: Exactement. Et aussi pour l'ancienneté de huit ans. Ensuite, elle suit la valeur chaque année, à partir du relevé annuel que tu importes en P D F, lu localement comme on l'a vu à l'épisode quatre.

ÉLISE: Et la troisième ?

THOMAS: Elle affiche un drapeau clair sur le contrat. Quelque chose comme : « Traitement fiscal canadien incertain. À valider avec un professionnel. » Et une fois que ton fiscaliste a tranché, tu indiques sa conclusion, et l'application l'applique pour les années suivantes.

ÉLISE: J'aime bien. L'humain décide, et la machine se souvient.

THOMAS: Et elle te montre aussi l'enjeu en chiffres. Si le contrat était imposable chaque année, voilà le gain annuel concerné. Deux cents euros ou vingt mille, on ne réagit pas pareil.

## Déclarer des deux côtés de l'Atlantique

ÉLISE: Alors parlons des déclarations. Parce que c'est là que ça devient concret, et un peu stressant.

THOMAS: Commençons par le Canada, puisque tu y es résidente. Premier point : tes revenus mondiaux vont dans ta déclaration canadienne. Les dividendes du P E A, les gains, les intérêts, tout, converti en dollars canadiens.

ÉLISE: Au taux de quel jour ?

THOMAS: Le principe, c'est le taux du jour de chaque opération. Pour des revenus réguliers, l'Agence du revenu accepte souvent le taux moyen annuel publié par la Banque du Canada. L'application peut proposer les deux, et noter lequel tu as utilisé.

ÉLISE: D'accord. Deuxième point ?

THOMAS: Le formulaire T onze trente-cinq. Si le coût total de tes biens à l'étranger dépasse cent mille dollars canadiens à un moment de l'année, tu dois les déclarer à l'Agence du revenu.

ÉLISE: Même s'ils ne rapportent rien ?

THOMAS: Même s'ils ne rapportent rien. C'est une déclaration de détention. Et les pénalités pour oubli peuvent être lourdes.

ÉLISE: Et ce seuil de cent mille, il porte sur quoi exactement ?

THOMAS: Sur le coût, pas sur la valeur de marché. Et c'est encore un calcul que l'application fait bien : elle additionne le coût de ton P E A, de ton compte-titres français, et de tes autres biens à l'étranger, en dollars, et elle te prévient quand tu approches du seuil.

ÉLISE: Justement. Et côté France, alors ? Je suis non-résidente, je n'ai plus rien à déclarer ?

THOMAS: Si tu n'as plus aucun revenu de source française, souvent rien. Mais dès que tu as un revenu de source française, par exemple des loyers, tu dois déposer une déclaration en France, auprès du service des impôts des non-résidents.

ÉLISE: Et les loyers, ils sont imposés où ?

THOMAS: La convention donne d'abord le droit d'imposer à la France, parce que l'immeuble est en France. Pour un non-résident, il y a un taux minimum d'imposition, vingt pour cent sur la première tranche, trente au-delà, sauf si tu prouves que ton taux moyen mondial serait plus bas. Et s'y ajoutent les prélèvements sociaux, dix-sept virgule deux pour cent sur les revenus fonciers, pour quelqu'un qui n'est pas affilié à la sécurité sociale d'un pays européen.

ÉLISE: Et le Canada, il impose ces loyers aussi ?

THOMAS: Oui, puisque tu es résidente du Canada. Mais il t'accorde un crédit pour l'impôt payé en France. Le but de la convention, c'est d'éviter que tu paies deux fois plein tarif.

ÉLISE: D'accord. Et dans l'autre sens ? Un Canadien qui s'installe en France ?

THOMAS: Là, le point le plus important, c'est le formulaire trois mille neuf cent seize. Un résident de France doit déclarer chaque compte qu'il détient à l'étranger, ouvert, utilisé ou fermé dans l'année. Et chaque contrat d'assurance-vie étranger aussi.

ÉLISE: Même un C E L I ?

THOMAS: Même un C E L I. Et un compte de courtage, un compte chèques, un R E E R. L'amende pour un compte oublié, c'est mille cinq cents euros par compte et par année.

ÉLISE: Par compte ? Avec quatre comptes, ça monte vite.

THOMAS: Très vite. Et le C E L I, au passage, n'est pas reconnu par la France. Ses gains deviennent imposables en France dès que tu y es résidente.

ÉLISE: Donc là aussi, l'enveloppe ne voyage pas.

THOMAS: C'est la leçon du jour, en fait. Une enveloppe fiscale ne protège que dans le pays qui l'a créée. Sauf quand la convention prévoit autre chose, et c'est le cas de certains régimes de retraite comme le R E E R, dont les revenus peuvent rester à l'abri tant qu'ils ne sont pas versés.

ÉLISE: Et l'application, pour tout ça ?

THOMAS: Elle produit une liste de contrôle annuelle, adaptée à ta situation. Elle sait où tu résides, quels comptes tu as et dans quel pays. Elle te dit : « Cette année, pense au formulaire T onze trente-cinq, voici les montants. Pense à déclarer les loyers en France, voici le total. » Pour un résident de France, elle sortirait la liste des comptes étrangers pour le trois mille neuf cent seize.

ÉLISE: Et tout ça sans jamais se connecter au site des impôts.

THOMAS: Jamais. Elle prépare, tu recopies. C'est un peu moins magique, mais tes données restent chez toi.

## Un exemple concret : Julie, de Lyon à Montréal

ÉLISE: On fait un exemple complet ? Je trouve que ça aide toujours.

THOMAS: Allons-y. Julie a quitté Lyon pour Montréal il y a deux ans. Elle a un P E A d'environ soixante mille euros, une assurance-vie de quatre-vingt mille euros, et un petit appartement à Lyon qu'elle loue.

ÉLISE: Une situation très classique.

THOMAS: Très. Premier écran que l'application lui montre : sa valeur nette, en dollars canadiens, puisque c'est sa devise de référence. Avec une ligne qui sépare ce qui est au Canada de ce qui est en France.

ÉLISE: D'accord. Ensuite ?

THOMAS: Ensuite, l'application regarde le coût de ses biens étrangers. Le P E A, l'appartement loué, et le contrat d'assurance-vie. Converti en dollars, on est largement au-dessus de cent mille. Donc premier signal : formulaire T onze trente-cinq à produire.

ÉLISE: Et le P E A ?

THOMAS: Deuxième signal. L'an dernier, Julie a touché environ mille huit cents euros de dividendes dans son P E A, et elle a vendu une ligne avec un gain. L'application lui montre les deux montants en dollars canadiens, au taux de chaque jour, avec la retenue française éventuelle à côté.

ÉLISE: Et elle lui dit quoi, exactement ?

THOMAS: Elle lui dit : « Ces revenus sont normalement imposables au Canada, même s'ils restent dans le P E A. » Avec un lien vers l'explication. Pas de jugement, pas de conseil. Un fait, et le calcul.

ÉLISE: L'appartement ?

THOMAS: Troisième signal. Les loyers de l'année, les charges, les intérêts d'emprunt, tout ce qu'elle a catégorisé. L'application prépare deux résumés. Un en euros pour la déclaration française des non-résidents, un en dollars pour la déclaration canadienne, avec l'impôt français payé, pour le crédit.

ÉLISE: Et l'assurance-vie, le drapeau dont tu parlais ?

THOMAS: Quatrième signal, oui. « Traitement canadien incertain. » Avec le gain de l'année, environ trois mille euros, pour qu'elle mesure l'enjeu.

ÉLISE: Et le moteur de recommandation, il dit quelque chose de plus ?

THOMAS: Il peut faire une observation. Par exemple : « Ton P E A détient des fonds qui capitalisent. Au Canada, la lecture fiscale de certains fonds étrangers peut être complexe. Pose la question à ton fiscaliste. » Et l'IA locale explique en langage clair pourquoi cette question se pose.

ÉLISE: Encore une question, pas une réponse. Je crois que je vais faire l'exercice pour mon propre P E A.

THOMAS: Oui. Et franchement, sur ce sujet, une bonne liste de questions vaut de l'or. Une heure avec un fiscaliste transfrontalier coûte cher. Si tu arrives avec un dossier propre et les bonnes questions, cette heure en vaut trois.

## Le moteur de règles à deux pays et les pièges du départ

ÉLISE: Parlons de la mécanique, maintenant. Comment on code tout ça sans que ça devienne un plat de spaghettis ?

THOMAS: Avec la même idée qu'hier. Les règles vivent dans des fichiers lisibles et datés, pas dans le code. Un fichier pour le Canada, un pour le Québec, un pour la France. Et au-dessus, un fichier pour la convention.

ÉLISE: Le fichier de la convention, il contient quoi ?

THOMAS: Qui impose quoi. Les dividendes : imposables dans le pays de résidence, avec une retenue possible à la source, plafonnée. Les loyers : d'abord le pays où se trouve l'immeuble. Les pensions : selon leur nature. Et pour chaque règle, la référence de l'article et la date de vérification.

ÉLISE: Et un compte comme le P E A, il est lié à quoi ?

THOMAS: À deux lectures. Le moteur prend le compte, regarde la période de résidence, et applique la lecture du pays qui impose. Souvent, d'ailleurs, il applique les deux : la France pour savoir ce qu'elle retient, le Canada pour savoir ce qui est imposable chez toi.

ÉLISE: Et quand les règles changent ? En France, ça bouge tout le temps.

THOMAS: Tu as raison. Rien que cette année, la flat tax française est passée de trente à trente et un virgule quatre pour cent sur une bonne partie des revenus du capital, avec la hausse de la C S G. Sauf pour certains placements, comme l'assurance-vie ou les revenus fonciers, restés à l'ancien taux de prélèvements sociaux.

ÉLISE: Et ça, ça touche les non-résidents ?

THOMAS: En général, moins, parce que les prélèvements sociaux sur les revenus financiers visent surtout les résidents de France. Mais c'est exactement pour ça que la règle doit être datée et sourcée. Le fichier dit : à partir de telle date, tel taux, pour tel profil. Et une mise à jour du fichier, c'est un téléchargement manuel, vérifiable, jamais une connexion automatique.

ÉLISE: D'accord. Et les pièges du départ, tu en parlais ?

THOMAS: Oui, deux grands pièges, un de chaque côté. Quand tu quittes la France avec un gros portefeuille, il y a l'exit tax. Elle vise les personnes qui détiennent des participations importantes, plus de huit cent mille euros de titres, ou au moins la moitié d'une société.

ÉLISE: Ça ne concerne pas grand monde, alors.

THOMAS: Non, mais ceux qui sont concernés doivent le savoir avant de partir. Vers un pays comme le Canada, l'impôt est en général mis en sursis, mais il y a des formalités.

ÉLISE: Et dans l'autre sens ?

THOMAS: Quand tu quittes le Canada, c'est l'impôt de départ. Le fisc canadien fait comme si tu avais vendu la plupart de tes placements le jour de ton départ, et il impose le gain. Il y a des exceptions, comme les comptes enregistrés et l'immobilier canadien. Mais pour un compte de courtage non enregistré, c'est réel.

ÉLISE: Ouh. Ça peut faire mal si on ne l'a pas anticipé.

THOMAS: Très mal. Et c'est là qu'un simulateur local devient précieux. L'application connaît tes lots, ton prix de base rajusté, tes valeurs. Elle peut te dire : « Si tu partais le premier juillet, voici le gain réputé réalisé. »

ÉLISE: Et le C E L I, si je rentre en France un jour ?

THOMAS: Tu peux le garder, mais tu ne peux plus cotiser pendant que tu es non-résidente du Canada. Et, comme on l'a dit, ses revenus deviennent imposables en France. Beaucoup de gens le découvrent trop tard.

ÉLISE: Donc le simulateur de départ fait les deux sens.

THOMAS: Oui. Un scénario « je déménage », avec un pays d'arrivée et une date, et la liste de ce qui change : ce qui devient imposable, ce qui doit être déclaré, ce qui est réputé vendu. On en reparlera dans les épisodes sur les projections.

## Conclusion

ÉLISE: On résume ?

THOMAS: Vas-y, cette fois.

ÉLISE: Un : tout commence par la résidence fiscale. C'est une donnée du profil, par personne, et datée, parce que l'année du déménagement, on a deux résidences successives.

THOMAS: Deux : le P E A peut être conservé après le départ, mais le Canada ne reconnaît pas l'enveloppe. Les dividendes et les gains réalisés à l'intérieur sont imposables au Canada, calculés en dollars au taux de chaque jour.

ÉLISE: Trois : l'assurance-vie française voyage mal. Une partie de ses avantages est réservée aux résidents de France, et son traitement au Canada est incertain. L'application ne tranche pas : elle documente le contrat, montre l'enjeu en chiffres, et retient la conclusion du professionnel.

THOMAS: Quatre : déclarer des deux côtés. Au Canada, les revenus mondiaux et le formulaire T onze trente-cinq au-delà de cent mille dollars de coût. En France, les revenus de source française comme les loyers. Et pour un résident de France, chaque compte étranger sur le trois mille neuf cent seize.

ÉLISE: Cinq : les règles vivent dans des fichiers datés, un par pays, plus un pour la convention. Le moteur applique la bonne lecture selon la période de résidence, et garde la trace des retenues pour le crédit d'impôt étranger.

THOMAS: Et six : les pièges du départ, l'exit tax française et l'impôt de départ canadien, se simulent localement avant de bouger.

ÉLISE: Et le message à retenir ?

THOMAS: Une enveloppe fiscale ne protège que dans le pays qui l'a créée. Et une bonne application ne te donne pas la réponse : elle te donne le dossier et les bonnes questions.

ÉLISE: Parfait. Et demain ?

THOMAS: Demain, épisode dix-huit. On transforme tout ce travail en documents utiles : les rapports fiscaux et les exports pour le comptable. Avec ce qu'on peut apprendre de Sharesight.

ÉLISE: Le moment où le comptable nous dit enfin merci. Merci de nous avoir écoutés.

THOMAS: À demain, dans Coffre-Fort.

ÉLISE: À demain !
