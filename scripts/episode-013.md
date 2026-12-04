# Coffre-Fort — Épisode 13 : Le détecteur de frais, RFG, courtage et coût réel sur vingt ans

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 20 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Hier, on est montés au grenier, comme je disais : on a analysé le portefeuille. L'allocation, la géographie, les secteurs, et on a ouvert les F N B pour voir ce qu'il y avait vraiment dedans.

ÉLISE: Et on a fini sur une phrase que j'aime bien : le nombre de fonds ne dit rien de la diversification.

THOMAS: Exactement. Et aujourd'hui, on reste dans le grenier, mais on cherche les fuites.

ÉLISE: Les fuites ?

THOMAS: Les fuites d'argent. Les frais. L'argent qui sort de ton portefeuille tous les jours, sans bruit, sans jamais apparaître comme une ligne sur ton relevé.

ÉLISE: Attends, attends. Sans jamais apparaître ? Je reçois quand même des relevés avec des frais dessus.

THOMAS: Tu en vois certains, oui. Mais le plus gros, souvent, tu ne le vois pas. Et c'est tout le sujet de l'épisode treize : construire un détecteur de frais.

ÉLISE: Et l'inspiration, cette fois, c'est Finary, je crois.

THOMAS: Oui. Finary a beaucoup popularisé cette idée d'un scanner de frais : l'application regarde tes placements et te dit combien ils te coûtent par an, et combien ça représente sur vingt ou trente ans. Et franchement, l'effet est saisissant quand on le voit la première fois.

ÉLISE: Sauf que Finary se connecte à tes comptes pour faire ça.

THOMAS: Voilà. Et nous, on veut le même effet, le même « ah oui, quand même », mais sans aucune connexion, sans que rien ne quitte le Mac.

ÉLISE: Bon. Alors on commence par le plus gros, j'imagine. Le fameux R F G.

## Le RFG, le frais qu'on ne voit jamais

THOMAS: Le R F G, le ratio des frais de gestion. C'est le pourcentage de l'actif d'un fonds qui sert à payer son fonctionnement chaque année.

ÉLISE: Donc si mon fonds a un R F G de deux pour cent, je paie deux pour cent par année.

THOMAS: Oui. Mais personne ne t'envoie de facture. C'est ça, le piège.

ÉLISE: Comment ça ?

THOMAS: Les frais sont prélevés directement dans le fonds, un tout petit peu chaque jour. La valeur de la part est calculée après les frais. Donc quand tu regardes ton relevé, tu vois une valeur, et les frais ont déjà été retirés. Ils sont fondus dans le rendement.

ÉLISE: Ah. Donc si mon fonds a fait quatre pour cent cette année, en fait, il a peut-être fait six avant les frais.

THOMAS: C'est ça. Et toi, tu vois juste quatre. Tu n'as jamais l'impression de payer quoi que ce soit.

ÉLISE: C'est un peu sournois, quand même.

THOMAS: Je ne dirais pas sournois, c'est légal et c'est écrit dans les documents. Mais c'est invisible au quotidien, ça, oui.

ÉLISE: Et qu'est-ce qu'il y a dedans, exactement, ce ratio ?

THOMAS: Au Canada, il regroupe les frais de gestion du gestionnaire, les frais d'exploitation du fonds, et les taxes, la T P S ou la T V H selon la province. Et pour beaucoup de fonds communs vendus en succursale, il y a aussi dedans ce qu'on appelle la commission de suivi.

ÉLISE: La commission de suivi, c'est quoi ?

THOMAS: C'est une part des frais qui est reversée chaque année au courtier ou au représentant qui t'a vendu le fonds. Ça peut aller jusqu'à un pour cent par année pour certains fonds d'actions.

ÉLISE: Un pour cent juste pour ça ?

THOMAS: Dans certains cas, oui. Et en échange, normalement, tu as du conseil. Mais on va revenir là-dessus, parce que c'est un vrai débat.

ÉLISE: D'accord. Et le R F G, c'est tout ?

THOMAS: Presque. Il y a un deuxième chiffre que les gens oublient : le ratio des frais d'opérations. Ce sont les frais de courtage que le fonds paie lui-même quand il achète et vend des titres. Dans l'Aperçu du fonds, au Canada, les deux sont additionnés pour donner le total des frais du fonds.

