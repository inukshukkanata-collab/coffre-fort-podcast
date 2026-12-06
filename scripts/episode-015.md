# Coffre-Fort — Épisode 15 : Les cours de marché sans fuite de données

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 20 minutes.*

---

## Ouverture

ÉLISE: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit une application de patrimoine qui garde toutes vos données sur votre Mac. Je suis Élise.

THOMAS: Et moi, Thomas. Hier, on a passé le portefeuille aux rayons X. Les concentrations cachées dans les F N B, les grappes de risque, le fonds d'urgence.

ÉLISE: Et une règle qui m'a marquée : la fraîcheur des données. Un diagnostic calculé sur des prix périmés, on préfère ne pas l'afficher.

THOMAS: Ce qui nous amène tout droit au sujet du jour.

ÉLISE: Épisode quinze : les cours de marché sans fuite de données.

THOMAS: Et honnêtement, c'est la question qu'on me pose le plus souvent quand je parle du projet. Les gens me disent : d'accord, aucune connexion, c'est beau. Mais alors, comment tu sais combien vaut ton portefeuille ce matin ?

ÉLISE: C'est vrai que c'est la première objection. Kubera, Finary, getquin, ils mettent tous les prix à jour tout seuls, en continu.

THOMAS: Oui, parce qu'ils sont connectés. À ton courtier, à des fournisseurs de données, à leurs propres serveurs. Nous, on a fait un autre choix, et il faut l'assumer jusqu'au bout.

ÉLISE: Alors aujourd'hui, la promesse, c'est quoi ?

THOMAS: Montrer qu'on peut avoir des prix suffisamment frais pour bien gérer son patrimoine, sans jamais laisser sortir la liste de ce qu'on possède.

ÉLISE: D'accord. Mais avant les solutions, je veux comprendre le problème. Parce que franchement, demander le cours d'une action, ça me paraît anodin.

## Pourquoi demander un cours, c'est déjà se dévoiler

THOMAS: Alors faisons l'expérience. Imagine que ton application envoie, chaque matin à sept heures, une requête à un serveur de cotations. Et dans cette requête, il y a cinq symboles boursiers.

ÉLISE: D'accord.

THOMAS: Le serveur, lui, il voit quoi ? Il voit ton adresse I P, l'heure, et ces cinq symboles. Tous les jours. Toujours les mêmes.

ÉLISE: Bon, il voit que quelqu'un s'intéresse à cinq titres.

THOMAS: Pas quelqu'un. Toi, à cette adresse. Et cinq titres, ce n'est pas rien. Si tu as un gros F N B mondial, bon, des centaines de milliers de gens l'ont aussi. Mais si tu as en plus une petite minière de la Bourse de croissance, une action d'une entreprise régionale, et le fonds commun maison de ta caisse populaire…

ÉLISE: Ah oui. La combinaison devient unique.

THOMAS: Exactement. C'est comme une empreinte digitale. Chaque titre pris seul est banal, mais la liste complète, elle, te désigne presque à coup sûr.

ÉLISE: Et le jour où j'achète un nouveau titre, la requête change.

THOMAS: Voilà. Le serveur voit apparaître un sixième symbole le lendemain d'un achat. Il voit disparaître un titre quand tu vends. En fait, il reconstruit ton historique de transactions sans jamais avoir vu une seule transaction.

ÉLISE: Hmm. Mais il ne voit pas les quantités, quand même.

THOMAS: Non, et c'est un bon point. Il ne sait pas si tu as dix actions ou dix mille. Mais il sait ce que tu détiens, depuis quand, et à quelle adresse. Et ça, c'est déjà beaucoup.

ÉLISE: Et il y a les clés d'accès, non ? La plupart des services de données gratuits demandent de s'inscrire.

THOMAS: Ah, ça, c'est le piège le plus sournois. Tu crées un compte gratuit avec ton courriel pour obtenir une clé. Et maintenant, chaque requête est signée de ton nom. Ce n'est plus une adresse I P anonyme, c'est toi, avec ton adresse courriel, et ta liste de titres.

ÉLISE: Sérieusement, je n'y avais jamais pensé. On colle sa clé dans l'application comme on mettrait un mot de passe, sans se dire que c'est une étiquette.

