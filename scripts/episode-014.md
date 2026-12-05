# Coffre-Fort — Épisode 14 : Les diagnostics automatiques, passer son portefeuille aux rayons X

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 20 minutes.*

---

## Ouverture

THOMAS: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui garde toutes vos données sur votre Mac. Je suis Thomas.

ÉLISE: Et moi, Élise. Hier, on a chassé les fuites. Les frais. Le R F G qui se prélève tous les jours sans facture, le courtage, l'écart caché sur le change.

THOMAS: Et la phrase de la fin : payer des frais, ça peut être un bon choix, les payer sans le savoir, jamais.

ÉLISE: Et toi, tu m'avais promis des rayons X pour aujourd'hui.

THOMAS: Promis, tenu. Épisode quatorze : les diagnostics automatiques du portefeuille.

ÉLISE: D'accord. Mais explique-moi d'abord ce que ça veut dire, un diagnostic automatique. Parce que, bon, l'analyse d'allocation qu'on a faite il y a deux jours, c'était déjà une forme de diagnostic, non ?

THOMAS: C'est une bonne question. L'analyse, c'est une photo. Tu regardes, tu vois des camemberts, des barres, des pourcentages. Le diagnostic, c'est quelqu'un qui regarde la photo à ta place et qui te dit : là, ici, il y a quelque chose à vérifier.

ÉLISE: Comme un radiologue.

THOMAS: Exactement. La radio, tout le monde peut la regarder. Mais c'est le radiologue qui pointe la petite tache et qui écrit le compte rendu.

ÉLISE: Et l'inspiration, cette fois, c'est Ghostfolio.

THOMAS: Oui. Ghostfolio, c'est un logiciel libre de suivi de patrimoine, qu'on peut d'ailleurs héberger soi-même. Et il a une fonction qui s'appelle justement le X-ray, les rayons X. Une page qui passe ton portefeuille au crible d'une série de règles et qui te dit, pour chacune, si c'est correct ou s'il y a un point d'attention.

ÉLISE: Et nous, on veut la même chose, mais à notre façon.

THOMAS: Voilà. Même idée, mais sans aucune connexion, avec des règles qu'on peut lire, et des explications en français clair.

## Ce que fait le X-ray de Ghostfolio

ÉLISE: Alors concrètement, il vérifie quoi, ce X-ray ?

THOMAS: L'idée générale, c'est le risque de concentration. Ghostfolio appelle ça des grappes de risque. Est-ce que trop de ton argent est dans une seule devise ? Dans un seul compte ? Dans une seule classe d'actifs ? Dans un seul type de marché, développé ou émergent ?

ÉLISE: Hmm. Donc il regarde où sont mes œufs, et combien il y en a dans chaque panier.

THOMAS: C'est ça. Et il ajoute quelques vérifications plus pratiques. Par exemple, est-ce que tu as un fonds d'urgence ? Est-ce que tes frais sont raisonnables par rapport à ce que tu as investi ?

ÉLISE: Et le résultat, ça ressemble à quoi ?

THOMAS: Une liste. Chaque règle a un nom, un petit verdict, vert ou orange en gros, et une phrase qui explique. Et ce que j'aime beaucoup, c'est que les règles sont réglables. Tu peux changer les seuils, ou désactiver une règle qui ne te concerne pas.

ÉLISE: Ah, ça c'est important. Parce que sinon, tu te retrouves avec une application qui te gronde tous les jours pour un truc que tu as choisi en connaissance de cause.

THOMAS: Exactement. Et c'est un principe qu'on va garder : un diagnostic, c'est une question posée, pas une note sur ton bulletin.

ÉLISE: Bon, mais je me fais l'avocate du diable. Si les règles sont réglables, je peux tout désactiver et avoir tout au vert. Ça sert à quoi ?

THOMAS: Ha ! Oui, tu peux. Mais au moins, tu l'auras fait toi-même, consciemment. Et chez nous, on garde une trace : la règle désactivée reste visible dans une section à part, avec la date et la raison que tu as donnée. Tu ne peux pas te mentir sans t'en apercevoir.

## La concentration, le risque numéro un

THOMAS: Commençons par le plus classique : la concentration sur une seule position.

ÉLISE: Le fameux « tout dans les actions de mon employeur ».