ÉLISE: Et ça représente beaucoup ?

THOMAS: Pour un fonds indiciel, presque rien, quelques centièmes de pour cent. Pour un fonds géré activement qui achète et vend beaucoup, ça peut monter un peu plus. Ce n'est jamais énorme, mais ça s'ajoute.

ÉLISE: Donne-moi des ordres de grandeur, parce que là, je n'ai aucune idée de ce qui est cher et de ce qui ne l'est pas.

THOMAS: Alors, en gros, et ça bouge avec les années. Un fonds commun d'actions classique vendu au Canada avec commission de suivi, on est souvent entre un et demi et deux et demi pour cent. Un F N B indiciel large, on est souvent entre cinq centièmes et un quart de pour cent. Et un F N B tout-en-un, qui regroupe plusieurs indices, on tourne souvent autour de deux dixièmes de pour cent.

ÉLISE: Donc un facteur dix entre les deux.

THOMAS: Parfois plus. Et c'est là que le détecteur devient intéressant.

## Les autres frais : courtage, change, compte et conseil

ÉLISE: Bon, le R F G, j'ai compris. Mais tu disais tout à l'heure qu'il y avait d'autres frais. Lesquels ?

THOMAS: Il y en a plusieurs familles. La première, la plus visible, ce sont les frais de courtage : ce que tu paies quand tu achètes ou vends un titre.

ÉLISE: Ça, je pensais que c'était fini. Plein de courtiers sont à zéro commission maintenant.

THOMAS: Beaucoup, oui. Mais pas tous, et pas sur tout. Certains courtiers facturent encore une dizaine de dollars par transaction, d'autres sont gratuits pour les F N B mais pas pour les actions, ou pas pour les options.

ÉLISE: Et dix dollars, honnêtement, ce n'est pas grand-chose.

THOMAS: Ça dépend. Si tu investis cinquante mille dollars d'un coup, c'est rien. Si tu achètes pour cent dollars chaque semaine, dix dollars, c'est dix pour cent de chaque achat.

ÉLISE: Ah oui, vu comme ça.

THOMAS: La deuxième famille, celle que presque personne ne voit : la conversion de devises.

ÉLISE: Ah, ça, je me suis fait avoir.

THOMAS: Raconte.

ÉLISE: J'ai acheté des actions américaines dans mon compte, et le courtier a converti mes dollars canadiens automatiquement. Je n'ai vu aucun frais. Mais quand j'ai comparé le taux avec celui du jour, il y avait un écart.

THOMAS: Voilà. Beaucoup de courtiers ne facturent pas de frais de conversion explicites, ils prennent un écart sur le taux. Souvent autour d'un et demi à deux et demi pour cent selon les maisons. Et ça s'applique à l'aller, puis au retour.

ÉLISE: Donc si je convertis vingt mille dollars à un et demi pour cent, c'est…

THOMAS: Trois cents dollars. À l'aller. Et autant au retour si tu reconvertis.

ÉLISE: Sérieusement ? Pour un clic ?

THOMAS: Pour un clic. Et sur ton relevé, tu ne verras jamais « trois cents dollars de frais ». Tu verras juste un taux de change.

ÉLISE: D'accord. Et ensuite ?

THOMAS: Troisième famille : les frais de compte. Des frais annuels d'administration, par exemple sur un R E E R autogéré quand le solde est sous un certain seuil, des frais de transfert quand tu changes d'institution, des frais d'inactivité.

ÉLISE: Ça, au moins, c'est sur le relevé.

THOMAS: Oui, c'est en général une vraie transaction. Donc c'est facile à détecter, on y reviendra. Et quatrième famille : les frais de conseil ou de gestion. Un conseiller qui facture un pourcentage de l'actif, souvent autour d'un pour cent par an. Ou un gestionnaire en ligne, un robot-conseiller, qui facture souvent entre quatre et sept dixièmes de pour cent, en plus du R F G des F N B qu'il utilise.

ÉLISE: Et tu mets la retenue d'impôt étrangère là-dedans ? Les quinze pour cent sur les dividendes américains ?

THOMAS: Bonne question. Je ne la mettrais pas dans les frais, c'est de l'impôt. Mais je la mettrais dans le même tableau, dans une catégorie à part, « frottements fiscaux ». Parce que pour toi, c'est aussi de l'argent qui ne revient pas.