THOMAS: Et si tu passes par un réseau privé virtuel pour cacher ton adresse, ça aide un peu, mais ça ne règle pas le fond. Le contenu de la requête, la liste, reste la même. Ce qui te trahit, ce n'est pas d'où tu parles, c'est ce que tu demandes.

ÉLISE: Donc on revient à notre modèle de menace de l'épisode deux.

THOMAS: Oui. On avait dit : aucune donnée sur le patrimoine ne sort du Mac. Et la liste de tes placements, c'est une donnée sur ton patrimoine. Peut-être même la plus révélatrice après les montants.

ÉLISE: D'accord, je suis convaincue. Mais alors, je fais comment pour connaître la valeur de mon portefeuille ?

## Le mode hors ligne assumé : des prix toujours datés

THOMAS: Première réponse, et c'est le mode par défaut de l'application : on ne va rien chercher du tout.

ÉLISE: Rien du tout ?

THOMAS: Rien. L'application fonctionne entièrement hors ligne, et chaque prix qu'elle connaît porte une date et une source.

ÉLISE: Attends, attends. Ça veut dire que ma valeur nette affiche des prix d'il y a deux semaines ?

THOMAS: Ça peut arriver, oui. Mais elle te le dit. C'est ça, le principe clé : un prix n'est jamais juste un nombre, c'est un nombre avec une date. Et l'interface affiche toujours « valeur au trois décembre » plutôt qu'une fausse impression de temps réel.

ÉLISE: Hmm, je ne suis pas complètement d'accord que ce soit suffisant. Si je regarde mon tableau de bord et que la moitié des prix datent d'un mois, je vais prendre des décisions sur du vent.

THOMAS: Et c'est exactement pour ça qu'on a la règle de fraîcheur d'hier. Si un titre important n'a pas de prix récent, le tableau de bord le signale, et les diagnostics qui en dépendent se mettent en pause.

ÉLISE: D'accord. Et c'est quoi, récent ?

THOMAS: Ça dépend de l'usage, et c'est réglable. Mais pour gérer un patrimoine à long terme, soyons honnêtes, tu n'as pas besoin du prix à la seconde. Une valeur à une semaine près, c'est largement suffisant pour suivre ton allocation, ta valeur nette, tes objectifs.

ÉLISE: Bon. Et techniquement, ça ressemble à quoi, cette table de prix ?

THOMAS: Une table toute simple. Pour chaque instrument : une date, un prix, une devise, et une source. La source, c'est par exemple saisie manuelle, relevé du courtier, fichier importé, ou module de cotation. Et on ajoute un petit indicateur de confiance.

ÉLISE: Confiance ?

THOMAS: Oui. Un prix lu sur un relevé officiel, c'est solide. Un prix que tu as tapé à la main un soir, avec peut-être une faute de frappe, c'est un peu moins sûr. Et un prix déduit, par exemple le prix de ta dernière transaction, c'est encore moins sûr.

ÉLISE: Et quand il n'y a aucun prix ?

THOMAS: Alors on descend une échelle, toujours de façon visible. D'abord le prix le plus récent connu, avec sa date. Sinon, le prix de ta dernière transaction sur ce titre. Et en dernier recours, le coût d'achat. Mais chaque fois, l'écran le dit : « valorisé au coût d'achat, faute de prix ».

ÉLISE: Et jamais d'interpolation ?

THOMAS: Jamais en silence. On ne va pas inventer un prix entre deux dates en traçant une ligne droite et le présenter comme un vrai cours. Sur un graphique historique, à la limite, on peut relier deux points connus, mais avec un trait différent, pointillé, pour que l'œil comprenne que c'est une estimation.

## Les prix qui arrivent déjà dans tes relevés

ÉLISE: Bon, mais je ne vais pas taper cinquante prix à la main tous les dimanches.

THOMAS: Et tu n'auras presque jamais à le faire. Parce que la bonne nouvelle, c'est que les prix, tu les reçois déjà.

ÉLISE: Ah oui ? Où ça ?

THOMAS: Dans tout ce que tu importes depuis l'épisode quatre. Pense à ton relevé mensuel de courtage. Il y a quoi dessus ?

ÉLISE: Mes positions, les quantités… et la valeur de marché à la fin du mois.