THOMAS: Voilà, l'exemple parfait. Tu travailles chez une entreprise, on te donne des actions, tu en achètes encore parce que tu y crois, et cinq ans plus tard, quarante pour cent de ton patrimoine financier dépend de la même entreprise qui te verse ton salaire.

ÉLISE: Et si l'entreprise a un problème, tu perds en même temps ton emploi et ton épargne.

THOMAS: Exactement. Alors la règle est simple à écrire : si une seule position dépasse un certain pourcentage du portefeuille, on signale.

ÉLISE: Et ce pourcentage, c'est combien ?

THOMAS: Là, il faut être honnête : il n'y a pas de chiffre magique. On propose une valeur par défaut, disons dix pour cent pour une action individuelle, et on l'affiche clairement comme un réglage, pas comme une vérité.

ÉLISE: Attends, attends. Dix pour cent pour une action. Mais si j'ai un F N B qui suit tout le marché mondial et qu'il fait quatre-vingts pour cent de mon portefeuille ?

THOMAS: Ah, voilà le piège. Et c'est là qu'on réutilise le travail d'il y a deux jours : la transparence des F N B.

ÉLISE: Tu veux dire qu'on regarde à l'intérieur.

THOMAS: Oui. Un F N B mondial à quatre-vingts pour cent, ce n'est pas une concentration, c'est l'inverse : c'est des milliers d'entreprises. Donc la règle de concentration ne regarde pas les lignes de ton relevé, elle regarde les émetteurs réels, une fois les fonds ouverts.

ÉLISE: D'accord. Et ça marche dans l'autre sens aussi, j'imagine ?

THOMAS: Justement, c'est le cas le plus intéressant. Prends quelqu'un qui détient des actions d'une grande entreprise technologique en direct, plus un F N B technologique, plus un F N B américain large. Sur le relevé, la position directe fait peut-être six pour cent. Ça passe.

ÉLISE: Mais en additionnant ce qu'il y a dans les fonds…

THOMAS: En additionnant, on arrive peut-être à onze ou douze pour cent sur la même entreprise. Et là, la règle se déclenche, avec une phrase du genre : « Votre exposition totale à cette entreprise est de onze virgule huit pour cent, dont six pour cent en direct et cinq virgule huit pour cent à travers deux fonds. »

ÉLISE: Ça, c'est le genre de chose qu'on ne voit jamais tout seul.

THOMAS: Jamais. Et c'est pour ça que les diagnostics automatiques ont de la valeur : ils font les additions qu'on ne fait pas.

## Les grappes de risque : devises, comptes et classes d'actifs

ÉLISE: Bon. On a fait les positions. Les autres grappes, maintenant. Les devises, d'abord ?

THOMAS: Oui. La question, c'est : quelle part de ton patrimoine dépend d'une seule devise ? Et attention, on parle de l'exposition économique, pas de la devise d'affichage.

ÉLISE: Vas-y, explique, parce que ça, on l'a vu à l'épisode neuf, mais je veux être sûre.

THOMAS: Un F N B coté à Toronto, en dollars canadiens, qui détient des actions américaines, te donne une exposition au dollar américain, même si tu le paies en dollars canadiens. Donc la règle utilise l'exposition après transparence, pas la cote.

ÉLISE: Et le seuil ?

THOMAS: Là, c'est encore plus personnel. Quelqu'un qui vit au Québec et qui prendra sa retraite au Québec n'a pas le même besoin que quelqu'un qui partagera sa vie entre Montréal et Bordeaux. Donc la règle commence par une question, posée une seule fois : dans quelle devise vont être tes dépenses futures ?

ÉLISE: Ah, intéressant. Donc le diagnostic compare l'exposition à tes besoins, pas à une norme abstraite.

THOMAS: Exactement. Et il peut signaler dans les deux sens. Trop peu dans ta devise de dépenses, c'est un risque de change sur ton propre quotidien. Tout dans ta devise de dépenses, c'est peut-être un manque de diversification. Les deux sont des constats, à toi de juger.

ÉLISE: D'accord. La grappe suivante : les comptes.

THOMAS: Là, Ghostfolio regarde si trop d'argent est dans un seul compte. Et nous, on va un cran plus loin : on regarde aussi par institution.

ÉLISE: Pourquoi ?

