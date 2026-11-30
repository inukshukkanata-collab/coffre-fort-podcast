# Coffre-Fort — Épisode 1 : La vision, les principes et la carte du territoire

*Podcast quotidien sur la construction d'une application de gestion de patrimoine personnel 100 % locale sur Mac, avec un moteur de recommandation IA.*
*Animateurs : Thomas et Élise. Durée : environ 15 minutes.*

---

## Ouverture

THOMAS: Bonjour et bienvenue dans Coffre-Fort, le podcast où l'on construit, épisode après épisode, une application de gestion de patrimoine personnel. Je suis Thomas.

ÉLISE: Et moi, c'est Élise. Et dès ce premier épisode, on pose une règle simple, presque radicale : aucune de vos données financières ne quittera votre Mac. Jamais.

THOMAS: Pas de serveur. Pas de compte en ligne. Pas de connexion à votre banque ou à votre courtier. Tout se passe sur votre machine.

ÉLISE: Et pourtant, on veut une application aussi puissante que les meilleures du marché, avec en prime un moteur de recommandation basé sur l'intelligence artificielle. Ça a l'air contradictoire. C'est justement ce qui rend le projet passionnant.

THOMAS: Dans cet épisode, on va faire trois choses. D'abord, expliquer pourquoi ce projet existe. Ensuite, poser les principes de sécurité qui guideront chaque décision. Et enfin, faire le tour des applications de référence, pour savoir ce qu'on veut leur emprunter. On terminera avec le plan de la série.

## Pourquoi ce projet

ÉLISE: Commençons par le pourquoi. Thomas, aujourd'hui, si je veux suivre mon patrimoine, j'ai l'embarras du choix. Pourquoi en construire une de plus ?

THOMAS: Parce que presque toutes ces applications reposent sur le même modèle : vous leur donnez accès à vos comptes, souvent via un agrégateur bancaire, et vos données sont stockées sur leurs serveurs. C'est pratique, mais ça veut dire que l'historique complet de votre vie financière, vos soldes, vos transactions, vos placements, votre valeur nette, tout ça vit chez quelqu'un d'autre.

ÉLISE: Et ce quelqu'un d'autre peut se faire pirater, être racheté, changer ses conditions d'utilisation, augmenter ses prix ou tout simplement fermer boutique. On l'a déjà vu : des applications de finances personnelles populaires ont disparu du jour au lendemain, et leurs utilisateurs ont dû exporter leurs données en catastrophe.

THOMAS: Il y a aussi la question des identifiants. Connecter un agrégateur, c'est souvent lui confier un accès permanent à vos comptes. Notre position est claire : la meilleure façon de protéger une donnée, c'est de ne jamais la transmettre.

ÉLISE: Donc l'idée, c'est une application qui vous appartient vraiment. Vos fichiers, sur votre disque, chiffrés, lisibles encore dans vingt ans.

## Les principes de sécurité

THOMAS: Passons aux principes. On en a retenu sept. Ce sont nos règles d'or, et chaque épisode de la série s'y référera.

ÉLISE: Principe numéro un : le local d'abord, et le local seulement. Toutes les données, tous les calculs et toute l'intelligence artificielle tournent sur le Mac. Pas de nuage, pas de télémétrie, pas de rapport d'erreur envoyé automatiquement.

THOMAS: Principe numéro deux : aucune connexion aux institutions financières. Pas d'agrégateur, pas d'identifiants bancaires, pas d'interface de programmation de courtier. Les données entrent par import de fichiers : relevés en C S V, fichiers O F X ou Q I F, relevés P D F lus localement, ou saisie manuelle.

ÉLISE: Principe numéro trois : la preuve par l'architecture, pas par la promesse. Sur macOS, une application en bac à sable doit déclarer explicitement si elle a le droit d'ouvrir des connexions réseau. Notre application ne demandera pas ce droit. Ça signifie que, même en cas de bogue ou de bibliothèque malveillante, le système d'exploitation lui-même empêchera toute sortie de données.

THOMAS: C'est un point fort. On ne dit pas « faites-nous confiance ». On dit : « vérifiez vous-même, l'application est physiquement incapable de parler à Internet ».

ÉLISE: Principe numéro quatre : le chiffrement au repos. La base de données sera chiffrée, et la clé sera protégée par le trousseau de macOS et la puce de sécurité du Mac, avec déverrouillage par Touch ID ou mot de passe.

THOMAS: Principe numéro cinq : des formats ouverts et l'absence d'enfermement. Vous pourrez tout exporter, à tout moment, dans des formats lisibles. Si un jour vous voulez partir, vous partez avec tout.

ÉLISE: Principe numéro six : une intelligence artificielle explicable. Le moteur de recommandation ne sera pas une boîte noire. Chaque suggestion devra montrer d'où elle vient : quels chiffres, quelle règle, quelle hypothèse.

THOMAS: Et principe numéro sept : le minimum de dépendances. Chaque bibliothèque tierce est une surface d'attaque. On préférera les outils fournis par Apple, et chaque dépendance externe devra être justifiée.

ÉLISE: Une question va forcément venir : sans connexion, comment obtenir le cours des actions ou des cryptomonnaies ?