THOMAS: Exactement. Donc le prix unitaire de chaque titre, à une date précise, certifié par ton courtier. C'est une source de prix gratuite, officielle, et qui n'a demandé aucune connexion de la part de l'application.

ÉLISE: D'accord, mais une fois par mois, c'est peu.

THOMAS: C'est une base. Et il y a mieux. Le format O F X, celui qu'on avait vu pour les importations, contient une section pour les positions de placement. Pour chaque titre, il y a le prix unitaire, la valeur de marché, et la date à laquelle ce prix a été établi.

ÉLISE: Donc chaque fois que je télécharge un fichier de mon courtier pour importer mes transactions…

THOMAS: Tu importes aussi des prix frais, du jour même ou de la veille. Sans le savoir. L'importateur les range directement dans la table des prix, avec la source « relevé du courtier » et une confiance élevée.

ÉLISE: Ah, c'est malin. Et pour les relevés en P D F ?

THOMAS: Même chose. La reconnaissance de texte locale extrait le tableau des positions, et le modèle de langage sur l'appareil aide à repérer quelle colonne est le prix, laquelle est la quantité. Mais attention : le modèle ne fournit jamais le prix lui-même, il pointe une case du document, et on vérifie que prix fois quantité redonne bien la valeur de marché imprimée.

ÉLISE: La vérification croisée. On l'a vue souvent, celle-là.

THOMAS: C'est un réflexe qu'on garde partout. Le chiffre vient du document, l'IA ne fait que l'aider à le trouver.

ÉLISE: Et si je veux des prix plus fréquents, sans module de connexion ?

THOMAS: Alors il y a l'import de fichier de cours. Beaucoup de sites financiers permettent de télécharger l'historique d'un titre en C S V depuis ton navigateur. C'est toi qui vas sur le site, avec ton navigateur habituel, et tu glisses le fichier dans l'application.

ÉLISE: Hmm, mais là, c'est moi qui fuis, non ? Le site voit que je consulte ce titre.

THOMAS: Tu as raison, et c'est important de le dire. La fuite n'est pas nulle. Mais elle est différente. Tu consultes un titre parmi des milliers d'autres pages, dans une navigation que tu contrôles, peut-être en navigation privée, peut-être pas le même jour que les autres titres. Ça ne ressemble pas à une requête automatique qui envoie la liste complète tous les matins à la même heure.

ÉLISE: Donc c'est moins une empreinte qu'une série de visites dispersées.

THOMAS: Voilà. Et surtout, c'est toi qui décides, en conscience. L'application, elle, n'a toujours aucun droit réseau.

ÉLISE: Et pour les fonds communs ? Ceux de ma banque n'ont même pas de symbole boursier.

THOMAS: C'est un cas classique au Canada. La valeur liquidative, la V L, est publiée chaque jour par le gestionnaire. Elle apparaît sur tes relevés, et on peut la saisir à la main. Pour ces fonds, une mise à jour mensuelle, c'est souvent tout ce dont on a besoin, d'autant qu'ils bougent généralement moins qu'une action seule.

ÉLISE: D'accord. Et la saisie manuelle, elle est pénible ou pas ?

THOMAS: On la rend la plus douce possible. Un écran qui liste uniquement les titres dont le prix est trop vieux, triés par poids dans ton patrimoine. Tu tapes cinq ou six chiffres, et c'est fait. Et un contrôle de vraisemblance : si tu tapes un prix dix fois plus grand que le précédent, l'application te demande si tu n'as pas oublié une virgule.

## Le module optionnel, enfermé dans sa propre boîte

ÉLISE: Bon. Tout ça me va pour moi. Mais il y a des gens qui veulent absolument des prix automatiques. Tu leur dis quoi ? Allez voir ailleurs ?

THOMAS: Non. On leur propose un module optionnel. Mais construit d'une façon très particulière.

ÉLISE: Vas-y, explique.

THOMAS: D'abord, l'application principale, celle qui contient ta base de données chiffrée, n'a toujours aucun droit réseau. On verra ça en détail à l'épisode trente et un, mais sur macOS, une application dans le bac à sable doit déclarer explicitement qu'elle a le droit de se connecter. Notre application ne le déclare pas. Le système l'empêche donc de sortir, même si un jour un bogue ou une bibliothèque malveillante essayait.