THOMAS: Parce que le risque n'est pas le même. Si tout ton argent est chez le même courtier, il y a d'abord un risque opérationnel, un compte bloqué, une panne, une erreur administrative qui prend trois semaines à régler. Et puis il y a la question des protections.

ÉLISE: Les assurances dépôts, ce genre de chose.

THOMAS: Oui. Au Canada, les dépôts en banque sont protégés jusqu'à certaines limites par l'assurance dépôts, et les comptes de placement chez un courtier membre ont leur propre fonds de protection, pour d'autres risques, avec d'autres limites. En France, il y a aussi des garanties, avec leurs plafonds. Et ces règles changent avec le temps.

ÉLISE: Donc on ne les code pas en dur.

THOMAS: Surtout pas. On les met dans un fichier de référence, daté, avec la source, que l'utilisateur peut vérifier et mettre à jour. Et le diagnostic dit : « Selon les plafonds de référence en date du tant, ce montant dépasserait la limite de protection. Vérifiez auprès de votre institution. »

ÉLISE: Hmm. Ça me plaît, ce « vérifiez ». C'est humble.

THOMAS: C'est surtout exact. On ne sait pas tout de ta situation, et le diagnostic doit le dire.

ÉLISE: Et la dernière grappe, les classes d'actifs.

THOMAS: Actions, obligations, liquidités, immobilier, et le reste. Ghostfolio vérifie par exemple que la part en actions ou en revenu fixe ne dépasse pas une fourchette. Nous, on fait pareil, avec une nuance : on inclut les actifs hors bourse de l'épisode sept.

ÉLISE: La maison.

THOMAS: La maison, oui. Quelqu'un peut avoir un portefeuille boursier très équilibré et avoir en réalité quatre-vingts pour cent de son patrimoine dans une seule propriété, dans une seule ville.

ÉLISE: Oui mais là, je ne suis pas complètement d'accord. La maison, c'est là où j'habite. Ce n'est pas vraiment un placement que je vais vendre demain.

THOMAS: Tu as raison, et c'est pour ça qu'on affiche les deux vues. Le diagnostic sur le portefeuille investissable seulement, et le diagnostic sur le patrimoine total. Et c'est toi qui choisis laquelle compte pour toi. Mais les deux restent visibles.

ÉLISE: D'accord, ça me va.

## Fonds d'urgence, liquidité et règles d'hygiène

ÉLISE: Tu as parlé d'un fonds d'urgence tout à l'heure. Ça, c'est une règle un peu différente, non ? Ce n'est pas de la concentration.

THOMAS: Non, c'est de l'hygiène financière. Ghostfolio a justement une règle pour vérifier qu'un fonds d'urgence est défini. Chez nous, on peut faire mieux, parce qu'on a le budget de l'épisode onze.

ÉLISE: Ah oui. On connaît les dépenses mensuelles.

THOMAS: Exactement. Donc au lieu de demander « as-tu un fonds d'urgence ? », on calcule : tes liquidités disponibles rapidement, divisées par tes dépenses essentielles moyennes, ça donne un nombre de mois.

ÉLISE: Et on compare à quoi ? Trois mois, six mois ?

THOMAS: C'est un réglage, encore une fois. On propose trois à six mois comme repère courant, mais un travailleur autonome avec des revenus irréguliers voudra souvent plus. Et le diagnostic dit simplement : « Vos liquidités couvrent deux virgule un mois de dépenses essentielles. Votre cible est de quatre mois. »

ÉLISE: Sérieusement, je trouve ça plus utile que n'importe quel graphique.

THOMAS: Moi aussi. Et il y a un détail qui compte : on ne compte pas le C E L I investi en actions comme fonds d'urgence. On compte ce qui est réellement liquide et stable, avec une case que tu peux cocher pour dire « ce compte-là, c'est mon coussin ».

ÉLISE: D'accord. Et les autres règles d'hygiène ?

THOMAS: Il y en a une de Ghostfolio que j'aime bien : le pouvoir d'achat, c'est-à-dire les liquidités qui dorment dans les comptes de placement. Quelqu'un qui a des dividendes qui s'accumulent depuis deux ans sans être réinvestis, ce n'est pas grave, mais c'est bon à savoir.

ÉLISE: Et la règle des frais, celle d'hier.

THOMAS: Oui. Elle est directement branchée sur le détecteur de frais. Si le coût total annuel dépasse un certain pourcentage, le diagnostic le mentionne, avec un lien vers le détail. Pas de double travail.

