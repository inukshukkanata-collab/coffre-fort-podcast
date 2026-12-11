# Coffre-Fort — Épisode 18 : Les rapports fiscaux et les exports pour le comptable

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 20 minutes.*

---

## Ouverture

THOMAS: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui garde toutes vos données sur votre Mac. Je suis Thomas.

ÉLISE: Et moi, Élise. Hier, on a traversé l'Atlantique. La résidence fiscale, la convention entre la France et le Canada, mon fameux P E A, l'assurance-vie qui voyage mal.

THOMAS: Et on a fini sur une phrase que j'aime bien. Une bonne application ne te donne pas la réponse, elle te donne le dossier.

ÉLISE: Eh bien aujourd'hui, on fabrique le dossier. Épisode dix-huit : les rapports fiscaux et les exports pour le comptable.

THOMAS: Avec, comme promis, ce qu'on peut apprendre de Sharesight.

ÉLISE: Alors, je commence par une confession.

THOMAS: Encore une ? Tu en fais une par épisode, maintenant.

ÉLISE: Ça devient une tradition. Cette année, en avril, je suis arrivée chez ma comptable avec une enveloppe kraft. Dedans, des feuillets imprimés, des relevés de courtier, et une clé U S B avec trois tableurs qui ne se parlaient pas.

THOMAS: Ah, la fameuse boîte à chaussures.

ÉLISE: Version moderne, oui. Et elle a passé quarante minutes juste à comprendre ce que j'avais vendu dans l'année.

THOMAS: Quarante minutes facturées, j'imagine.

ÉLISE: Facturées, évidemment. Et le pire, c'est que toutes les informations existaient. Elles étaient juste éparpillées.

THOMAS: C'est exactement le problème qu'on règle aujourd'hui. On a passé des épisodes entiers à bâtir le modèle de données, les lots fiscaux, le prix de base rajusté, les règles canadiennes et françaises.

ÉLISE: Et tout ça dort dans la base locale.

THOMAS: Voilà. Maintenant, il faut le sortir sous une forme qu'un professionnel lit en dix minutes, et à laquelle il peut faire confiance.

ÉLISE: Petit rappel quand même. On ne fait pas de conseil fiscal personnalisé, et l'application ne remplit pas ta déclaration à ta place.

THOMAS: Exactement. Elle prépare. Le comptable, ou toi, vous décidez.

## Ce que le comptable veut vraiment

ÉLISE: Bon, avant de dessiner des rapports, j'ai envie de poser la question à l'envers. Qu'est-ce qu'il veut, le comptable ?

THOMAS: J'en ai parlé avec un ami qui fait ce métier depuis vingt ans. Il m'a répondu en trois mots. Des totaux, du détail, et des sources.

ÉLISE: Vas-y, explique.

THOMAS: Les totaux, c'est ce qu'il reporte dans la déclaration. Le total des dividendes canadiens, le total des intérêts, le gain en capital net de l'année.

ÉLISE: D'accord.

THOMAS: Le détail, c'est ce qui lui permet de vérifier un total quand quelque chose cloche. Chaque vente, chaque dividende, avec sa date et son montant.

ÉLISE: Et les sources ?

THOMAS: C'est d'où vient chaque chiffre. Ce dividende-là, il apparaît sur quel feuillet ? Ce coût d'achat, il sort de quel relevé ? Sans ça, il doit tout reconstituer lui-même.

ÉLISE: Et c'est là que Sharesight est intéressant, non ?

THOMAS: Oui. Sharesight, c'est un service en ligne né en Nouvelle-Zélande, très utilisé en Australie, au Royaume-Uni et au Canada. Et sa grande force, honnêtement, ce n'est pas le graphique de performance. C'est la bibliothèque de rapports.

ÉLISE: Quel genre de rapports ?

THOMAS: Un rapport de revenus imposables, qui liste les dividendes et les intérêts de l'année fiscale. Un rapport des titres vendus, avec le gain ou la perte de chaque vente. Un rapport de toutes les opérations. Et tout s'exporte en tableur ou en P D F.

ÉLISE: Et il y a un truc que les comptables adorent, je crois.

THOMAS: L'accès partagé. Tu peux inviter ton comptable dans ton portefeuille, avec des droits limités, et il consulte lui-même les rapports.

ÉLISE: Ah, mais ça, nous, on ne peut pas le faire.