ÉLISE: Je ne suis pas complètement d'accord. Si tu mélanges impôts et frais, les gens vont croire qu'ils se font voler par leur banque.

THOMAS: C'est juste. Donc catégorie séparée, clairement étiquetée, et jamais additionnée aux frais sans le dire. Ça me va.

ÉLISE: Bon, on avance.

## L'effet composé, ou pourquoi deux pour cent n'est pas un petit chiffre

ÉLISE: Maintenant, la partie qui fait peur. Le coût sur vingt ans.

THOMAS: Oui. Parce que deux pour cent, dit comme ça, ça sonne petit. C'est le genre de chiffre qu'on accepte sans réfléchir.

ÉLISE: Ben oui. Deux pour cent, c'est rien.

THOMAS: Alors, prends un truc tout bête. Tu as cent mille dollars. Tu les places vingt ans, avec un rendement de six pour cent par année avant frais. C'est une hypothèse, hein, pas une promesse.

ÉLISE: D'accord.

THOMAS: Sans aucun frais, au bout de vingt ans, tu as environ trois cent vingt mille dollars.

ÉLISE: Joli.

THOMAS: Avec deux dixièmes de pour cent de frais, donc un F N B indiciel bon marché, tu as environ trois cent neuf mille.

ÉLISE: Onze mille de moins. Ça va.

THOMAS: Avec un pour cent de frais, tu as environ deux cent soixante-cinq mille.

ÉLISE: Hmm.

THOMAS: Et avec deux pour cent de frais, tu as environ deux cent dix-neuf mille.

ÉLISE: Attends. Cent mille dollars de moins ?

THOMAS: Un peu plus de cent mille dollars de moins que sans frais. Et environ quatre-vingt-dix mille de moins qu'avec le F N B à deux dixièmes.

ÉLISE: Mais c'est énorme. C'est presque autant que la mise de départ.

THOMAS: Et regarde autrement : sans frais, tu gagnes environ deux cent vingt mille dollars. Avec deux pour cent de frais, tu en gagnes environ cent dix-neuf mille. Les frais ont mangé près de la moitié de ce que ton argent a produit.

ÉLISE: La moitié. Pour deux pour cent.

THOMAS: C'est l'effet composé, à l'envers. Les frais ne prennent pas seulement deux pour cent chaque année. Ils prennent aussi tout ce que ces deux pour cent auraient rapporté ensuite, pendant toutes les années suivantes.

ÉLISE: D'accord, là je comprends pourquoi Finary met ça en grand sur l'écran.

THOMAS: Et c'est pour ça que notre détecteur doit afficher trois chiffres, pas un seul. Le coût cette année, en dollars. Le coût cumulé sur un horizon choisi, vingt ans par défaut. Et le manque à gagner, c'est-à-dire l'écart avec la même valeur placée à un niveau de frais de référence.

ÉLISE: En dollars, pas en pour cent.

THOMAS: En dollars. Les pour cent, notre cerveau les lit mal. Deux pour cent, ça passe. Trois mille dollars par an, ça ne passe pas.

ÉLISE: Mais attention, tu disais toi-même que six pour cent, c'est une hypothèse.

THOMAS: Absolument. Donc l'hypothèse est affichée à côté du résultat, modifiable, et l'application montre aussi ce que ça donne à quatre et à huit pour cent. L'ordre de grandeur reste le même, et c'est ça le message.

## Trouver les chiffres sans aucune connexion

ÉLISE: Bon, c'est très bien tout ça, mais concrètement. Finary connaît le R F G de tes fonds parce qu'il va le chercher dans une base de données. Nous, on ne se connecte à rien. Comment on le trouve ?

THOMAS: C'est le vrai défi, oui. Et la réponse ressemble à celle de l'épisode d'hier pour la composition des F N B : c'est l'utilisateur qui apporte le document, et l'application fait tout le reste en local.

ÉLISE: Quel document ?

THOMAS: Au Canada, chaque fonds commun a un document de quelques pages appelé l'Aperçu du fonds, et chaque F N B a un Aperçu du F N B. C'est obligatoire, c'est standardisé, et dedans, il y a une section sur les frais, avec le R F G, le ratio des frais d'opérations, et la commission de suivi s'il y en a.