ÉLISE: D'accord.

THOMAS: Le module de cotation, lui, est un petit programme séparé. Un service à part, avec son propre bac à sable, et le droit de se connecter. Mais il n'a pas accès à ta base de données. Il ne voit ni tes montants, ni tes comptes, ni tes transactions.

ÉLISE: Attends. S'il ne voit rien, comment il sait quels prix aller chercher ?

THOMAS: Excellente question, et c'est tout le cœur du sujet. Il y a deux façons de faire. La mauvaise, c'est que l'application lui donne la liste de tes symboles. Là, on a juste déplacé la fuite.

ÉLISE: Et la bonne ?

THOMAS: La bonne, c'est que le module ne demande jamais tes titres à toi. Il télécharge des fichiers généraux, les mêmes pour tout le monde, et c'est l'application principale qui, une fois le fichier rapatrié, pioche localement les prix qui l'intéressent.

ÉLISE: Ah, d'accord. Le serveur voit que tu télécharges le gros fichier, mais pas ce que tu en fais.

THOMAS: Exactement. On en reparle dans une minute, parce que c'est la partie la plus élégante. Mais avant, quelques règles de conduite pour ce module.

ÉLISE: Je t'écoute.

THOMAS: Il est désactivé par défaut. Tu l'actives toi-même, dans les réglages, avec un texte clair qui explique ce qui sortira. Il n'utilise pas de clé personnelle liée à ton courriel quand on peut l'éviter. Il fonctionne à heure fixe, ou à une heure aléatoire dans une fenêtre, mais jamais juste après une transaction, pour ne pas trahir tes achats par le timing.

ÉLISE: C'est subtil, ça. Si le module se réveille juste après que j'ai acheté quelque chose, ça donne un indice.

THOMAS: Oui. Et la dernière règle, peut-être la plus importante : un journal. Chaque requête sortante est notée, avec l'heure, l'adresse contactée, la taille, et le contenu exact de la demande. Tu peux l'ouvrir à tout moment et lire noir sur blanc ce qui est sorti de ton Mac.

ÉLISE: Et si je ne fais pas confiance au journal ? Après tout, c'est l'application qui l'écrit.

THOMAS: Tu as parfaitement raison de te méfier. Alors tu vérifies de l'extérieur. Il existe des pare-feu applicatifs pour Mac, comme LuLu, qui est gratuit et libre, ou Little Snitch. Ils te montrent chaque connexion, programme par programme. Tu dois y voir l'application principale ne jamais rien tenter, et le module ne contacter que les adresses annoncées.

ÉLISE: Et les données qui reviennent ? Parce qu'un fichier venu d'Internet, ce n'est pas forcément gentil.

THOMAS: Très bonne remarque. Tout ce qui arrive est traité comme non fiable. Le format est lu de manière stricte, champ par champ, sans jamais exécuter quoi que ce soit. Et on applique des contrôles : un prix qui bouge de quarante pour cent en une journée sur un gros F N B, c'est suspect, on le met de côté et on te demande confirmation.

ÉLISE: Comme pour la saisie manuelle.

THOMAS: Oui, mêmes règles de vraisemblance, peu importe la source.

## Télécharger tout pour ne rien révéler

ÉLISE: Bon, reviens à ton idée élégante. Télécharger des fichiers généraux. Ça marche vraiment ?

THOMAS: Commençons par l'exemple le plus simple : les taux de change. Tu te souviens de l'épisode neuf, sur les portefeuilles multidevises ?

ÉLISE: Oui. Il nous faut le taux du dollar américain, de l'euro, chaque jour.

THOMAS: Eh bien, la Banque du Canada publie chaque jour ouvrable ses taux de change pour une vingtaine de devises. La Banque centrale européenne fait pareil avec ses taux de référence de l'euro, dans un petit fichier que tout le monde peut télécharger.

ÉLISE: Et ce fichier est le même pour tout le monde.

THOMAS: Le même, au caractère près. Donc quand le module le télécharge, la banque centrale apprend une seule chose : quelqu'un, quelque part, s'intéresse aux taux de change. Comme des milliers d'autres personnes, d'entreprises, de logiciels comptables.