THOMAS: Non. Et c'est voulu. Chez Sharesight, ton portefeuille vit sur leurs serveurs, et ton comptable s'y connecte. Chez nous, rien ne sort du Mac, donc pas de portail.

ÉLISE: Donc on perd quelque chose.

THOMAS: On perd la commodité du portail, oui. Mais on garde l'idée centrale, qui est la bonne : des rapports prêts à l'emploi, cohérents d'une année à l'autre. Et on la remplace par un objet très simple. Un dossier fiscal annuel, que tu remets toi-même.

ÉLISE: Hmm. Une clé U S B, quoi.

THOMAS: Une clé, un courriel, ou un dépôt sur le portail sécurisé du cabinet. Le moyen, c'est ton choix. Mais le contenu, lui, est propre, complet, et vérifiable.

## Le rapport des revenus de placement

ÉLISE: D'accord, on attaque le premier rapport. Les revenus.

THOMAS: Celui-là, c'est le plus simple en apparence. Et c'est là qu'on trouve le plus d'erreurs.

ÉLISE: Sérieusement ? Additionner des dividendes, ça me paraît facile.

THOMAS: Additionner, oui. Classer, beaucoup moins. Au Canada, un dividende d'une société canadienne n'est pas imposé comme un dividende américain. Les dividendes déterminés sont majorés de trente-huit pour cent dans la déclaration, puis on applique un crédit d'impôt.

ÉLISE: Et le dividende américain ?

THOMAS: Lui, c'est un revenu étranger. Il est imposé au taux normal, mais tu as souvent subi une retenue à la source aux États-Unis, en général quinze pour cent grâce à la convention. Et cette retenue, tu peux la récupérer en partie avec le crédit pour impôt étranger.

ÉLISE: Donc le rapport doit séparer les catégories.

THOMAS: Exactement. Dividendes canadiens déterminés, dividendes canadiens ordinaires, revenus étrangers avec la retenue à côté, intérêts. Et pour les fonds et les F N B, les distributions, qui peuvent mélanger tout ça, plus du gain en capital et du remboursement de capital.

ÉLISE: Attends, attends. Le remboursement de capital, ce n'est pas un revenu ?

THOMAS: Non. Ce n'est pas imposable l'année où tu le reçois. Mais il réduit ton prix de base rajusté. On l'a vu il y a deux épisodes. Donc il ne va pas dans le rapport des revenus, il va dans le registre des lots.

ÉLISE: Et comment l'application connaît la répartition d'une distribution ? Le courtier verse juste un montant.

THOMAS: Bonne question. En cours d'année, elle ne la connaît pas vraiment. La vraie répartition arrive au début de l'année suivante, sur le feuillet T trois, ou le relevé seize au Québec.

ÉLISE: Donc on attend les feuillets.

THOMAS: On attend, et on rapproche. C'est le cœur du rapport, en fait. Pour chaque émetteur, l'application montre deux colonnes. Ce qu'elle a calculé à partir de tes transactions, et ce que dit le feuillet, que tu as importé ou saisi.

ÉLISE: Le feuillet T cinq pour les dividendes et les intérêts, le T trois pour les fonds.

THOMAS: Et leurs équivalents québécois, le relevé trois et le relevé seize. Et quand les deux colonnes ne concordent pas, une ligne orange.

ÉLISE: J'aime bien cette idée. L'application ne prétend pas avoir raison contre le feuillet.

THOMAS: Non, jamais. Le feuillet officiel, c'est ce que l'Agence du revenu reçoit aussi. Si on n'est pas d'accord avec lui, il faut comprendre pourquoi. Souvent, c'est un dividende versé le trente et un décembre et encaissé le deux janvier.

ÉLISE: Ah oui, le classique de fin d'année.

THOMAS: Ou un remboursement de capital que l'émetteur a annoncé tard. Dans les deux cas, l'écart est expliqué, documenté, et le comptable le voit.

ÉLISE: Et les comptes enregistrés, ils apparaissent ?

THOMAS: Dans une section à part, clairement marquée « non imposable ». Ils ne vont pas dans la déclaration, mais le comptable voit qu'on ne les a pas oubliés.

## Le rapport des gains en capital

ÉLISE: Deuxième rapport. Celui que ma comptable a mis quarante minutes à reconstituer.

