# Coffre-Fort — Épisode 8 : Mesurer la performance

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

THOMAS: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Thomas.

ÉLISE: Et moi, Élise. Hier, on a parlé de tout ce qui n'a pas de cours de bourse. Aujourd'hui, retour aux placements, avec une question qui a l'air toute simple.

THOMAS: La plus simple et la plus piégeuse de la finance personnelle.

ÉLISE: Combien mes placements m'ont-ils rapporté ?

THOMAS: Voilà. Et je te propose un petit jeu pour commencer. Je te donne une situation, et tu me dis quel a été ton rendement.

ÉLISE: Vas-y, je suis prête.

THOMAS: Le premier janvier, tu places dix mille dollars dans un fonds. Pendant six mois, le fonds monte de vingt pour cent. Tes dix mille dollars deviennent douze mille.

ÉLISE: Joli.

THOMAS: Ravie, le premier juillet, tu ajoutes dix mille dollars. Tu as donc vingt-deux mille dollars. Et pendant les six mois suivants, le fonds baisse de dix pour cent. Au trente et un décembre, tu as dix-neuf mille huit cents dollars.

ÉLISE: Hmm. Alors… j'ai mis vingt mille dollars au total, et j'en ai dix-neuf mille huit cents. J'ai perdu deux cents dollars. Donc mon rendement est négatif.

THOMAS: D'accord. Mais le fonds, lui, il a fait combien sur l'année ?

ÉLISE: Plus vingt, puis moins dix… Attends. Un virgule deux fois zéro virgule neuf, ça fait un virgule zéro huit. Le fonds a fait plus huit pour cent.

THOMAS: Exactement. Alors, ton rendement, c'est plus huit pour cent, ou c'est négatif ?

ÉLISE: Les deux ? C'est frustrant comme réponse.

THOMAS: C'est pourtant la bonne réponse ! Ce sont deux questions différentes, et donc deux mesures différentes. Et c'est tout le sujet d'aujourd'hui.

## Deux questions, deux mesures

ÉLISE: Explique-moi ces deux questions.

THOMAS: La première : est-ce que le placement lui-même a été bon ? C'est la question qu'on pose à un gestionnaire de fonds, ou à sa propre stratégie. Le gestionnaire ne décide pas quand tu ajoutes de l'argent, donc on ne veut pas que tes dépôts influencent la mesure.

ÉLISE: Et la deuxième ?

THOMAS: La deuxième : qu'est-ce que moi, avec mes dépôts et mes retraits, à mes dates à moi, j'ai réellement gagné ? Là, le moment de tes dépôts compte. Dans notre exemple, tu as ajouté beaucoup d'argent juste avant la baisse. Pas de chance.

ÉLISE: Donc la première mesure dit « le fonds a fait plus huit pour cent », et la deuxième dit « toi, tu as perdu un peu ».

THOMAS: C'est exactement ça. La première s'appelle le rendement pondéré dans le temps. La deuxième, le rendement pondéré par les capitaux, qu'on calcule avec le taux de rendement interne.

ÉLISE: Deux noms un peu barbares.

THOMAS: Je sais. Dans l'application, on les présentera avec des mots simples : « performance de vos placements » et « votre rendement personnel ». Et les termes techniques seront juste en dessous, pour ceux qui veulent.

## Le rendement pondéré dans le temps

ÉLISE: Comment on calcule le premier, le pondéré dans le temps ?

THOMAS: On découpe la période à chaque mouvement d'argent. Dans notre exemple, deux sous-périodes : janvier à juin, et juillet à décembre. On calcule le rendement de chaque sous-période, sans tenir compte des montants, et on les enchaîne en les multipliant.

ÉLISE: Un virgule deux, fois zéro virgule neuf.

THOMAS: Voilà. Et ça donne un virgule zéro huit, donc plus huit pour cent. Les dix mille dollars ajoutés en juillet n'ont aucun effet sur le résultat. C'est voulu.

ÉLISE: Mais pour découper à chaque mouvement, il faut connaître la valeur du portefeuille à la date de chaque dépôt.

THOMAS: Exactement, et c'est là que notre modèle de données de l'épisode trois paie. On connaît chaque événement, et on peut reconstituer la valeur à n'importe quelle date, avec les cours disponibles.

ÉLISE: Et si on n'a pas le cours exact ce jour-là ?

THOMAS: On prend le cours connu le plus proche, et on le signale. Le résultat est alors une approximation, et l'application le dit. Fidèle au principe : ne jamais inventer en silence.