ÉLISE: Et la qualité des données elles-mêmes, il y a une règle pour ça ?

THOMAS: Ah oui, la fraîcheur. Pour moi, c'est la règle la plus importante de toutes, et on n'en parle jamais. Un diagnostic n'est jamais meilleur que les données sur lesquelles il repose.

ÉLISE: Explique.

THOMAS: Imagine que ton dernier import d'un compte date de quatre mois. Le diagnostic va te parler d'un portefeuille qui n'existe plus. Donc on a des règles de qualité : un compte qui n'a pas été mis à jour depuis plus de trente jours, des cours de marché trop anciens, une composition de F N B périmée, des transactions non catégorisées, un solde calculé qui ne correspond pas au solde du relevé.

ÉLISE: Et si ces règles-là échouent ?

THOMAS: Alors les autres diagnostics affichent un avertissement. « Ce constat repose sur des données incomplètes. » Et dans les cas graves, on ne les affiche pas du tout. Je préfère un diagnostic absent à un diagnostic faux.

ÉLISE: Hmm. C'est radical, mais je comprends.

## L'anatomie d'une règle

ÉLISE: Bon, on a beaucoup parlé de quoi vérifier. Parlons de comment c'est construit. Une règle, techniquement, c'est quoi ?

THOMAS: C'est une petite fiche, très structurée. Elle a un identifiant, un nom lisible, une description de ce qu'elle mesure, les données dont elle a besoin, un calcul, des seuils, et un modèle de phrase pour le résultat.

ÉLISE: Un modèle de phrase ?

THOMAS: Oui. Par exemple : « Votre exposition à la devise tant est de tant pour cent, au-dessus de votre seuil de tant pour cent. » Les trous sont remplis par le calcul. Comme ça, la phrase est toujours exacte, parce que les chiffres viennent du code, pas d'un modèle de langage qui pourrait les inventer.

ÉLISE: Et le verdict ? Vert, orange ?

THOMAS: On a choisi quatre états. Conforme. À examiner. Données insuffisantes. Et désactivé par l'utilisateur. Pas de rouge.

ÉLISE: Pourquoi pas de rouge ?

THOMAS: Parce que le rouge dit « danger ». Et franchement, on n'en sait rien. Une concentration de vingt pour cent dans une entreprise, c'est peut-être un choix réfléchi d'un entrepreneur qui connaît très bien son secteur. Le rouge, c'est un jugement. « À examiner », c'est une invitation.

ÉLISE: D'accord. Et chaque résultat garde la trace de son calcul ?

THOMAS: Oui, et c'est essentiel. Tu cliques sur un constat, et tu vois exactement les lignes qui ont servi : telle position, tel F N B avec tel pourcentage, telle date de composition. Tu peux refaire le calcul à la main si tu veux.

ÉLISE: C'est le côté explicable dont on parle depuis le premier épisode.

THOMAS: Exactement. Une IA explicable, ça commence par des règles explicables.

ÉLISE: Et les faux positifs ? Parce qu'il y en aura.

THOMAS: Il y en aura, oui. Deux outils pour ça. D'abord, on peut accuser réception d'un constat : « Oui, je sais, c'est voulu. » Le constat passe dans une liste à part, et ne revient que si la situation change de façon notable, par exemple si la concentration passe de vingt à trente pour cent.

ÉLISE: Ah, malin. Ça évite la fatigue des alertes.

THOMAS: C'est le gros danger de ce genre d'outil. Si l'application signale quinze choses chaque semaine, au bout d'un mois, tu ne lis plus rien. Donc on vise peu de constats, bien choisis, et qui ne se répètent pas pour rien.

ÉLISE: Et le deuxième outil ?

THOMAS: L'hystérésis. Un mot compliqué pour une idée simple : si le seuil est à dix pour cent, la règle se déclenche à dix, mais elle ne se rétablit qu'en dessous de neuf. Sinon, une position qui oscille autour de dix pour cent ferait clignoter le diagnostic tous les deux jours au gré des cours.

ÉLISE: Comme un thermostat.

THOMAS: Exactement comme un thermostat. Tu ne veux pas que la chaudière s'allume et s'éteigne toutes les trente secondes.

## Un exemple concret : le portefeuille de Sophie

