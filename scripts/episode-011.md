# Coffre-Fort — Épisode 11 : Le budget, enveloppes et flux de trésorerie

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui ne laisse jamais vos données quitter votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Hier, on a parlé de dividendes : les trois dates, le rendement sur coût, et le fameux tableau des revenus mois par mois.

ÉLISE: Et on avait promis qu'on comparerait bientôt ces revenus aux dépenses. Eh bien, c'est aujourd'hui. On parle budget.

THOMAS: Le mot qui fait fuir tout le monde.

ÉLISE: Ah oui ?

THOMAS: Honnêtement, oui. Quand je dis à des amis que je fais un budget, ils me regardent comme si je leur annonçais un régime sans sucre.

ÉLISE: C'est un peu ça, non ? On se prive.

THOMAS: Justement, non. Enfin, ça ne devrait pas. Un bon budget, c'est surtout savoir où va l'argent, et décider à l'avance ce qui compte pour toi. Les privations, c'est quand tu le découvres trop tard.

ÉLISE: D'accord. Et pour s'inspirer, on regarde qui ?

THOMAS: Deux applications assez différentes. Banktivity, une application de finances personnelles pour Mac qui existe depuis longtemps et qui propose un budget par enveloppes. Et Sure, un projet libre, issu de Maybe Finance, qu'on peut héberger soi-même, avec un budget par catégories et une vue des flux de trésorerie.

ÉLISE: Deux philosophies, donc. Vas-y, explique.

## Deux façons de faire un budget

THOMAS: Alors, la première façon, c'est le budget de suivi. Tu fixes un plafond par catégorie, mettons quatre cents dollars d'épicerie par mois, et l'application te montre où tu en es. Une barre qui se remplit.

ÉLISE: Ça, je connais. La barre qui devient rouge vers le vingt du mois.

THOMAS: Voilà. C'est simple, c'est visuel, et c'est à peu près ce que fait Sure : un montant prévu par catégorie, le montant dépensé, et ce qui reste.

ÉLISE: Et la deuxième ?

THOMAS: La deuxième, c'est le budget par enveloppes. L'idée vient d'une vieille méthode : on touchait son salaire en argent comptant, et on le répartissait dans des enveloppes en papier. Loyer, nourriture, sorties. Quand l'enveloppe des sorties est vide, eh bien, on ne sort plus.

ÉLISE: Ma grand-mère faisait exactement ça !

THOMAS: Beaucoup de grands-mères faisaient ça. Et la version moderne, c'est ce qu'on appelle parfois le budget à base zéro : chaque dollar qui entre reçoit un rôle. Quand ta paie arrive, tu la répartis jusqu'à ce qu'il reste zéro à attribuer.

ÉLISE: Attends, attends. Zéro, ça veut dire que tu dépenses tout ?

THOMAS: Non, et c'est le malentendu classique. Zéro à attribuer, pas zéro sur le compte. L'épargne est une enveloppe comme une autre. Le fonds d'urgence aussi. Tu donnes un rôle à chaque dollar, y compris le rôle de rester là.

ÉLISE: Ah, d'accord. C'est plus subtil que ça en a l'air.

THOMAS: Et la grande différence avec le suivi, c'est que l'argent non dépensé reste dans l'enveloppe. Si tu as dépensé seulement trois cents dollars d'épicerie ce mois-ci, les cent qui restent passent au mois suivant.

ÉLISE: Et dans l'autre sens ? Si je dépasse ?

THOMAS: Alors il faut prendre l'argent dans une autre enveloppe. Et c'est là que la méthode est très honnête : tu vois immédiatement ce que tu sacrifies. Cinquante dollars de plus au restaurant, c'est cinquante dollars de moins pour les vacances.

ÉLISE: Hmm. Je ne suis pas complètement d'accord pour dire que c'est mieux. C'est aussi beaucoup plus de travail.