ÉLISE: Elle ne sait pas si j'ai des euros ou des francs suisses.

THOMAS: Non. C'est l'application, chez toi, qui choisit les deux ou trois lignes utiles dans le fichier. Le reste est jeté.

ÉLISE: D'accord, pour les devises, c'est parfait. Mais pour les actions ? Il y a des dizaines de milliers de titres dans le monde.

THOMAS: Le principe reste le même : demander large. Au lieu de demander tes cinq titres, tu télécharges les cours de clôture d'un ensemble beaucoup plus grand. Par exemple tous les titres d'une bourse, ou les principaux F N B canadiens et américains.

ÉLISE: En gros, on se cache dans la foule.

THOMAS: Exactement. Plus l'ensemble téléchargé est grand et commun, plus ta demande ressemble à celle de tout le monde. Et un fichier de cours de clôture, même pour des milliers de titres, pèse moins lourd qu'une photo de ton téléphone.

ÉLISE: Mais il reste le cas de ma petite minière, qui n'est dans aucun gros fichier.

THOMAS: Oui, et là il faut être honnête. Pour les titres rares, il n'y a pas de solution parfaite. Soit tu acceptes une saisie manuelle de temps en temps, soit tu acceptes, en conscience, une requête individuelle pour ce titre.

ÉLISE: Et on ne pourrait pas noyer le titre dans des faux ? Je demande ma minière et vingt autres au hasard ?

THOMAS: On appelle ça des leurres. Ça aide un peu, mais je suis assez sceptique. Si tu demandes tous les jours la même minière et vingt titres qui changent au hasard, un observateur patient voit vite lequel revient toujours. Il faudrait que les leurres soient stables et crédibles, et ça devient compliqué pour un gain modeste.

ÉLISE: Donc tu préfères la transparence à l'astuce.

THOMAS: Oui. L'application te montre, titre par titre, comment son prix est obtenu : via un fichier général, via ton relevé, ou par une requête individuelle qui révèle ce titre. Et c'est toi qui choisis, titre par titre.

ÉLISE: Ça me plaît. Une sorte de feu tricolore de la vie privée, mais sans le rouge alarmiste.

THOMAS: Plutôt trois mentions simples : « rien ne sort », « fichier commun », « révèle ce titre ». Des mots, pas des couleurs qui font peur.

ÉLISE: Et le moteur de recommandation, dans tout ça ?

THOMAS: Il se nourrit de la table des prix, quelle que soit la source. Et il hérite de la date de chaque prix. Une recommandation sur ton allocation affichera toujours « calculé avec des prix du cinq décembre ». L'IA locale peut même te l'expliquer en clair : « Trois de tes titres n'ont pas été mis à jour depuis un mois, ce qui représente vingt pour cent de ton patrimoine. Cette analyse est donc approximative. »

ÉLISE: Sans inventer un prix pour combler le trou.

THOMAS: Surtout pas. Le modèle de langage n'a aucune idée du cours d'une action aujourd'hui. Ses connaissances s'arrêtent à la date de son entraînement. S'il te donne un prix, c'est forcément une invention. C'est pour ça qu'il n'a tout simplement pas le droit d'en produire.

## Exemple concret : le dimanche matin d'Élise

ÉLISE: Bon, je propose qu'on teste tout ça sur moi. Un patrimoine imaginaire, mais réaliste.

THOMAS: Vas-y.

ÉLISE: J'ai un F N B indiciel mondial dans mon C E L I. Quelques actions d'une grande entreprise américaine dans mon R E E R. Un fonds commun de ma caisse, sans symbole. Une petite minière achetée sur un coup de tête. Et un compte d'épargne en euros, qui me reste de mes années en France.

THOMAS: Un portefeuille très typique, avec juste ce qu'il faut de complications.

ÉLISE: Premier scénario : je refuse tout module. Zéro connexion.

THOMAS: Alors ton dimanche, ça donne quoi ? Le premier du mois, tu télécharges tes relevés et les fichiers O F X de ton courtier, comme pour tes transactions. Tu les glisses dans l'application. Résultat : ton F N B, ton action américaine et ta minière ont un prix au dernier jour ouvrable, avec la source « relevé du courtier ».

ÉLISE: Et le fonds de la caisse ?