THOMAS: Le rapport des gains et pertes en capital. Pour chaque vente de l'année dans un compte imposable : le titre, la quantité, la date de vente, le produit de la vente, le prix de base rajusté des titres vendus, les frais, et le gain ou la perte.

ÉLISE: Ça, c'est presque exactement la forme de l'annexe trois au fédéral.

THOMAS: Oui, et de l'annexe G au Québec. On a choisi les colonnes pour qu'on puisse les recopier sans réfléchir. Et en bas, le total, avec la partie incluse dans le revenu.

ÉLISE: La moitié du gain, aujourd'hui.

THOMAS: La moitié, oui. Mais ce taux vit dans le fichier de règles daté, pas dans le code. On en a parlé : il a failli changer récemment, et l'application doit pouvoir suivre sans mise à jour du programme.

ÉLISE: D'accord. Et les pertes ?

THOMAS: Les pertes réduisent les gains de la même année. Et s'il reste une perte nette, elle peut être reportée sur les trois années précédentes ou sur n'importe quelle année future. Donc le rapport montre aussi le solde de pertes reportables, année par année.

ÉLISE: Ça, honnêtement, je n'avais jamais vu ça dans une application grand public.

THOMAS: C'est rare. Et pourtant c'est typiquement le chiffre qu'on oublie d'une année à l'autre.

ÉLISE: Et la perte apparente ? Le piège des trente jours ?

THOMAS: Elle a sa propre colonne. Si tu vends à perte et que tu rachètes le même titre dans les trente jours avant ou après, la perte est refusée et elle s'ajoute au coût des nouveaux titres. Le rapport l'affiche, avec la vente et le rachat liés, pour que le comptable ne la déduise pas par erreur.

ÉLISE: Bon. Et le feuillet du courtier, là-dedans ? Il y a un feuillet pour les ventes aussi, non ?

THOMAS: Le T cinq mille huit, oui. Et au Québec, le relevé dix-huit. Il liste tes ventes de l'année, avec le produit de disposition.

ÉLISE: Donc on rapproche, comme pour les dividendes.

THOMAS: Exactement, mais avec une nuance importante. Sur le T cinq mille huit, la case du coût est souvent vide, ou fausse. Le courtier ne connaît pas toujours ton vrai prix de base, surtout si tu as transféré des titres d'une autre institution.

ÉLISE: Ah, ça m'est arrivé ! J'ai transféré des actions d'une banque à un courtier en ligne, et le nouveau courtier affichait un coût complètement délirant.

THOMAS: Classique. Il avait pris la valeur au jour du transfert, sans doute. Et si tu recopies ce chiffre, tu paies de l'impôt sur un gain qui n'existe pas. Ou tu en oublies un.

ÉLISE: Donc on rapproche le produit, mais pas le coût.

THOMAS: On rapproche le produit, qui doit concorder au dollar près. Et pour le coût, l'application montre son propre prix de base, avec à côté celui du courtier s'il existe, et la mention « source : registre des lots de l'application ». Le comptable sait d'où vient chaque chiffre.

ÉLISE: Et en cas de grosse différence ?

THOMAS: Le rapport ouvre une petite fiche d'explication. Tel achat de telle date, tel transfert, tel remboursement de capital qui a réduit le coût. C'est là que tout le travail des épisodes précédents paie.

## Les actifs étrangers et les deux pays

ÉLISE: Troisième rapport. On en a parlé hier, mais j'imagine qu'il revient ici.

THOMAS: Le formulaire T onze trente-cinq. Si le coût total de tes biens étrangers dépasse cent mille dollars à un moment quelconque de l'année, tu dois le déclarer.

ÉLISE: Et ça, c'est un calcul que personne ne fait de tête.

THOMAS: Personne. Parce que c'est le coût, pas la valeur, et que c'est « à un moment quelconque », pas au trente et un décembre. Donc l'application calcule le coût total chaque jour de l'année, en dollars canadiens, et trouve le maximum.

ÉLISE: Attends. Mes actions Apple dans mon compte au Canada, c'est un bien étranger ?

THOMAS: Oui, des actions d'une société étrangère, même détenues chez un courtier canadien, comptent. Par contre, un F N B canadien qui détient des actions américaines, non. C'est le genre de distinction que les gens ratent.

ÉLISE: D'accord. Et dans ton calcul, les comptes enregistrés ?