THOMAS: Tu as raison. Il faut répartir chaque paie, réaffecter quand on dépasse… Certaines personnes adorent, d'autres abandonnent au bout de trois semaines.

ÉLISE: Donc on choisit quoi, pour Coffre-Fort ?

THOMAS: Les deux. Le même moteur, avec deux présentations. Par défaut, le suivi par catégories, parce que c'est ce qui demande le moins d'effort. Et en un réglage, on bascule en mode enveloppes, avec le report automatique et la réaffectation.

ÉLISE: Et les données restent les mêmes ?

THOMAS: Exactement les mêmes. C'est un point de conception important : le budget n'est qu'une couche au-dessus des transactions et des catégories qu'on a construites dans l'épisode cinq. On ne recopie rien.

## Les dépenses irrégulières

ÉLISE: Bon, moi, mon vrai problème avec les budgets, ce n'est pas l'épicerie. C'est le mois où tout tombe en même temps.

THOMAS: L'assurance auto ?

ÉLISE: L'assurance auto, l'abonnement annuel d'un logiciel, les pneus d'hiver, et les cadeaux de Noël. Le même mois. Chaque année, je suis surprise, alors que ça revient chaque année.

THOMAS: C'est le grand angle mort des budgets mensuels. Les dépenses irrégulières, mais prévisibles. Et la solution, c'est ce qu'on pourrait appeler des provisions.

ÉLISE: Des provisions ?

THOMAS: Prends un truc tout bête : ton assurance auto coûte mille deux cents dollars par an, payés en une fois en mars. Au lieu de subir ce choc en mars, tu mets de côté cent dollars chaque mois dans une enveloppe « assurance auto ». En mars, l'argent est là.

ÉLISE: Et l'application, elle m'aide comment ?

THOMAS: D'abord, elle détecte ces dépenses toute seule. Elle regarde ton historique sur un ou deux ans, et elle repère les montants qui reviennent une fois par an, ou deux fois, chez le même marchand.

ÉLISE: Comme les dépenses récurrentes mensuelles, mais en plus lent.

THOMAS: Voilà. Et ensuite, elle te propose une ligne : « Il semble que vous payiez environ mille deux cents dollars à votre assureur chaque mois de mars. Voulez-vous mettre cent dollars de côté chaque mois ? » Tu acceptes ou tu refuses.

ÉLISE: Et si je commence en novembre ? Il ne reste que quatre mois avant mars.

THOMAS: Bonne question. Alors le calcul s'adapte : mille deux cents divisé par quatre, ça fait trois cents dollars par mois jusqu'en mars, puis on revient à cent. L'application montre les deux chiffres, pour que tu ne sois pas surprise.

ÉLISE: J'aime bien. C'est concret, et ça ne juge pas.

THOMAS: Et c'est exactement le genre de suggestion qui reste vérifiable. On voit les paiements de l'an dernier qui ont servi de base. Pas de boîte noire.

## Les flux de trésorerie

ÉLISE: Passons aux flux de trésorerie. C'est quoi, exactement, la différence avec le budget ?

THOMAS: Le budget, c'est ce que tu prévois. Les flux de trésorerie, c'est ce qui s'est vraiment passé. Combien est entré, combien est sorti, et par où.

ÉLISE: Le relevé de compte, en somme.

THOMAS: En mieux. Sure propose une vue que j'aime beaucoup : un diagramme en flux, avec les revenus à gauche, qui se divisent en grandes catégories de dépenses et en épargne à droite. Chaque flux a une épaisseur proportionnelle au montant.

ÉLISE: Ah oui, ces diagrammes qui ressemblent à des rivières.

THOMAS: C'est ça. Et d'un seul coup d'œil, tu vois que ton loyer est la plus grosse rivière, que la restauration est plus large que tu ne pensais, et que l'épargne est… un petit ruisseau.

ÉLISE: Aïe.

THOMAS: Mais c'est utile, ce petit ruisseau. Parce que tant qu'on ne le voit pas, on ne le change pas.