THOMAS: Excellente question, et on y consacrera un épisode. Même une simple requête de cours révèle quels titres vous détenez. Le mode par défaut sera donc entièrement hors ligne, avec import manuel des cours. On discutera ensuite d'un éventuel module séparé et optionnel, isolé de vos données, que vous pourriez activer en toute connaissance de cause. Mais la règle de base ne bougera pas.

## La carte du territoire

ÉLISE: Passons maintenant au panorama. Le but n'est pas de copier ces applications, mais de comprendre ce que chacune fait de mieux, pour réunir le meilleur de toutes dans un seul outil local.

THOMAS: On commence par Finary, une application française très populaire. Sa force : une vue d'ensemble du patrimoine, avec les comptes, la bourse, les cryptos et l'immobilier, et surtout une analyse des frais cachés de vos placements. Ce qu'on retient : le tableau de bord de valeur nette et le détecteur de frais.

ÉLISE: Ensuite, Kubera. C'est un suivi de valeur nette très épuré, qui accepte presque tout comme actif : immobilier, véhicules, noms de domaine, objets de collection. Et il a une fonction originale : un mécanisme de transmission qui donne accès à vos informations à une personne de confiance si vous ne vous connectez plus pendant un certain temps. On retient la flexibilité des actifs et l'idée de planification successorale.

THOMAS: getquin, d'origine allemande, mise sur le suivi des dividendes et l'analyse du portefeuille, avec une dimension communautaire. Pour nous, la partie communautaire n'a pas de sens, mais le calendrier des dividendes et les analyses de répartition, oui.

ÉLISE: Sharesight, venu de Nouvelle-Zélande, est la référence pour mesurer la vraie performance d'un portefeuille, dividendes et effets de change inclus, avec des rapports fiscaux sur les gains en capital. On retient la rigueur du calcul de rendement et les rapports fiscaux.

THOMAS: Portfolio Performance, c'est un logiciel libre, de bureau, qui fonctionne déjà en local. Il est très apprécié pour ses calculs de rendement pondéré dans le temps et de taux de rendement interne, et pour ses importateurs de relevés de courtiers. C'est une inspiration directe pour notre philosophie, même si son interface est austère.

ÉLISE: Ghostfolio est aussi un logiciel libre, auto-hébergeable, avec une belle fonction d'analyse qui passe votre portefeuille aux rayons X pour signaler les risques : concentration, frais, exposition à une seule devise. On retient ces diagnostics automatiques, qui seront un excellent point de départ pour notre moteur de recommandation.

THOMAS: Banktivity, c'est une application native pour Mac, centrée sur le budget, les comptes et les rapports, avec une gestion par enveloppes. On retient la qualité d'une vraie application Mac et la gestion fine des dépenses.

ÉLISE: Wealthica, une application canadienne, agrège les comptes de placement pour donner une vue consolidée, avec des modules complémentaires. Pour nous qui écoutons depuis le Canada, ça rappelle l'importance de gérer correctement les comptes enregistrés comme le CELI, le REER ou le CELIAPP.

THOMAS: ProjectionLab est un outil de planification financière. On y modélise sa vie : carrière, enfants, achat immobilier, retraite anticipée. Il lance des simulations de Monte-Carlo pour estimer les chances de succès d'un plan. On retient les scénarios de vie et les simulations probabilistes.

ÉLISE: Pralana, c'est la planification de retraite poussée à l'extrême : stratégies de décaissement, optimisation fiscale, conversions de comptes, rentes. C'est dense, mais c'est la référence pour qui veut une analyse vraiment détaillée.

THOMAS: Sure est un projet libre, né de la communauté après la fermeture de Maybe Finance. C'est une application de finances personnelles auto-hébergeable, qui couvre budget, comptes et valeur nette. On retient son modèle de données moderne et son approche ouverte.

ÉLISE: Et enfin, Wealthfolio, sans doute le projet le plus proche de notre vision. C'est une application de bureau libre, locale d'abord, qui stocke tout dans une base de données sur votre ordinateur, pour suivre ses placements sans nuage. On l'étudiera de près, en particulier ses choix d'architecture.

THOMAS: Si on résume : de Kubera et Finary, la vue patrimoniale. De Sharesight et Portfolio Performance, la rigueur des calculs. De getquin, les dividendes. De Banktivity et Sure, le budget. De Ghostfolio, les diagnostics. De ProjectionLab et Pralana, la planification. De Wealthica, la dimension canadienne. Et de Wealthfolio, la philosophie locale.

## Une journée avec l'application

ÉLISE: Pour rendre tout ça plus concret, imaginons comment on utilisera l'application au quotidien.

THOMAS: Disons qu'on est en fin de mois. Vous téléchargez le relevé de votre compte courant et celui de votre courtier depuis leurs sites, comme vous le feriez de toute façon. Puis vous glissez les fichiers sur la fenêtre de l'application.

ÉLISE: Et là, tout se passe en local. L'application reconnaît le format, lit les transactions, détecte les doublons et propose une catégorie pour chaque dépense. Vous validez en quelques clics.