ÉLISE: Et c'est en P D F.

THOMAS: En P D F. Tu le télécharges toi-même sur le site de l'émetteur, ou ton conseiller te le remet. Tu le glisses dans l'application, et on réutilise ce qu'on a construit à l'épisode quatre : extraction du texte, reconnaissance de texte locale si c'est une image, avec Vision sur le Mac.

ÉLISE: Et l'application trouve le bon chiffre dans la page ?

THOMAS: Comme le document est standardisé, oui, la plupart du temps. On cherche la section des frais, on repère les pourcentages qui suivent les bons libellés. Et surtout, on montre à l'utilisateur ce qu'on a trouvé, avec un extrait du document, et il confirme.

ÉLISE: Pourquoi faire confirmer ? Si c'est automatique…

THOMAS: Parce qu'une erreur de lecture, un zéro virgule vingt-cinq lu comme deux virgule cinq, et ton détecteur crie au scandale pour rien. Ou l'inverse. Un chiffre de frais, c'est un chiffre qu'on vérifie une fois, et ensuite il est enregistré avec sa source et sa date.

ÉLISE: Et si on n'a pas le document ?

THOMAS: Saisie manuelle. Un champ, un pourcentage, et la date. C'est trente secondes par fonds, et la plupart des gens ont moins de dix fonds.

ÉLISE: D'accord. Et les frais de courtage ?

THOMAS: Ça, c'est plus facile. Ils sont dans les transactions que tu importes. Les fichiers O F X ont même des champs prévus pour la commission et les frais. Dans un C S V de courtier, il y a souvent une colonne. Le détecteur additionne simplement ce qui est déjà dans ta base.

ÉLISE: Et le change ? Là, il n'y a pas de colonne « écart caché ».

THOMAS: Non. Là, il faut un taux de référence. La Banque du Canada publie des taux de change quotidiens, et on peut télécharger un fichier de ces taux sur son site. L'utilisateur l'importe à la main, ou alors on passera par le module optionnel et isolé dont on parlera à l'épisode quinze.

ÉLISE: Et ensuite ?

THOMAS: Ensuite, pour chaque transaction de conversion, on compare le taux que le courtier t'a appliqué au taux de référence du même jour. L'écart, multiplié par le montant, donne une estimation du coût de la conversion.

ÉLISE: Une estimation, parce que le taux de référence n'est pas exactement un taux auquel on peut acheter.

THOMAS: Exactement. C'est un taux indicatif. Donc l'application dit « environ », et elle explique pourquoi. Mais quand tu vois que tes conversions de l'année t'ont coûté environ six cents dollars, l'approximation suffit largement pour te faire réagir.

ÉLISE: Et les frais de compte ?

THOMAS: Ce sont des transactions, elles passent par la catégorisation de l'épisode cinq. Une règle les étiquette « frais », et le détecteur les ramasse. Rien de magique.

ÉLISE: Une question de vie privée, quand même. Télécharger l'Aperçu du fonds sur le site de l'émetteur, ça dit à l'émetteur que je détiens ce fonds, non ?

THOMAS: Ça lui dit que quelqu'un a consulté ce document, depuis ton navigateur. C'est toi qui fais la démarche, comme tu consulterais n'importe quelle page. L'application, elle, n'envoie rien, ne sait même pas aller sur Internet. C'est la différence entre lire le journal et donner ta liste d'achats au journal.

## Le détecteur dans l'application : règles et IA locale

ÉLISE: Bon. On a les chiffres. Maintenant, à quoi ressemble le détecteur à l'écran ?

THOMAS: Une page « Frais », avec en haut un chiffre : ce que ton patrimoine t'a coûté en frais sur les douze derniers mois, en dollars. Puis le détail par famille : frais des fonds, courtage, change, frais de compte, conseil. Et à côté, la catégorie à part des frottements fiscaux.

ÉLISE: Et le coût sur vingt ans ?

THOMAS: Juste en dessous, avec l'hypothèse de rendement bien visible. Et une liste des placements triés par coût annuel en dollars, pas par pourcentage.

ÉLISE: Pourquoi en dollars ?