ÉLISE: Et là, il y a un piège qu'on a déjà évoqué, non ? Le double comptage ?

THOMAS: Exactement, et c'est le piège numéro un des flux de trésorerie. Si tu transfères mille dollars de ton compte chèques vers ton compte épargne, ce n'est ni un revenu ni une dépense. Si l'application le compte comme une dépense, ton diagramme est faux.

ÉLISE: Pareil pour le paiement de la carte de crédit.

THOMAS: Pareil. Tes achats sur la carte sont déjà comptés comme dépenses. Le paiement de la carte, c'est juste un transfert. Tout le travail de l'épisode cinq sert ici : les transferts sont reconnus et exclus des revenus et des dépenses.

ÉLISE: Et les placements ? Si je verse cinq cents dollars dans mon CELI ?

THOMAS: Alors ce n'est pas une dépense non plus. C'est de l'épargne qui change de forme. Dans le diagramme, ça apparaît dans la branche épargne et investissement. Et ça nous donne un chiffre que je trouve plus important que tous les autres.

ÉLISE: Lequel ?

THOMAS: Le taux d'épargne. La part de tes revenus nets que tu n'as pas dépensée. Si tu gagnes cinq mille dollars nets par mois et que tu en gardes sept cent cinquante, ton taux d'épargne est de quinze pour cent.

ÉLISE: Et c'est plus important que la valeur nette ?

THOMAS: Hmm, pas plus important, mais plus actionnable. Ta valeur nette dépend beaucoup des marchés, on l'a vu dans l'épisode six. Ton taux d'épargne, lui, dépend presque entièrement de toi.

ÉLISE: D'accord, c'est un bon argument.

THOMAS: Et c'est là qu'on boucle avec hier : les revenus de dividendes apparaissent dans la colonne des revenus, à part du salaire. Et l'application peut montrer quelle part de tes dépenses courantes tes revenus passifs couvrent déjà.

ÉLISE: Genre, mes dividendes paient mon abonnement internet.

THOMAS: Exactement ! C'est petit, mais c'est très motivant.

## Prévoir le mois qui vient

ÉLISE: Bon, on sait ce qui s'est passé. Mais est-ce que l'application peut me dire ce qui va se passer ?

THOMAS: Dans une certaine mesure, oui. C'est la prévision de trésorerie. On prend ton solde actuel, on ajoute les revenus attendus, on retire les dépenses récurrentes connues, et on trace la courbe du solde pour les trente ou soixante prochains jours.

ÉLISE: Et ça sert à quoi, concrètement ?

THOMAS: À éviter le découvert. Imagine : ton loyer passe le premier du mois, ta paie arrive le deux, et ton compte est un peu juste. La courbe plonge sous zéro pendant une journée. L'application te prévient une semaine avant.

ÉLISE: Ah, ça, c'est vraiment utile. Et elle connaît la date de ma paie comment ?

THOMAS: Toujours par ton historique. Si tu es payée toutes les deux semaines le jeudi depuis un an, elle le repère. Et tu peux corriger, évidemment. Si tu as changé d'emploi, tu lui dis.

ÉLISE: Et les dépenses variables ? L'épicerie, ce n'est pas un montant fixe.

THOMAS: Pour celles-là, on utilise une estimation prudente. Pas la moyenne, plutôt la médiane des derniers mois, et une petite marge. Et on dessine une bande d'incertitude autour de la courbe, plutôt qu'une ligne trop précise.

ÉLISE: Comme les dividendes estimés en pointillés, hier.

THOMAS: Même principe. Ce qui est confirmé est plein, ce qui est estimé est en pointillés. On ne fait jamais passer une prévision pour un fait.

## Ce que l'IA locale fait, et ce qu'elle ne fait pas

ÉLISE: Et le moteur de recommandation, dans tout ça ? On construit une application avec de l'IA, je te rappelle.