ÉLISE: Et c'est la mesure qu'utilisent les fonds dans leur publicité ?

THOMAS: Oui. C'est la norme pour comparer des gestionnaires entre eux, ou avec un indice. Elle répond à la question : « ma stratégie a-t-elle battu le marché ? »

## Le taux de rendement interne

ÉLISE: Et le deuxième, le taux de rendement interne ?

THOMAS: Lui, il cherche le taux d'intérêt constant qui, appliqué à tous tes dépôts et retraits, à leurs dates exactes, donnerait exactement ta valeur finale. C'est comme si on se demandait : « à quel taux fixe un compte d'épargne aurait-il dû me rémunérer pour arriver au même résultat ? »

ÉLISE: Et dans notre exemple ?

THOMAS: Dans notre exemple, il faut trouver le taux qui transforme dix mille dollars placés un an, plus dix mille dollars placés six mois, en dix-neuf mille huit cents dollars. Et ça donne environ moins un virgule trois pour cent.

ÉLISE: Ah, donc légèrement négatif, comme mon intuition.

THOMAS: Exactement. Ton intuition calculait, sans le savoir, quelque chose de proche du taux de rendement interne. C'est la mesure qui correspond à ton expérience réelle.

ÉLISE: Et ça se calcule comment ? Il y a une formule ?

THOMAS: Pas de formule directe, malheureusement. On procède par essais successifs : on essaie un taux, on regarde si on dépasse ou non la valeur finale, et on ajuste, jusqu'à tomber juste au centime près. Un ordinateur fait ça en quelques millisecondes.

ÉLISE: C'est la fonction qu'on trouve dans les tableurs, non ?

THOMAS: Oui, celle qui calcule un taux de rendement interne avec des dates irrégulières. Notre application fait le même calcul, localement, sur tous tes comptes.

## Ce que font Portfolio Performance et Sharesight

ÉLISE: Et nos applications de référence, elles affichent laquelle ?

THOMAS: Portfolio Performance a fait un choix que j'admire : il affiche les deux, côte à côte. Le rendement pondéré dans le temps, qu'il appelle T T W R O R, et le taux de rendement interne.

ÉLISE: Et il explique pourquoi ils diffèrent ?

THOMAS: Sa documentation l'explique très bien, oui. C'est d'ailleurs une excellente lecture pour qui veut comprendre le sujet en profondeur.

ÉLISE: Et Sharesight ?

THOMAS: Sharesight met en avant un rendement annualisé qui tient compte de tes apports. Et surtout, il décompose la performance en plusieurs morceaux : les gains en capital, les dividendes, et l'effet de change. Ça, c'est très parlant.

ÉLISE: On reprend la décomposition ?

THOMAS: Absolument. Pour chaque placement, et pour le portefeuille entier : combien vient de la hausse des cours, combien des dividendes, combien des devises, et combien t'ont coûté les frais.

ÉLISE: Les frais, en négatif, j'imagine.

THOMAS: En négatif, et bien visibles. On a un épisode entier sur le détecteur de frais plus tard. Mais dès maintenant, la performance s'affiche nette de frais, avec le montant des frais à côté.

## Les pièges de l'annualisation

ÉLISE: Il y a un truc qui m'agace souvent dans les applications. Je fais un placement il y a trois semaines, il monte de deux pour cent, et l'application m'annonce un rendement annualisé de quarante pour cent.

THOMAS: Ah, tu touches un vrai problème. Annualiser une période courte, c'est extrapoler : on suppose que les trois semaines vont se répéter toute l'année. C'est mathématiquement juste et pratiquement absurde.

ÉLISE: Donc on fait quoi ?

THOMAS: Règle simple : en dessous d'un an, on n'annualise pas. On affiche le rendement sur la période, tel quel : « plus deux pour cent depuis le dix novembre ». Au-delà d'un an, on montre le rendement annualisé, et le rendement cumulé à côté.

ÉLISE: Et pour comparer avec un indice ? Je veux savoir si j'ai fait mieux que le marché.

THOMAS: Bonne question. On compare le rendement pondéré dans le temps avec celui d'un indice de référence, que tu choisis. Mais attention à un détail : il faut un indice dividendes réinvestis, ce qu'on appelle un indice de rendement total.

ÉLISE: Sinon, on compare des pommes et des oranges.

THOMAS: Exactement. Ton portefeuille encaisse des dividendes, alors que l'indice de prix ne les compte pas. La comparaison serait flatteuse pour toi, et fausse.

ÉLISE: Et les données de l'indice, on les importe, comme d'habitude ?