THOMAS: Ensuite, le tableau de bord se met à jour : votre valeur nette, son évolution sur le mois, la répartition entre liquidités, actions, obligations, immobilier et cryptos. Et votre rendement réel, calculé correctement, en tenant compte des dépôts et des retraits.

ÉLISE: Puis vient la section des recommandations. Par exemple : « Votre allocation en actions canadiennes dépasse votre cible de huit points. » Ou : « Vous avez un fonds dont les frais annuels sont de deux pour cent ; un équivalent indiciel coûterait dix fois moins cher. » Ou encore : « Il vous reste des droits de cotisation inutilisés dans votre CELI. »

THOMAS: Et pour chaque recommandation, un bouton « Pourquoi ? » qui montre le calcul, les données utilisées et les hypothèses. Vous pouvez aussi poser une question en langage naturel, comme : « Combien ai-je dépensé en restaurants cette année par rapport à l'an dernier ? » La réponse vient de vos propres données, sans qu'aucun octet ne quitte la machine.

ÉLISE: Le tout en une dizaine de minutes par mois. C'est ça, l'objectif : un outil puissant, mais qui ne vous demande pas de devenir comptable.

## Ce qu'on ne fera pas

THOMAS: Avant de parler du moteur de recommandation, disons aussi clairement ce que l'application ne fera pas.

ÉLISE: Elle ne passera pas d'ordres de bourse. Elle ne déplacera jamais d'argent. Elle ne sera qu'un outil de lecture, d'analyse et de planification.

THOMAS: Elle n'aura pas de fonctions sociales, pas de classement entre utilisateurs, pas de partage de portefeuille. Ce sont des fonctions qui exigent un serveur, et donc une sortie de données.

ÉLISE: Et elle ne promettra pas de prédire les marchés. Personne ne le peut. Le moteur parlera de discipline, de frais, de diversification et de fiscalité, là où les décisions ont un effet mesurable.

## Le moteur de recommandation

ÉLISE: Reste la grande nouveauté : le moteur de recommandation par intelligence artificielle. Comment on l'imagine ?

THOMAS: En deux couches. La première est déterministe : des règles et des calculs vérifiables. Par exemple, votre allocation s'est éloignée de votre cible, vous avez trop de liquidités qui dorment, vos frais de gestion dépassent un certain seuil, ou il vous reste des droits de cotisation inutilisés dans un compte enregistré.

ÉLISE: Et la deuxième couche ?

THOMAS: C'est un modèle de langage qui tourne entièrement sur le Mac, grâce aux puces Apple Silicon. Son rôle n'est pas d'inventer des chiffres, mais d'expliquer, de prioriser et de répondre à vos questions en langage naturel, en s'appuyant sur les résultats de la première couche. Le calcul reste aux règles, l'explication à l'intelligence artificielle.

ÉLISE: Et précisons-le dès maintenant : l'application fournira de l'information et de l'aide à la décision, pas des conseils financiers personnalisés au sens réglementaire. La décision restera toujours la vôtre.

## Le plan de la série

THOMAS: Voici la feuille de route des prochains épisodes. Épisode deux : le modèle de menace et l'architecture de sécurité.

ÉLISE: Épisode trois : le modèle de données. Comptes, actifs, transactions, lots fiscaux et devises.

THOMAS: Épisode quatre : importer ses données sans connexion. Fichiers C S V, O F X, relevés P D F et reconnaissance de texte locale.

ÉLISE: Épisodes cinq à neuf : les fonctions cœur. Le tableau de bord de valeur nette, la mesure de performance, les dividendes, le budget, puis l'analyse du portefeuille et des frais.

THOMAS: Épisodes dix à douze : la fiscalité, les projections avec simulations de Monte-Carlo, et la planification de la retraite.

ÉLISE: Épisodes treize et quatorze : l'intelligence artificielle locale, puis le moteur de recommandation de bout en bout.

THOMAS: Et ensuite : la sauvegarde chiffrée et la synchronisation sans nuage entre vos appareils, la transmission successorale, l'interface, les tests et l'audit de sécurité. On ajustera ce plan au fil de vos retours.

## Conclusion

ÉLISE: Pour résumer ce premier épisode : on construit une application de patrimoine qui réunit le meilleur du marché, mais où rien ne sort de votre Mac. Sept principes nous guident, et l'intelligence artificielle sera locale, explicable et au service de vos décisions.

THOMAS: Et si vous ne deviez retenir qu'une idée, ce serait celle-ci : la confidentialité n'est pas une option qu'on ajoute à la fin. C'est une contrainte qu'on pose dès le premier jour, et qui façonne chaque choix technique, de la base de données jusqu'à l'intelligence artificielle.

ÉLISE: C'est exactement ce qui rend ce projet différent. Et c'est aussi ce qui le rend exigeant. Il faudra souvent trouver une solution locale là où tout le monde utilise le nuage.

THOMAS: Demain, on attaque le modèle de menace : contre quoi exactement veut-on se protéger, et comment l'architecture y répond.

ÉLISE: Merci de nous avoir écoutés. À demain, dans Coffre-Fort.

THOMAS: À demain !