THOMAS: Exclus. Les biens dans un R E E R ou un C E L I ne comptent pas pour ce formulaire. Le rapport le dit en toutes lettres, pour éviter la panique.

ÉLISE: Et mon P E A ? Il est bien étranger, lui.

THOMAS: Lui, oui, totalement. Il compte dans le coût. Et selon le montant total, le rapport prépare soit la méthode simplifiée, par catégorie de biens, soit le détail par bien, avec le pays, le revenu de l'année et le gain réalisé.

ÉLISE: Et le côté français ?

THOMAS: Pour toi, résidente du Canada, il reste surtout les revenus de source française, si tu en as. Le rapport fait une section par pays, avec les montants dans la devise d'origine et en dollars, au taux de chaque jour.

ÉLISE: Et la retenue prélevée en France ?

THOMAS: Elle va dans une petite annexe, avec le crédit pour impôt étranger. Le comptable remplit le formulaire T deux mille deux cent neuf à partir de là.

ÉLISE: J'aime bien cette idée que chaque chiffre a une étiquette.

THOMAS: C'est vraiment le fil de l'épisode. Un chiffre sans source, le comptable doit le refaire. Un chiffre avec sa source, il le vérifie en deux secondes.

## Le format de l'export

ÉLISE: Bon. On a trois rapports. Maintenant, à quoi ressemble concrètement le fameux dossier ?

THOMAS: C'est un dossier, au sens le plus simple. Et dedans, trois couches.

ÉLISE: Trois couches ?

THOMAS: La première, c'est un P D F de synthèse. Quelques pages, lisibles par un humain. Une page de garde avec l'année, la personne, la liste des comptes. Puis une page par rapport, avec les totaux à reporter et les points d'attention en tête.

ÉLISE: Les fameuses lignes orange.

THOMAS: Exactement. Le comptable commence par ce qui demande son jugement, pas par cent lignes qui concordent.

ÉLISE: Et la deuxième couche ?

THOMAS: Le détail, en fichiers C S V. Un par rapport. Une ligne par opération, avec des colonnes stables d'une année à l'autre, documentées dans un petit fichier « lisez-moi ».

ÉLISE: Pourquoi du C S V et pas un classeur Excel bien formaté ?

THOMAS: Parce que le C S V s'ouvre partout, dans Excel, dans Numbers, dans le logiciel d'impôt du cabinet. Et il ne contient rien d'autre que des données. Pas de macro, pas de formule cachée.

ÉLISE: Hmm, je ne suis pas complètement d'accord. Pour beaucoup de comptables, un classeur avec des onglets, c'est plus confortable.

THOMAS: Tu as raison, et on peut offrir les deux. Le C S V reste la référence, et on génère un classeur en option. Mais si un jour il y a un doute, c'est le C S V qui fait foi.

ÉLISE: D'accord, ça me va. Et la troisième couche ?

THOMAS: La note de méthode. C'est la couche que personne ne fait, et c'est celle qui inspire confiance. Elle dit comment les chiffres ont été calculés.

ÉLISE: Par exemple ?

THOMAS: Méthode du coût moyen pour le prix de base, comme le veut la règle canadienne pour des titres identiques. Taux de change de la Banque du Canada, à la date de chaque opération. Version du fichier de règles fiscales utilisé. Date de la dernière importation de chaque compte.

ÉLISE: Et comment le comptable sait que personne n'a modifié le C S V entre-temps ?

THOMAS: Bonne question. Le dossier contient une empreinte de chaque fichier, un peu comme une signature numérique simplifiée. Si l'année suivante tu rouvres le dossier, l'application te dit s'il est identique à ce qu'elle a produit.

ÉLISE: Et l'année suivante ?

THOMAS: Le dossier reste figé dans l'application. Si tu corriges une transaction de l'an dernier après coup, elle ne réécrit pas l'ancien dossier. Elle te propose une version corrigée, avec la liste des différences.

ÉLISE: Ah, ça, c'est malin. Comme une déclaration modifiée.

THOMAS: Exactement l'idée. On ne perd jamais la trace de ce qui a été remis.

## Le seul moment où les données sortent

ÉLISE: Bon, il y a un truc qui me chatouille depuis le début.

THOMAS: Je m'en doutais.