THOMAS: Comme d'habitude, depuis un fichier que tu télécharges. On verra dans l'épisode sur les cours de marché comment simplifier ça au maximum, sans fuite.

## Par compte, par actif, par période

ÉLISE: Concrètement, où est-ce que je vois tout ça, dans l'application ?

THOMAS: Sur un écran « performance », avec trois sélecteurs. Le périmètre : tout le portefeuille, un compte, ou un seul placement. La période : depuis le début de l'année, un an, trois ans, depuis le début. Et la mesure : performance des placements, ou rendement personnel.

ÉLISE: Et par défaut ?

THOMAS: Par défaut, le rendement personnel sur un an, pour tout le portefeuille. C'est la réponse à la question que les gens se posent vraiment : « combien j'ai gagné ? »

ÉLISE: Et si les deux mesures sont très différentes ?

THOMAS: Là, l'application l'explique, avec une petite phrase. Par exemple : « Tes placements ont fait mieux que ton rendement personnel, parce que tu as investi davantage juste avant la baisse de mars. » C'est le moteur de règles qui détecte l'écart et choisit l'explication.

ÉLISE: Ça, c'est vraiment pédagogique.

THOMAS: Et ça aide à tirer la bonne leçon. Souvent, la leçon, c'est que le moment des dépôts relève de la chance, et qu'il vaut mieux investir régulièrement que d'essayer de deviner le bon moment.

ÉLISE: Sans en faire un conseil personnalisé.

THOMAS: Sans en faire un conseil personnalisé. Un constat, avec les chiffres.

## Les cas difficiles

ÉLISE: Il y a sûrement des situations où ces calculs se compliquent.

THOMAS: Oh, plusieurs. Les transferts entre comptes, d'abord. Si tu transfères des actions de ton compte non enregistré vers ton C E L I, pour le portefeuille global, ce n'est ni un dépôt ni un retrait. Mais pour chaque compte, oui.

ÉLISE: Donc le résultat change selon le périmètre.

THOMAS: Exactement, et c'est normal. L'application traite le transfert comme une sortie pour un compte et une entrée pour l'autre, mais l'ignore pour le total.

ÉLISE: Et les dividendes ? Ce sont des retraits ?

THOMAS: S'ils restent dans le compte, non : c'est du rendement. S'ils sont versés vers ton compte chèques, alors oui, pour le compte de placement, c'est une sortie d'argent. Le calcul doit le savoir, sinon il sous-estime la performance.

ÉLISE: Et les impôts ?

THOMAS: Par défaut, on mesure avant impôts, parce que l'impôt dépend de toute ta situation. Mais les retenues d'impôt étranger sur les dividendes, elles, sont déduites, parce qu'elles sont prélevées directement.

ÉLISE: Et quand on a commencé à importer en cours de route ? Si mon historique ne commence qu'il y a deux ans, alors que je détiens ces actions depuis dix ans ?

THOMAS: Alors on part d'une position d'ouverture, à sa valeur de marché à la date du début de l'historique, comme si tu l'avais déposée ce jour-là. La performance se mesure à partir de là. Et l'application précise : « performance calculée depuis le premier janvier deux mille vingt-cinq ».

## Rendement réel et inflation

ÉLISE: Il manque quelque chose, je trouve. Si mes placements font plus cinq pour cent, mais que les prix ont augmenté de trois pour cent dans l'année, je ne suis pas vraiment plus riche de cinq pour cent.

THOMAS: Tu as parfaitement raison. C'est la différence entre le rendement nominal et le rendement réel. Le rendement réel, c'est ce qui reste une fois l'inflation retirée. Dans ton exemple, environ deux pour cent.

ÉLISE: Environ ?

THOMAS: Environ, parce que le calcul exact divise au lieu de soustraire : un virgule zéro cinq divisé par un virgule zéro trois, moins un. Ça donne un virgule quatre-vingt-quatorze pour cent. Pour de petits taux, la soustraction est une bonne approximation.

ÉLISE: Et l'inflation, on la trouve où ?

THOMAS: Les agences statistiques publient l'indice des prix à la consommation chaque mois : Statistique Canada pour le Canada, l'Insee pour la France. Tu télécharges le fichier, tu l'importes, et l'application calcule le rendement réel.

ÉLISE: Et on l'affiche à côté du rendement nominal ?

THOMAS: En option, oui, et surtout sur les longues périodes. Sur un an, la différence est modeste. Sur vingt ans, elle est énorme. Une somme qui a doublé en vingt ans, avec une inflation de deux pour cent par an, n'a augmenté que d'environ un tiers en pouvoir d'achat.