THOMAS: Parce qu'un fonds à deux pour cent sur mille dollars, c'est vingt dollars par an. Un fonds à un pour cent sur deux cent mille dollars, c'est deux mille. Le deuxième est moins cher en pourcentage, mais c'est lui qui compte.

ÉLISE: Logique. Et le moteur de recommandation, là-dedans ?

THOMAS: Le moteur de règles, d'abord. Des règles simples, déterministes, que tu peux lire. Par exemple : un fonds dont les frais totaux dépassent un seuil que tu as choisi, un pour cent par défaut. Des frais de courtage qui dépassent un certain pourcentage des montants achetés. Des conversions de devises fréquentes dans les deux sens.

ÉLISE: Le classique : je convertis en dollars américains, j'achète, je revends, je reconvertis.

THOMAS: Voilà. Ou des frais annuels de compte qui reviennent sur un compte presque vide. Chaque règle produit un constat, avec les chiffres, et le calcul qu'il y a derrière.

ÉLISE: Et c'est là que tu me dis « vends tout et achète des F N B » ?

THOMAS: Non. Et c'est important. L'application ne fait pas de conseil financier personnalisé. Elle dit : « Ce fonds te coûte environ trois mille dollars par an. Des fonds de même catégorie existent avec des frais beaucoup plus bas. Voici des questions à poser. » Elle ne te dit pas quoi vendre.

ÉLISE: Quelles questions ?

THOMAS: Par exemple : quelle part de ces frais rémunère le conseil ? Quels services est-ce que je reçois en échange ? Y a-t-il des frais de sortie si je change ? Est-ce qu'une vente déclencherait un gain en capital imposable ? Parce que dans un compte non enregistré, changer de fonds peut coûter de l'impôt tout de suite.

ÉLISE: Ah oui, ça, c'est un bon garde-fou. Et l'IA locale ?

THOMAS: Le modèle de langage sur l'appareil a deux rôles. Il aide à lire les documents, par exemple quand un Aperçu du fonds est mal mis en page. Et il rédige l'explication en langage simple à partir des constats du moteur de règles.

ÉLISE: Mais il ne calcule rien.

THOMAS: Il ne calcule rien. Tous les chiffres viennent du code, déterministe, testé. Le modèle reçoit les chiffres déjà calculés, et on vérifie que chaque nombre de son texte correspond à un nombre fourni. S'il en invente un, le texte est rejeté et on affiche l'explication standard. On en parlera en détail à l'épisode vingt-huit sur les garde-fous.

ÉLISE: D'accord. Et maintenant, mon désaccord du jour.

THOMAS: Vas-y.

ÉLISE: Je trouve qu'on parle des frais comme si c'était toujours du gaspillage. Mais il y a des gens pour qui un bon conseiller vaut largement un pour cent. Quelqu'un qui l'empêche de tout vendre en panique pendant un krach, qui l'aide pour sa succession, ses impôts…

THOMAS: Je suis d'accord avec toi. Et c'est pour ça que le détecteur ne juge pas. Il rend visible. Payer pour du conseil, c'est un choix légitime. Payer sans le savoir, c'est ça le problème.

ÉLISE: Payer en connaissance de cause. J'aime bien.

THOMAS: Et d'ailleurs, l'application peut afficher la part conseil séparément, quand on la connaît, pour que tu puisses mettre un prix sur le service et te demander s'il le vaut.

ÉLISE: Une dernière chose. J'ai lu que les règles canadiennes sur les relevés évoluent, non ?

THOMAS: Oui. Depuis des années, les rapports annuels montrent déjà en dollars ce que le courtier touche, dont les commissions de suivi. Et de nouvelles règles sur la déclaration du coût total vont plus loin, en ajoutant aussi les frais des fonds eux-mêmes, avec de premiers rapports annuels qui couvrent l'année deux mille vingt-six.

ÉLISE: Donc le détecteur deviendra inutile ?

THOMAS: Au contraire. On pourra importer ce rapport, et comparer son total avec notre propre calcul. Si les deux concordent, tant mieux. Sinon, il y a quelque chose à comprendre. Et le rapport ne fera jamais la projection sur vingt ans, ni la comparaison entre tes comptes de plusieurs institutions.

## Un exemple concret : le portefeuille de Julie

ÉLISE: On prend un exemple ?