THOMAS: Je n'ai pas oublié. Alors, première chose que l'IA locale fait bien : proposer un premier budget. Tu ouvres l'écran du budget pour la première fois, et au lieu d'une page blanche, l'application te propose des montants basés sur tes trois à six derniers mois.

ÉLISE: Donc le budget initial, c'est ce que je dépense déjà.

THOMAS: Oui, et c'est volontaire. Un budget qui part de la réalité est un budget qu'on garde. Un budget idéal, tiré de nulle part, on l'abandonne en deux semaines.

ÉLISE: Et ensuite ?

THOMAS: Ensuite, elle repère les écarts qui méritent ton attention. Par exemple : « Vos dépenses de restaurant ont augmenté de quarante pour cent sur trois mois. » Ou : « Trois abonnements de diffusion vidéo sont actifs en même temps. »

ÉLISE: Ah, ça, ça me concerne directement.

THOMAS: Et moi aussi, je l'avoue. Mais, attention, il y a des choses qu'elle ne fait pas. Elle ne te dit pas que tu dépenses trop en restaurant. Elle te montre le changement. C'est à toi de décider si c'est un problème ou un choix assumé.

ÉLISE: Hmm, je ne suis pas sûre. Si quelqu'un est vraiment en difficulté, ce n'est pas un peu lâche de juste montrer des chiffres ?

THOMAS: C'est une vraie question. Je dirais : elle peut être claire sans être moralisatrice. Si ta courbe de trésorerie va sous zéro, elle le dit clairement, en premier. Mais elle ne te fait pas la morale sur ton café du matin.

ÉLISE: D'accord, ça me va. Et tout ça tourne sur le Mac ?

THOMAS: Tout. La détection des dépenses récurrentes, c'est du calcul classique, des dates et des montants. Les phrases d'explication, c'est le petit modèle local. Rien ne part sur internet, et chaque suggestion indique sur quelles transactions elle s'appuie.

ÉLISE: Et pas de conseil financier personnalisé.

THOMAS: Jamais. Des constats, des calculs, des options. La décision reste la tienne.

## La revue du mois

ÉLISE: Il y a un moment que j'aimerais qu'on aborde : la fin du mois. Parce qu'un budget, ça ne vit que si on y revient.

THOMAS: Tout à fait d'accord. Et c'est souvent là que les applications échouent : soit elles t'envoient une notification par jour, soit elles ne te disent rien et tu oublies qu'elles existent.

ÉLISE: Alors on fait quoi ?

THOMAS: Une revue mensuelle, courte, qu'on lance soi-même. Un peu comme le bilan mensuel de l'épisode six, mais côté dépenses. Cinq minutes, pas plus.

ÉLISE: Et il y a quoi, dedans ?

THOMAS: Trois questions. Qu'est-ce qui s'est passé ce mois-ci, avec le diagramme des flux et le taux d'épargne. Qu'est-ce qui a dérapé, avec les deux ou trois catégories les plus éloignées du prévu. Et qu'est-ce qu'on ajuste pour le mois prochain.

ÉLISE: Et si une catégorie dérape tous les mois ?

THOMAS: Alors c'est sans doute le budget qui est faux, pas toi. Si tu prévois trois cents dollars d'épicerie et que tu en dépenses quatre cents depuis six mois, l'application te propose d'ajuster le montant. Un budget irréaliste, c'est un budget qu'on finit par ignorer.

ÉLISE: J'aime bien cette idée. Le budget s'adapte à la vie, et pas l'inverse.

THOMAS: Dans une certaine limite, quand même. Si toutes les catégories augmentent en même temps, la revue le montre aussi, avec l'effet sur le taux d'épargne. Ajuster, oui, mais en voyant clairement ce que ça coûte.

ÉLISE: Et le mode enveloppes, dans la revue ?