ÉLISE: Toute la série, on répète que rien ne sort du Mac. Et là, on fabrique un dossier avec tout mon patrimoine dedans, pour le donner à quelqu'un.

THOMAS: Oui. Et il faut le dire honnêtement : c'est le seul moment où des données quittent l'application. Mais elles ne la quittent que par ton geste, jamais toute seule.

ÉLISE: C'est-à-dire ?

THOMAS: L'application n'envoie rien. Elle n'a même pas le droit réseau, on le verra dans l'épisode sur le bac à sable. Elle écrit un dossier là où tu lui dis. Ensuite, ce que tu en fais, c'est toi qui décides.

ÉLISE: D'accord, mais on peut quand même limiter la casse.

THOMAS: Absolument. D'abord, le principe du minimum. Le dossier ne contient que ce qui sert à la déclaration de l'année. Pas ta valeur nette, pas tes objectifs, pas tes projections de retraite.

ÉLISE: Ah oui, ma comptable n'a pas besoin de savoir combien j'ai mis de côté pour mon voyage au Japon.

THOMAS: Exactement. Ensuite, le masquage. Les numéros de compte sont tronqués, on ne garde que les quatre derniers chiffres, ce qui suffit pour les retrouver sur les feuillets.

ÉLISE: Et le chiffrement ?

THOMAS: En option, le dossier est emballé dans une archive chiffrée par mot de passe. Et l'application te conseille de transmettre le mot de passe par un autre canal. Par téléphone, par exemple.

ÉLISE: Pas dans le même courriel, quoi.

THOMAS: Surtout pas. C'est l'erreur la plus courante. Et dernière chose : l'application garde un journal des exports. Quel dossier, quel jour, quel contenu. Comme ça, tu sais toujours ce qui est sorti.

ÉLISE: Et l'IA, dans tout ça ? On a un moteur de recommandation, il sert à quelque chose ici ?

THOMAS: Il a deux rôles, et ils sont modestes. Le premier, c'est la liste de contrôle avant l'export. Le moteur de règles, déterministe, vérifie qu'il ne manque rien.

ÉLISE: Genre ?

THOMAS: Genre : tu as reçu des dividendes de ce F N B, mais aucun feuillet T trois n'est importé. Ou : tu as un compte qui n'a pas été mis à jour depuis octobre. Ou : le seuil du T onze trente-cinq est dépassé et aucune information n'est saisie pour le P E A.

ÉLISE: Et le deuxième rôle ?

THOMAS: Le modèle de langage local rédige un brouillon de lettre d'accompagnement pour le comptable. « Voici mon dossier pour l'année, trois points demandent votre avis, voici lesquels. »

ÉLISE: Mais il ne calcule rien.

THOMAS: Rien. C'est la règle qu'on a posée dès le début. Chaque chiffre de la lettre est inséré par le moteur, à partir des rapports, pas inventé par le modèle. Le modèle s'occupe des phrases, le moteur s'occupe des nombres.

ÉLISE: Et je relis avant d'envoyer.

THOMAS: Toujours. C'est un brouillon, pas un envoi.

## Un exemple concret : le dossier d'Élise

ÉLISE: Bon, on fait l'exercice ? Mon dossier à moi, pour l'année qui se termine.

THOMAS: Allez. Raconte-moi ce que tu as.

ÉLISE: Un compte non enregistré chez un courtier en ligne, avec quelques actions canadiennes, des actions Apple, et deux F N B. Un C E L I. Un R E E R. Et le P E A en France.

THOMAS: D'accord. Tu ouvres l'application en février, tu cliques sur « préparer l'année fiscale ». Première chose : la liste de contrôle.

ÉLISE: Et elle me dit quoi ?

THOMAS: Disons qu'elle te dit trois choses. Le feuillet T trois d'un des deux F N B n'est pas encore importé. Le P E A n'a pas été mis à jour depuis septembre. Et le seuil du T onze trente-cinq est dépassé, à cause du P E A et des actions Apple.

ÉLISE: Ah. Donc j'attends le feuillet, et j'importe mon relevé français.

THOMAS: Voilà. Mi-mars, tu as tout. Tu relances la préparation. Le rapport des revenus sort, avec une seule ligne orange.

ÉLISE: Laquelle ?