THOMAS: Son relevé arrive en P D F. L'application lit la valeur liquidative, vérifie qu'elle redonne bien la valeur imprimée, et l'enregistre.

ÉLISE: Et mes euros ?

THOMAS: Ton relevé bancaire français donne ton solde en euros. Pour le convertir en dollars canadiens, il faut un taux. Sans module, tu le saisis à la main, une fois par mois, depuis le taux affiché par ta banque ou dans le journal. Une minute de travail.

ÉLISE: Et entre deux relevés ?

THOMAS: Le tableau de bord affiche ta valeur nette au premier du mois, clairement datée. Et si un dimanche tu as envie d'une mise à jour, l'écran « prix à rafraîchir » te propose tes trois plus grosses positions. Tu tapes trois chiffres, et ta valeur nette est à jour à quatre-vingt-dix pour cent près.

ÉLISE: Ah, parce que les trois plus grosses positions font l'essentiel de la valeur.

THOMAS: Voilà. On ne te demande pas de tout mettre à jour, juste ce qui compte vraiment.

ÉLISE: Deuxième scénario : j'active le module, en mode fichiers communs uniquement.

THOMAS: Alors chaque soir de semaine, le module télécharge le fichier de taux de la Banque du Canada et un fichier de cours de clôture des principaux F N B et grandes actions nord-américaines. Ton F N B mondial et ton action américaine sont dedans. Tes euros aussi, via les taux de change.

ÉLISE: Et ma minière ?

THOMAS: Elle n'est pas dans le fichier. L'application te le dit : « Ce titre n'est couvert par aucun fichier commun. Voulez-vous le mettre à jour manuellement, ou autoriser une requête qui révèle ce titre ? »

ÉLISE: Et je réponds manuellement, parce que franchement, la minière, je ne veux même pas qu'on sache que je l'ai.

THOMAS: Un choix très sain.

ÉLISE: Et dans le journal, je vois quoi ?

THOMAS: Deux lignes par jour. Une vers la Banque du Canada, une vers le fournisseur du fichier de cours. Chacune avec la taille téléchargée, et la mention : « Aucune donnée personnelle envoyée. »

## Conclusion

ÉLISE: Bon, on résume ?

THOMAS: On résume. Un : demander un cours de bourse, ce n'est pas anodin. La liste de tes titres, répétée chaque jour, est une empreinte qui te désigne, et une clé d'accès liée à ton courriel signe chaque requête de ton nom.

ÉLISE: Deux : par défaut, l'application fonctionne hors ligne, et chaque prix porte une date, une source et un niveau de confiance. Quand elle ne sait pas, elle le dit, et elle n'interpole jamais en silence.

THOMAS: Trois : la plupart des prix arrivent déjà dans tes relevés et tes fichiers O F X, avec une vérification croisée prix fois quantité. La saisie manuelle se limite aux titres qui comptent, avec des contrôles de vraisemblance.

ÉLISE: Quatre : pour ceux qui veulent des prix automatiques, un module optionnel, désactivé par défaut, dans son propre bac à sable, sans accès à la base de données, avec un journal lisible et vérifiable de l'extérieur.

THOMAS: Cinq : ce module télécharge des fichiers communs, les mêmes pour tout le monde, comme les taux de la Banque du Canada, et l'application choisit localement ce qui l'intéresse. Pour les titres rares, c'est toi qui décides, titre par titre.

ÉLISE: Et six : l'IA locale explique la fraîcheur des prix, mais n'en invente jamais un.

THOMAS: Et le message à retenir : ce qui te trahit, ce n'est pas d'où tu parles, c'est ce que tu demandes. Alors on demande à la foule, pas pour soi.

ÉLISE: Joli. Et demain ?

THOMAS: Demain, épisode seize, on attaque un gros morceau : la fiscalité canadienne. C E L I, R E E R, CELIAPP, R E E E, les gains en capital, et le fameux prix de base rajusté.

ÉLISE: Le cauchemar de tous ceux qui ont un jour vendu un F N B acheté en plusieurs fois.

THOMAS: Exactement. On verra comment l'application le calcule pour toi, sans erreur et sans rien envoyer à personne. Merci de nous avoir écoutés.

ÉLISE: À demain, dans Coffre-Fort.

THOMAS: À demain !