ÉLISE: Bon, on fait un exemple ? Je vais jouer l'utilisatrice.

THOMAS: Vas-y.

ÉLISE: Je m'appelle Sophie, j'ai trente-huit ans, je vis à Québec. J'ai un C E L I et un R E E R chez le même courtier, un compte chèques et un compte épargne à ma caisse, et des actions de mon employeur, une entreprise d'ingénierie, dans un régime d'achat d'actions.

THOMAS: Parfait. Au total ?

ÉLISE: Disons deux cent cinquante mille dollars investis, plus douze mille en liquidités. Et je dépense environ quatre mille dollars par mois en dépenses essentielles.

THOMAS: D'accord. Tu ouvres la page des diagnostics. Premier constat : la fraîcheur. Ton dernier import du régime d'achat d'actions date de cinquante jours.

ÉLISE: Oups. Je l'oublie toujours, celui-là.

THOMAS: Tout le monde l'oublie, il est sur un autre site. Donc le diagnostic te le dit en premier, et tous les constats qui touchent ces actions portent la mention « données de cinquante jours ».

ÉLISE: D'accord, je l'importe. Ensuite ?

THOMAS: Concentration. Les actions de ton employeur font trente-huit mille dollars. C'est quinze virgule deux pour cent de ton portefeuille. Au-dessus de ton seuil de dix pour cent. État : à examiner.

ÉLISE: Hmm. Quinze pour cent. Je pensais que c'était moins.

THOMAS: C'est très fréquent. Et le diagnostic ajoute une phrase de contexte, pas un conseil : « Cette entreprise est aussi votre employeur. Votre revenu et cette part de votre épargne dépendent de la même source. » Parce que tu as indiqué ton employeur dans ton profil.

ÉLISE: Ça, c'est le genre de phrase qui fait réfléchir.

THOMAS: C'est le but. Ensuite, la devise. Tes dépenses futures sont en dollars canadiens. Après transparence de tes F N B, ton exposition au dollar canadien est de quarante et un pour cent, au dollar américain de quarante-quatre, le reste en devises internationales. C'est dans ta fourchette, donc : conforme.

ÉLISE: Ouf, un vert.

THOMAS: Un conforme, oui. Ensuite, l'institution. Deux cent douze mille dollars chez le même courtier.

ÉLISE: Et c'est un problème ?

THOMAS: Le diagnostic ne dit pas que c'est un problème. Il dit : « Quatre-vingt-cinq pour cent de vos placements sont chez une seule institution. Selon les plafonds de référence en date du tant, vérifiez la couverture applicable auprès de votre courtier. » État : à examiner, avec une priorité basse.

ÉLISE: D'accord. Et mon fonds d'urgence ?

THOMAS: Douze mille dollars de liquidités, quatre mille de dépenses essentielles par mois. Trois mois. Ta cible, que tu as fixée à trois mois. Conforme, mais tout juste.

ÉLISE: Et les frais ?

THOMAS: Le détecteur d'hier a trouvé un fonds commun dans ton R E E R avec un R F G de un virgule neuf pour cent. Le diagnostic le mentionne en une ligne et renvoie au détail. Pas besoin de répéter tout l'épisode treize.

ÉLISE: Donc au final, j'ai combien de constats ?

THOMAS: Quatre choses à examiner, dont une déjà réglée avec l'import. Et c'est tout. Pas quinze. Et la page commence par un résumé d'une phrase : « Trois points méritent votre attention, le plus important concerne la concentration sur votre employeur. »

ÉLISE: Et ce résumé, c'est l'IA qui l'écrit ?

THOMAS: Ah. Bonne transition.

## Où l'IA locale intervient, et où elle s'arrête

THOMAS: Alors, oui et non. Le classement des constats, c'est le moteur de règles. Chaque constat a une priorité calculée à partir de l'écart au seuil, du montant en jeu et de la fraîcheur des données. Ça, c'est déterministe.

ÉLISE: Et l'IA ?

THOMAS: L'IA locale, le modèle de langage qui tourne sur le Mac, reçoit la liste des constats déjà calculés, avec leurs chiffres, et elle rédige le résumé et les explications en langage naturel. Elle n'a pas le droit d'ajouter un chiffre qui n'est pas dans la liste.

ÉLISE: Et si elle le fait quand même ?