THOMAS: Il ajoute une étape : décider quoi faire des restes. Les enveloppes qui ont un surplus peuvent le garder, ou le verser vers l'épargne ou vers une provision. Et c'est souvent le moment le plus agréable du mois, honnêtement.

ÉLISE: Ah oui ? Distribuer ce qui reste ?

THOMAS: Oui ! C'est le seul moment où le budget te donne de l'argent au lieu de t'en retirer. Enfin, en apparence.

## Un exemple concret

ÉLISE: On fait un exemple ? Prenons Karim et Sophie. Un couple à Montréal, deux salaires, un enfant.

THOMAS: Va pour Karim et Sophie. Ils importent leurs relevés des six derniers mois, comme on l'a vu dans l'épisode quatre. Les transactions sont catégorisées, les transferts entre leurs comptes sont reconnus.

ÉLISE: Et la première chose qu'ils voient ?

THOMAS: Le diagramme des flux. Sept mille dollars nets par mois entrent. Le loyer, la garderie et l'épicerie font les trois plus grosses rivières. Et leur taux d'épargne moyen est de huit pour cent.

ÉLISE: Ils pensaient que c'était plus ?

THOMAS: Ils pensaient quinze. Et l'écart s'explique en partie par les dépenses irrégulières qu'ils oubliaient : l'assurance habitation, les cours de natation du petit, un voyage l'été dernier.

ÉLISE: Alors l'application propose des provisions.

THOMAS: Voilà. Quatre lignes, pour un total d'environ trois cent cinquante dollars par mois. Ils en acceptent trois, et ils refusent celle du voyage, parce qu'ils ont décidé de ne pas voyager cette année.

ÉLISE: Et c'est leur choix.

THOMAS: C'est leur choix. Ensuite, Sophie veut essayer le mode enveloppes. Karim, lui, préfère le simple suivi. Et… ils peuvent avoir chacun leur vue sur le même budget.

ÉLISE: Sérieusement ? Ça évite des disputes, ça.

THOMAS: Peut-être pas toutes. Et une précision : comme tout reste sur le Mac, il n'y a pas de synchronisation dans un nuage. S'ils veulent travailler chacun sur son ordinateur, ils s'échangent un fichier chiffré, ou ils utilisent le même Mac. C'est un compromis assumé.

ÉLISE: Et la prévision ?

THOMAS: Elle leur signale que fin janvier, avec l'assurance et la garderie qui tombent la même semaine, le compte chèques sera un peu juste. Ils déplacent cinq cents dollars de l'épargne une semaine avant. Pas de découvert, pas de frais.

ÉLISE: C'est moins spectaculaire qu'un rendement boursier, mais c'est très réel.

THOMAS: Honnêtement, pour la plupart des ménages, c'est là que se joue l'essentiel.

## Conclusion

ÉLISE: On résume ?

THOMAS: On résume. Un : deux façons de faire un budget. Le suivi par catégories, simple et visuel, comme dans Sure. Et les enveloppes, plus exigeantes mais très honnêtes, comme dans Banktivity. Coffre-Fort propose les deux, sur les mêmes données.

ÉLISE: Deux : les dépenses irrégulières se préparent avec des provisions, que l'application détecte dans ton historique et te propose sans jamais les imposer.

THOMAS: Trois : les flux de trésorerie montrent ce qui s'est vraiment passé, à condition d'exclure les transferts et les paiements de carte. Et le chiffre clé, c'est le taux d'épargne.

ÉLISE: Quatre : la prévision de trésorerie trace le solde des prochaines semaines, avec ce qui est confirmé en plein et ce qui est estimé en pointillés.

THOMAS: Et cinq : l'IA locale propose un premier budget réaliste et signale les écarts, mais elle constate, elle ne juge pas.

ÉLISE: Et demain ?

THOMAS: Demain, dans l'épisode douze, on revient au portefeuille pour l'analyser en profondeur : l'allocation, l'exposition géographique et sectorielle, et comment regarder à l'intérieur des F N B.

ÉLISE: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