THOMAS: Un dividende canadien versé fin décembre, que ton courtier a encaissé en janvier. Le feuillet T cinq le met dans l'année qui se termine, l'application l'avait mis dans la suivante. Tu cliques, tu choisis « suivre le feuillet », et c'est réglé.

ÉLISE: D'accord. Et mes ventes ?

THOMAS: Tu as vendu une partie de tes actions Apple en mai, avec un beau gain. Et un des F N B en novembre, à perte.

ÉLISE: Et je l'ai racheté deux semaines plus tard, je m'en souviens. Parce qu'il était remonté.

THOMAS: Eh bien voilà ta perte apparente. Le rapport la signale : perte refusée, ajoutée au coût des titres rachetés. Ton gain net de l'année, c'est donc le gain sur Apple, sans la perte du F N B.

ÉLISE: Aïe. Bon, au moins, je le sais avant ma comptable.

THOMAS: Et pour Apple, le produit de la vente concorde avec le T cinq mille huit. Mais le coût du courtier est faux, parce que tu avais transféré ces actions de ta banque.

ÉLISE: Mon histoire de tout à l'heure.

THOMAS: Exactement. L'application garde son prix de base, celui du registre des lots, et la fiche d'explication montre les achats d'origine, avec les taux de change de l'époque.

ÉLISE: Et le P E A ?

THOMAS: Il apparaît dans trois endroits. Dans le rapport des revenus, pour les dividendes reçus à l'intérieur, imposables au Canada comme on l'a vu hier. Dans le rapport des gains, pour les deux ventes faites dedans. Et dans l'annexe des biens étrangers.

ÉLISE: Et ensuite ?

THOMAS: Tu exportes. Le dossier contient le P D F de six pages, quatre fichiers C S V, la note de méthode, les empreintes. Tu choisis l'archive chiffrée. Et le brouillon de lettre dit : « Trois points pour vous : la perte apparente de novembre, le coût des actions Apple transférées, et le traitement du P E A. »

ÉLISE: Et ma comptable, elle met combien de temps ?

THOMAS: Je ne vais pas te promettre un chiffre. Mais elle ne passe plus quarante minutes à trier. Elle passe son temps sur les trois questions qui demandent vraiment son expertise.

ÉLISE: C'est exactement ce pour quoi je la paie, en fait.

THOMAS: Voilà. Le logiciel fait le tri, l'humain fait le jugement.

## Conclusion

ÉLISE: Bon, on résume ?

THOMAS: On résume.

ÉLISE: Un : le comptable veut des totaux, du détail et des sources. Sharesight l'a bien compris avec sa bibliothèque de rapports. On garde l'idée, sans le portail en ligne : un dossier fiscal annuel que tu remets toi-même.

THOMAS: Deux : le rapport des revenus classe chaque dollar dans la bonne catégorie, et le rapproche des feuillets T cinq, T trois et de leurs équivalents québécois. En cas d'écart, une ligne orange et une explication.

ÉLISE: Trois : le rapport des gains en capital suit la forme des annexes, avec la perte apparente, les pertes reportables et la date de règlement. Le produit doit concorder avec le T cinq mille huit, mais le coût vient du registre des lots.

THOMAS: Quatre : les biens étrangers, avec le maximum du coût sur l'année pour le T onze trente-cinq, les sections par pays et les retenues pour le crédit d'impôt étranger.

ÉLISE: Cinq : le dossier a trois couches. Une synthèse en P D F, le détail en C S V, et une note de méthode. Avec des empreintes, et des versions figées d'une année à l'autre.

THOMAS: Et six : c'est le seul moment où des données sortent, et seulement par ton geste. Minimum nécessaire, numéros masqués, archive chiffrée, journal des exports. L'IA vérifie et rédige, mais ne calcule jamais.

ÉLISE: Et le message à retenir ?

THOMAS: Un chiffre sans source, ton comptable doit le refaire. Un chiffre avec sa source, il le vérifie. Toute la valeur du dossier est là.

ÉLISE: Parfait. Et demain ?

THOMAS: Demain, épisode dix-neuf. On arrête de regarder en arrière, et on regarde devant : les projections financières. Les grandes étapes de la vie, les scénarios, l'inflation. Avec ce qu'on peut apprendre de ProjectionLab.

ÉLISE: Enfin un épisode où on parle de l'avenir. Merci de nous avoir écoutés.

THOMAS: À demain, dans Coffre-Fort.

ÉLISE: À demain !