THOMAS: On vérifie. Chaque nombre dans le texte produit est comparé aux nombres des constats. S'il y a un nombre qui ne correspond à rien, le texte est rejeté et on affiche le modèle de phrase de base à la place. Moins joli, mais exact.

ÉLISE: Ça me rassure. Et elle peut faire autre chose que résumer ?

THOMAS: Elle peut répondre à des questions sur un constat. Tu demandes : « Pourquoi la concentration sur mon employeur est-elle un sujet ? » Et elle t'explique le principe général, le double risque revenu et épargne, à partir d'une fiche pédagogique qu'on a écrite et relue.

ÉLISE: Mais elle ne me dit pas de vendre.

THOMAS: Jamais. C'est la ligne rouge de l'application. Pas de conseil personnalisé. Elle peut dire : « Certaines personnes dans cette situation choisissent de réduire progressivement leur position, d'autres la gardent pour telle raison ; un conseiller ou un planificateur financier peut vous aider à évaluer votre cas, en tenant compte de la fiscalité. » Elle décrit les options, elle ne choisit pas.

ÉLISE: Hmm. Je vais pousser un peu. Est-ce que ce n'est pas frustrant pour l'utilisateur ? On lui montre un problème, et on ne lui dit pas quoi faire.

THOMAS: Je comprends. Mais pense à la radio. Le radiologue te montre ce qu'il voit, et c'est ton médecin, qui te connaît, qui décide du traitement. Nous, on est le radiologue. Et franchement, un bon diagnostic, c'est déjà énorme. La plupart des gens n'ont jamais vu leur exposition réelle à leur employeur.

ÉLISE: D'accord, je te l'accorde. Et le futur moteur de recommandation, celui de l'épisode vingt-six, il va s'appuyer là-dessus ?

THOMAS: Exactement. Les diagnostics, ce sont les fondations. Le moteur de recommandation viendra ensuite proposer des pistes générales, toujours vérifiables, toujours avec la règle et les chiffres en dessous.

ÉLISE: Et tout ça sans connexion.

THOMAS: Tout ça sans connexion. Les règles sont dans l'application, les données dans la base chiffrée, le modèle de langage sur la puce du Mac. Tu peux débrancher le Wi-Fi, la page des diagnostics marche exactement pareil.

## Conclusion

ÉLISE: Bon. On résume ?

THOMAS: On résume. Un : un diagnostic, c'est quelqu'un qui regarde la photo à ta place et pointe ce qui mérite d'être vérifié. L'inspiration, c'est le X-ray de Ghostfolio, avec ses grappes de risque et ses règles réglables.

ÉLISE: Deux : la concentration se mesure sur les émetteurs réels, après avoir ouvert les F N B. C'est là qu'on découvre les expositions cachées, comme une entreprise qu'on détient à la fois en direct et à travers deux fonds.

THOMAS: Trois : les grappes de devises, de comptes et d'institutions, et de classes d'actifs se jugent par rapport à ta propre situation, tes dépenses futures, tes besoins, avec deux vues pour la maison.

ÉLISE: Quatre : les règles d'hygiène, le fonds d'urgence calculé avec le budget, les liquidités qui dorment, les frais, et surtout la fraîcheur des données. Un diagnostic sur des données périmées, on préfère ne pas l'afficher.

THOMAS: Cinq : chaque règle est une fiche lisible, avec quatre états, jamais de rouge, une trace complète de son calcul, des accusés de réception et une hystérésis pour éviter la fatigue des alertes.

ÉLISE: Et six : l'IA locale rédige et explique, mais ne calcule pas et ne conseille pas. Chaque chiffre est vérifié.

THOMAS: Et le message à retenir : un bon diagnostic ne te dit pas quoi faire, il te montre ce que tu ne voyais pas.

ÉLISE: Joli. Et demain ?

THOMAS: Demain, épisode quinze, on s'attaque à une question qui revient tout le temps : les cours de marché. Comment avoir des prix à jour sans laisser fuir la liste de tes placements ? Mode hors ligne, import manuel, et un module optionnel complètement isolé.

ÉLISE: Parce que demander le cours de cinq actions à un serveur, c'est déjà lui dire ce que tu possèdes.

THOMAS: Exactement. On verra comment éviter ça. Merci de nous avoir écoutés.

ÉLISE: À demain, dans Coffre-Fort.

THOMAS: À demain !