THOMAS: On prend un exemple. Julie, quarante-cinq ans, cent cinquante mille dollars dans des fonds communs achetés à sa banque il y a des années. Elle ne sait pas trop ce qu'elle paie.

ÉLISE: Comme beaucoup de monde.

THOMAS: Elle importe ses relevés, glisse les Aperçus de ses quatre fonds dans l'application, confirme les chiffres. Le total des frais des fonds tourne autour de deux virgule un pour cent.

ÉLISE: Ce qui donne, en dollars ?

THOMAS: Environ trois mille cent cinquante dollars par an. Et la page « Frais » affiche ce chiffre en grand.

ÉLISE: Ouf. Elle ne s'en doutait pas, j'imagine.

THOMAS: Non, parce qu'elle n'a jamais vu de facture. Ensuite, l'application montre la projection. Avec six pour cent avant frais sur vingt ans, sans nouvelles cotisations, ses cent cinquante mille deviennent environ trois cent vingt-deux mille.

ÉLISE: Ce n'est pas mal.

THOMAS: Non. Mais à titre de comparaison, avec des frais d'un quart de pour cent, le même montant deviendrait environ quatre cent cinquante-neuf mille.

ÉLISE: Plus de cent trente mille dollars d'écart.

THOMAS: Environ cent trente-six mille. Et l'application précise bien : c'est une comparaison avec un niveau de frais de référence, pas une recommandation de produit, et le rendement futur est inconnu.

ÉLISE: Et le moteur de règles, qu'est-ce qu'il lui dit ?

THOMAS: Trois constats. Un : les quatre fonds dépassent son seuil d'un pour cent. Deux : une partie des frais est une commission de suivi, donc elle paie pour du conseil, et elle peut se demander si elle en reçoit. Trois : deux de ses fonds sont dans un compte non enregistré, donc un changement éventuel pourrait déclencher de l'impôt, à vérifier avant toute décision.

ÉLISE: Et l'IA, elle, rédige un résumé de tout ça en trois paragraphes, en langage simple.

THOMAS: Voilà. Et Julie arrive à son prochain rendez-vous avec sa conseillère avec des questions précises, des chiffres en dollars, et le document d'origine de chaque chiffre.

ÉLISE: C'est ça qui me plaît. Elle n'a pas besoin de devenir experte. Elle a juste besoin de savoir quoi demander.

THOMAS: Et rien n'est sorti de son Mac. Ni ses montants, ni ses fonds, ni le nom de sa banque.

ÉLISE: Et si elle décide de garder ses fonds, très bien aussi.

THOMAS: Très bien aussi. En connaissance de cause.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : le R F G est prélevé dans le fonds, tous les jours, sans facture. Il est invisible sur ton relevé, mais il est bien réel, et il faut y ajouter le ratio des frais d'opérations.

ÉLISE: Deux : il y a d'autres familles de frais. Le courtage, l'écart sur la conversion de devises, les frais de compte, et les frais de conseil. Et à part, clairement séparés, les frottements fiscaux comme la retenue d'impôt étrangère.

THOMAS: Trois : l'effet composé. Deux pour cent par an sur vingt ans peuvent manger près de la moitié de ce que ton argent produit. D'où l'affichage en dollars, avec l'hypothèse de rendement toujours visible.

ÉLISE: Quatre : tout se trouve sans connexion. L'Aperçu du fonds que tu télécharges toi-même, la lecture locale du document avec confirmation, les transactions importées, et un fichier de taux de référence pour estimer le coût du change.

THOMAS: Et cinq : un moteur de règles qui fait des constats chiffrés, une IA locale qui explique sans jamais calculer, et aucun conseil personnalisé. On rend visible, on ne juge pas.

ÉLISE: Et le message à retenir : payer des frais, ça peut être un bon choix. Les payer sans le savoir, jamais.

THOMAS: Exactement.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode quatorze, on passe des frais à tout le reste : les diagnostics automatiques du portefeuille. On s'inspire du X-ray de Ghostfolio, qui passe ton portefeuille aux rayons X pour signaler les risques et les déséquilibres.

ÉLISE: Rayons X, grenier, fuites… On va finir par faire un podcast de bricolage.

THOMAS: Ça ne me déplairait pas. Merci de nous avoir écoutés.

ÉLISE: À demain, dans Coffre-Fort.

THOMAS: À demain !