ÉLISE: Ça calme.

THOMAS: Ça calme, mais c'est la seule mesure qui compte vraiment pour la retraite. Ce qui t'intéresse, ce n'est pas d'avoir beaucoup de dollars, c'est de pouvoir acheter ce dont tu auras besoin. On s'en servira beaucoup dans les épisodes sur les projections financières.

## Investir régulièrement, vu par les deux mesures

ÉLISE: Tu disais qu'investir régulièrement était souvent la leçon. Comment ça se voit dans les deux mesures ?

THOMAS: C'est un très bon exercice. Imagine que tu investisses cinq cents dollars par mois, tous les mois, pendant une année où la bourse baisse fortement au printemps, puis remonte à l'automne pour finir à zéro.

ÉLISE: Donc le marché ne fait rien sur l'année.

THOMAS: Voilà. Le rendement pondéré dans le temps est donc proche de zéro : le placement lui-même n'a rien rapporté. Mais toi, tu as acheté une partie de tes parts pendant la baisse, à prix réduit.

ÉLISE: Donc mon rendement personnel est positif !

THOMAS: Exactement. Ton taux de rendement interne est positif, parce que tes achats du printemps ont profité de la remontée. C'est l'effet des versements réguliers : tu achètes plus de parts quand les prix sont bas, et moins quand ils sont hauts.

ÉLISE: Et dans l'autre sens, ça peut jouer contre moi ?

THOMAS: Oui, si le marché monte d'abord puis baisse, comme dans notre exemple du début. C'est pour ça qu'on ne promet rien : les versements réguliers ne garantissent pas un meilleur résultat. Ils évitent surtout de tout miser sur un seul mauvais moment.

ÉLISE: Et l'application peut me montrer ça sur mes propres données ?

THOMAS: Oui, avec un petit graphique : tes dépôts dans le temps, superposés au cours de tes placements. On voit tout de suite si on a eu tendance à investir après les hausses ou après les baisses. Beaucoup de gens découvrent qu'ils investissent surtout quand tout va bien, et qu'ils s'arrêtent quand ça baisse.

ÉLISE: Le comportement inverse de ce qu'il faudrait.

THOMAS: Souvent, oui. Et le voir sur ses propres chiffres est bien plus convaincant qu'un conseil général.

## L'exemple de Marie

ÉLISE: Et Marie, elle en est où, avec ses placements ?

THOMAS: Sur les douze derniers mois, ses placements, mesurés par le rendement pondéré dans le temps, ont fait plus neuf virgule quatre pour cent.

ÉLISE: Et son rendement personnel ?

THOMAS: Plus huit virgule un pour cent. Un peu moins, parce qu'elle a versé une grosse cotisation dans son C E L I en février, juste avant une baisse de quelques semaines.

ÉLISE: Et la décomposition ?

THOMAS: Sur les dix-neuf mille dollars gagnés, environ treize mille viennent de la hausse des cours, cinq mille deux cents des dividendes, et mille quatre cents des devises, moins six cents dollars de frais.

ÉLISE: Treize mille, plus cinq mille deux cents, plus mille quatre cents, moins six cents… ça fait bien dix-neuf mille.

THOMAS: Tu vérifies mes calculs maintenant ?

ÉLISE: Toujours ! C'est le principe de la série, non ? Des chiffres vérifiables.

THOMAS: Touché. Et son indice de référence, un indice mondial dividendes réinvestis, a fait plus dix virgule un pour cent. Elle est donc légèrement en dessous, essentiellement à cause des frais de deux de ses fonds.

ÉLISE: Ce qui nous mènera à l'épisode sur le détecteur de frais.

THOMAS: Exactement.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : la question « combien j'ai gagné » cache deux questions. La performance du placement, et ton expérience personnelle.

ÉLISE: Deux : le rendement pondéré dans le temps mesure le placement, en neutralisant tes dépôts. C'est lui qu'on compare à un indice de rendement total.

THOMAS: Trois : le taux de rendement interne mesure ton rendement personnel, en tenant compte du moment de chaque dépôt et retrait.

ÉLISE: Quatre : on décompose la performance entre cours, dividendes, devises et frais, et on n'annualise jamais une période de moins d'un an.

THOMAS: Et cinq : quand les deux mesures divergent, l'application explique pourquoi, en une phrase.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode neuf, on plonge dans les devises. Comment le change modifie ton rendement, ce qu'est vraiment ton exposition aux devises, et comment éviter de payer trop cher chaque conversion.

ÉLISE: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
