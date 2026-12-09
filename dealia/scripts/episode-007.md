# Deal'IA, épisode 7 : la trésorerie de la P M E prévue à quatre-vingt-dix jours, la clôture du mois préparée pour le conseil, et Claude aux commandes de vos vieux logiciels

## Ouverture

JULIEN: Bonjour et bienvenue dans Deal'IA, l'émission qui cherche ce que l'intelligence artificielle change concrètement dans le monde des transactions et des P M E au Canada. Je suis Julien.
CLAIRE: Et moi Claire. On s'adresse toujours aux mêmes quatre personnes : l'investisseur en capital-investissement, le banquier d'affaires qui accompagne des rachats de P M E dont le B A I I A est inférieur à cinq millions de dollars, l'administrateur de ces P M E, et leur P D G. On ne retient que des nouveautés des six derniers mois, lues sur les pages officielles des éditeurs, en priorité dans Claude Pro et dans Copilot pour Microsoft trois cent soixante-cinq Premium.
JULIEN: Et nos deux rappels. Rien de ce qu'on dit n'est un conseil financier, juridique ou fiscal personnalisé. Et pas de données réelles de transaction ou de client dans un outil grand public : on anonymise, on relit son entente de confidentialité, ou on passe à une offre entreprise.
CLAIRE: Aujourd'hui, un épisode très P M E. Jusqu'ici, on a beaucoup parlé du côté de l'acheteur et du banquier. Cette fois, on se met dans les souliers du P D G qui doit faire tourner l'entreprise pendant que le fonds attend ses chiffres, et que la banque surveille ses ratios.
JULIEN: Premier sujet : le module Claude pour les petites entreprises, qu'Anthropic a beaucoup enrichi le quinze septembre. Une quarantaine de tâches prêtes à l'emploi, de la prévision de trésorerie à la clôture du mois, et une longue liste d'applications de gestion. Compris dans Pro. Avec deux cas : un P D G qui prépare sa rencontre avec sa banque, et un investisseur qui veut enfin recevoir des chiffres mensuels fiables d'une entreprise de son portefeuille.
CLAIRE: Deuxième sujet : la possibilité de laisser Claude utiliser les applications de votre ordinateur, en arrière-plan, pendant que vous travaillez dans une autre fenêtre. C'est séduisant pour les vieux logiciels sans connecteur. Mais on va vous expliquer pourquoi, pour notre public, on reste prudents.
JULIEN: Et on finira par le point Microsoft, et par ce qu'on a écarté, dont une annonce d'hier qui aurait été parfaite pour nous, si elle était offerte au Canada.

## Claude pour les petites entreprises : ce que c'est

JULIEN: Claire, de quoi parle-t-on ?
CLAIRE: D'un module complémentaire, ce qu'Anthropic appelle un plugin, nommé Claude for Small Business. Il a été lancé le treize mai deux mille vingt-six, donc avant notre fenêtre de six mois. Mais le quinze septembre, Anthropic a annoncé une grosse mise à jour : quarante-trois flux de travail au total, et vingt-sept intégrations de plus avec des outils que les propriétaires utilisent déjà. C'est cette mise à jour qu'on vous présente.
JULIEN: Quels outils, concrètement ?
CLAIRE: Le billet officiel du quinze septembre en nomme trente-sept. Côté finance, on trouve Intuit QuickBooks, Xero, Zoho Books, NetSuite, Stripe, Square, PayPal, Ramp, Expensify, et Gusto pour la paie. Côté vente, HubSpot, Salesforce, Zoho C R M. Et puis Docusign, Gmail, Google Drive, Microsoft trois cent soixante-cinq, Slack, Notion, Shopify, et d'autres.
JULIEN: Et les tâches ?
CLAIRE: Le tutoriel officiel les classe en familles. Pour faire tourner l'entreprise : payer les factures, préparer les bons de commande, produire des rapports à intervalles réguliers, un bilan du lundi, la clôture du mois avec un dossier pour le comptable, et la préparation de la paie. Il y a aussi une tâche de prévision de trésorerie à trente, soixante et quatre-vingt-dix jours, qui signale les semaines serrées. Et une autre famille pour la croissance : listes d'appels, prospection, relance de clients inactifs. Le tutoriel mentionne aussi une trentaine d'autres tâches, dont la revue de contrats et les rappels de factures.
JULIEN: Et qui y a droit ?
CLAIRE: Le tutoriel est clair : il faut une offre Pro, Max, Ultra, Team ou Enterprise. La page de la solution précise : Pro pour une personne seule, Team pour une entreprise de plus d'une personne. On l'ajoute dans Claude, sur le web ou dans l'application de bureau, depuis la section des plugins.
JULIEN: Et le prix ?
CLAIRE: C'est inclus dans l'abonnement. Prix de Pro en dollars canadiens non vérifié au moment de l'enregistrement. Attention seulement : certaines fonctions peuvent exiger un forfait plus élevé dans l'outil connecté, par exemple dans votre logiciel comptable. Le tutoriel dit que, dans ce cas, la tâche le signale et propose un contournement.
JULIEN: Et la question qui fâche : le Canada ?
CLAIRE: Le Canada fait partie des pays où Claude est offert. Mais ni le billet, ni le tutoriel, ni la page de la solution ne disent quelles intégrations fonctionnent au Canada. Et on a un indice qui invite à la prudence : l'intégration QuickBooks nouvelle génération annoncée hier par Anthropic est réservée aux États-Unis. On en reparle à la fin. Autre signal : la tâche de préparation fiscale parle de taxes trimestrielles et d'un formulaire mille quatre-vingt-dix-neuf, qui est un formulaire américain. Donc, pour tout ce qui touche la fiscalité, ce module n'est pas pensé pour le Canada. On l'oublie, et on garde son comptable.

## Le cas de la trésorerie et de la banque

JULIEN: Premier cas. Un P D G à Winnipeg, appelons-le Marc. Exemple entièrement fictif. Il dirige une entreprise de distribution de pièces agricoles, avec un B A I I A d'environ trois millions de dollars. L'entreprise a une marge de crédit d'exploitation auprès d'une banque à charte, et la convention de crédit contient des ratios à respecter, dont un ratio de couverture des charges fixes.
CLAIRE: Et Marc a un problème classique dans son secteur : la saison. Au printemps, il achète beaucoup de stock avant les semis. Ses clients agriculteurs paient plus tard. Et chaque année, il découvre un peu tard que la marge de crédit va être tendue en mai.
JULIEN: Cette année, il a une rencontre avec son directeur de comptes en janvier. Qu'est-ce qu'il fait ?
CLAIRE: Il commence par l'étape d'accueil du module, qui lui pose des questions sur son entreprise, l'aide à connecter ses outils et garde ce contexte en mémoire. Supposons que sa comptabilité soit dans un logiciel compatible et que la connexion fonctionne chez lui, ce qu'il devra vérifier. Puis il lance la tâche de prévision de trésorerie.
JULIEN: Et sa demande exacte ?
CLAIRE: Il écrit : « Prépare une prévision de trésorerie hebdomadaire sur quatre-vingt-dix jours, à partir des comptes clients, des comptes fournisseurs et des achats prévus. Ajoute mes achats de stock du printemps, que je te donne ici, semaine par semaine. Montre-moi le solde prévu de la marge de crédit chaque semaine, et signale toute semaine où l'utilisation dépasse quatre-vingts pour cent de la limite autorisée. Indique pour chaque chiffre d'où il vient, et liste les hypothèses que tu as dû faire. »
JULIEN: Et le résultat ?
CLAIRE: Selon la description officielle, il obtient une prévision à trente, soixante et quatre-vingt-dix jours, avec les semaines serrées signalées. Dans notre exemple, il voit qu'à la troisième semaine de mai, la marge serait presque entièrement utilisée si deux gros clients paient avec le retard habituel.
JULIEN: La vérification ?
CLAIRE: Trois contrôles. Un : le solde d'encaisse de départ doit correspondre au relevé bancaire, au dollar près. Deux : il prend les cinq plus gros comptes clients et vérifie à la main les dates d'encaissement retenues. Trois : il fait relire les hypothèses par son contrôleur, surtout le rythme de paiement des agriculteurs, que l'outil ne peut pas deviner.
JULIEN: Et le piège ?
CLAIRE: Le ratio de couverture des charges fixes. La tentation, c'est de demander à Claude de calculer si le ratio sera respecté. Mais la définition exacte est dans la convention de crédit, avec ses ajustements négociés. Si l'outil applique une définition générique, le chiffre sera faux, et faux de façon convaincante. Le bon réflexe : donner la définition contractuelle, mot pour mot, et faire valider le calcul par le contrôleur ou le comptable.
JULIEN: Et l'avant, l'après ?
CLAIRE: Avant, c'est souvent une journée de tableur, une ou deux fois par an, quand la banque le demande. Après, on peut imaginer une première version en une heure environ, vérifications comprises, puis une mise à jour rapide chaque semaine. C'est notre hypothèse, pas un chiffre de l'éditeur. Et surtout, Marc arrive à la banque en janvier avec le problème de mai déjà sur la table, et une proposition, par exemple une hausse temporaire de la limite. Ça change complètement la conversation.

## Le cas de la clôture mensuelle pour le conseil

JULIEN: Deuxième cas, côté investisseur. Une associée d'un petit fonds de capital-investissement à Calgary, appelons-la Priya. Exemple fictif. Son fonds vient d'acheter une entreprise de services d'entretien commercial en Saskatchewan, avec un B A I I A d'environ deux millions de dollars.
CLAIRE: Et comme dans beaucoup de P M E de cette taille, il n'y a pas de directeur financier. Il y a une comptable à temps partiel. Les états financiers mensuels arrivent quand ils arrivent, parfois six semaines après la fin du mois. Pour un fonds, c'est un vrai problème : impossible de piloter le plan des cent jours sans chiffres.
JULIEN: Qu'est-ce qu'elle propose ?
CLAIRE: Dans le plan des cent jours, elle ajoute un chantier : installer chez l'entreprise un abonnement Team, puisque plusieurs personnes vont l'utiliser, et le module pour les petites entreprises. C'est important : ce sont les données de l'entreprise, dans un abonnement de l'entreprise, pas dans le compte personnel de Priya. Le billet officiel précise que, par défaut, Anthropic n'entraîne pas ses modèles sur les données d'entreprise des offres Team et Enterprise.
JULIEN: Et la tâche utilisée ?
CLAIRE: La clôture du mois. Selon le billet, Claude rapproche les livres avec tous les endroits où l'argent circule, écrit un état des résultats en langage clair, et crée un dossier de clôture pour le comptable. Ensuite, une autre tâche peut produire des rapports enregistrés à intervalles réguliers.
JULIEN: Et la demande exacte ?
CLAIRE: La P D G de l'entreprise, avec la comptable, écrit : « Lance la clôture de novembre. Liste chaque écart de rapprochement entre la comptabilité et les relevés, avec le montant et la cause probable, sans rien corriger toi-même. Rédige ensuite une page en langage clair pour le conseil : revenus, marge brute, B A I I A, comparaison avec le budget et avec novembre de l'an dernier, et les trois questions qu'un administrateur devrait poser. »
JULIEN: Pourquoi « sans rien corriger toi-même » ?
CLAIRE: Parce que le module travaille par défaut en mode approbation : selon le billet, vous décidez de ce qui s'exécute, et quand. Mais on préfère l'écrire noir sur blanc. Dans une entreprise qui vient d'être achetée, chaque écriture comptable peut avoir un effet sur l'ajustement de prix ou sur les calculs du prêteur. Ce n'est pas le moment de laisser un outil passer des écritures seul.
JULIEN: Le résultat ?
CLAIRE: Dans notre exemple, une liste d'écarts, dont un dépôt client enregistré deux fois, et une page de synthèse qui arrive sur la table de Priya dix jours après la fin du mois plutôt que six semaines.
JULIEN: La vérification ?
CLAIRE: La comptable valide chaque écart avant toute correction. Et Priya, de son côté, vérifie que le B A I I A présenté au conseil suit la même définition que celle du modèle d'achat et du rapport au prêteur. Sinon, on se retrouve avec trois B A I I A différents dans la même salle.
JULIEN: Le piège ?
CLAIRE: Croire que la synthèse est un avis comptable. Ce n'est pas le cas. L'outil le dit lui-même : les grandes décisions restent les vôtres, y compris ce qu'on envoie au comptable. Et les trois questions suggérées pour le conseil sont un point de départ, pas une liste exhaustive.
JULIEN: Et l'avant, l'après ?
CLAIRE: Hypothèse, encore une fois : passer de six semaines à une dizaine de jours pour un premier paquet mensuel, sans embaucher tout de suite un directeur financier. Ça n'enlève rien à l'embauche à terme. Mais pour les cent premiers jours, c'est une vraie bouffée d'air.
JULIEN: Et l'administrateur, dans tout ça ?
CLAIRE: Un administrateur indépendant de cette P M E y gagne aussi : il reçoit une page lisible, à date fixe. Mais il garde son rôle : poser les questions, demander les pièces, et ne jamais se contenter d'un résumé écrit par une machine.

## Petites entreprises : pas à pas et verdict

JULIEN: Le pas à pas pour essayer ce soir ?
CLAIRE: Si vous êtes abonné Pro, ouvrez Claude, allez dans la section de personnalisation, puis Plugins, puis Découvrir. Choisissez Small Business et ajoutez-le. Ne connectez rien de réel pour commencer. Lancez simplement l'étape d'accueil, décrivez une entreprise fictive, puis demandez une prévision de trésorerie à quatre-vingt-dix jours à partir d'un petit fichier inventé de comptes clients et fournisseurs. Vous verrez la forme du livrable, et la qualité des hypothèses qu'il liste.
JULIEN: Les limites et la confidentialité, en bref ?
CLAIRE: Un : la disponibilité des intégrations au Canada n'est pas documentée, à vérifier outil par outil. Deux : les tâches fiscales sont pensées pour les États-Unis. Trois : sur la question de l'entraînement des modèles, le billet parle des offres Team et Enterprise, tandis que le tutoriel affirme plus largement qu'Anthropic n'entraîne pas Claude sur vos données d'entreprise. Pour un abonnement Pro, vérifiez le réglage de confidentialité de votre compte. Et pour une vraie entreprise avec plusieurs utilisateurs, Anthropic recommande lui-même Team.
JULIEN: Le verdict ?
CLAIRE: À tester. Pour le P D G d'une P M E et pour l'investisseur qui accompagne une entreprise de portefeuille sans direction financière, c'est la nouveauté la plus directement utile qu'on ait vue depuis le début de l'émission. Mais à tester d'abord avec des données fictives, en vérifiant que vos logiciels se connectent bien depuis le Canada.

## Claude aux commandes de vos applications : ce que c'est

JULIEN: Deuxième sujet. Claire, Claude peut maintenant utiliser mes applications en arrière-plan ?
CLAIRE: Oui. Selon les notes de version d'Anthropic, depuis le deux septembre deux mille vingt-six, l'utilisation de l'ordinateur dispose d'un mode en arrière-plan, en bêta pour les offres Pro et Max. Concrètement, dans l'application de bureau, Claude clique, tape et ouvre des applications pendant que vous continuez à travailler dans une autre fenêtre. L'ancien mode, où Claude prend le contrôle de votre écran, de votre souris et de votre clavier, s'appelle désormais « contrôle total ».
JULIEN: Et ça sert à quoi ?
CLAIRE: Anthropic le dit : aux tâches pour lesquelles il n'existe pas de connecteur. Un tableau de bord interne, un vieux portail. Et dans les P M E qu'on vise, des vieux logiciels, il y en a beaucoup : gestion des stocks, logiciel de chantier, petit progiciel de gestion installé il y a quinze ans.
JULIEN: Sur quelles machines ?
CLAIRE: La page d'aide mentionne l'application de bureau sur Mac et sur Windows, pour Pro, Max et Ultra. Le mode en arrière-plan est le réglage par défaut sur Mac à partir de la version quinze du système. Pour Team et Enterprise, c'est une bêta que le propriétaire du compte doit activer.
JULIEN: Et la sécurité ?
CLAIRE: C'est là que ça devient intéressant pour nous. La page d'aide est très franche. Claude demande la permission application par application, et cette permission dure le temps de la session. Certaines applications sont bloquées par défaut. Pour les navigateurs et pour beaucoup d'applications de placement, de courtage et de cryptomonnaies, Claude peut voir l'écran mais ne peut ni cliquer ni taper. Et pour les applications bancaires, de santé et gouvernementales, Anthropic recommande de ne pas donner l'accès.
JULIEN: Et ce que Claude voit ?
CLAIRE: Des captures d'écran, y compris toute donnée personnelle ou confidentielle visible. Ces captures sont enregistrées avec la conversation ou la tâche. Et la page précise qu'Anthropic peut conserver une copie de la dernière capture dans le cadre de son contrôle automatique des actions. Elle ajoute qu'il n'y a pas de bac à sable entre Claude et vos applications, que Claude peut ouvrir, modifier ou supprimer des fichiers en dehors de vos dossiers connectés, et qu'aucune protection n'est parfaite. Enfin, elle déconseille de l'utiliser avec des dossiers financiers, médicaux ou personnels sensibles.

## Le cas du vieux logiciel de gestion

JULIEN: Alors, pour notre public, est-ce qu'il y a un cas raisonnable ?
CLAIRE: Il y en a un, à condition de bien le cadrer. Une P D G à Moncton, appelons-la Sophie. Exemple fictif. Son entreprise de fabrication de portes et fenêtres utilise un vieux logiciel de gestion de production, sans connecteur et sans exportation automatique. Chaque mois, quelqu'un passe une demi-journée à recopier les rapports de production dans un tableur pour le tableau de bord du conseil.
JULIEN: Et sa demande ?
CLAIRE: Sur une copie de test du logiciel, avec des données fictives, elle autorise uniquement ce logiciel et son tableur. Puis elle écrit : « Ouvre le rapport de production mensuel dans le logiciel, pour le mois de test. Recopie dans l'onglet Production du classeur les quantités produites, les rebuts et les heures machine, par ligne de produit. Ne modifie rien dans le logiciel. Arrête-toi et demande-moi si un écran ne ressemble pas à ce que je t'ai décrit. »
JULIEN: Le résultat ?
CLAIRE: Dans le meilleur des cas, le classeur se remplit pendant qu'elle répond à ses courriels. La page d'aide prévient toutefois que les tâches complexes peuvent demander une deuxième tentative, et que l'interaction avec l'écran est plus lente qu'un connecteur. L'ordinateur doit rester allumé, avec l'application Claude ouverte.
JULIEN: La vérification ?
CLAIRE: Comparer les totaux du classeur avec les totaux affichés par le logiciel, ligne par ligne, au moins les premiers mois.
JULIEN: Et le piège ?
CLAIRE: Il y en a deux. Le premier, c'est de passer trop vite de la copie de test aux vraies données. Dès que l'écran affiche des prix clients, des salaires ou des marges, tout ça part dans des captures d'écran enregistrées. Le second, c'est la contagion entre applications. La page d'aide donne l'exemple d'un lien cliqué dans un courriel qui ouvre le navigateur, même sans permission pour le navigateur. Donc on ferme tout le reste avant de lancer la tâche.
JULIEN: Et pour l'investisseur ou le banquier ?
CLAIRE: On le déconseille sur une salle de données virtuelle. Les conditions d'accès d'une salle de données interdisent souvent l'extraction automatisée, et tout ce qui est affiché est couvert par l'entente de confidentialité. Ce serait cumuler les risques.
JULIEN: L'avant, l'après ?
CLAIRE: Pour Sophie, une demi-journée de recopie par mois qui pourrait devenir une demi-heure de contrôle. C'est une hypothèse, et elle suppose que le logiciel se laisse bien piloter.

## Utilisation de l'ordinateur : pas à pas et verdict

JULIEN: Le pas à pas pour ce soir ?
CLAIRE: Dans l'application de bureau Claude, ouvrez les réglages, puis la section des capacités, et vérifiez le mode choisi : arrière-plan ou contrôle total. Ajoutez à la liste de blocage vos applications bancaires, votre gestionnaire de mots de passe et votre messagerie. Puis essayez une tâche sans enjeu, par exemple recopier des données d'une application de notes vers un tableur, avec un contenu inventé. Vous saurez vite si l'outil est assez fiable pour votre vieux logiciel.
JULIEN: Le verdict ?
CLAIRE: Pas prioritaire pour notre public, tant qu'on parle de données de transaction ou de données financières réelles. C'est Anthropic lui-même qui le déconseille pour les dossiers financiers sensibles. Pour un P D G avec un vieux logiciel et des données de production peu sensibles, ça peut valoir un essai encadré. Mais ce n'est pas l'outil qu'on recommanderait en premier.

## Point sur Microsoft

JULIEN: Et chez Microsoft ?
CLAIRE: Deux pages d'aide récentes ont retenu notre attention. La première, mise à jour le dix-neuf novembre, explique comment créer des compétences dans Copilot, c'est-à-dire des façons de travailler réutilisables, décrites dans un fichier. La page dit que les compétences sont réservées aux utilisateurs de « Microsoft Copilot Premium ». Mais elle ne parle ni de Microsoft trois cent soixante-cinq Premium, l'offre grand public, ni des licences professionnelles. On ne peut donc pas confirmer que c'est inclus dans l'offre grand public.
JULIEN: Et la seconde ?
CLAIRE: Une page datée du deux décembre, sur l'enregistrement d'une compétence dans Excel : vous lancez l'enregistrement, vous faites votre tâche, Copilot la transforme en compétence réutilisable, rangée dans OneDrive. Pour un analyste qui refait chaque mois le même nettoyage de balance de vérification, ce serait parfait. Mais la page indique que le déploiement est en cours, et elle ne précise ni les abonnements concernés, ni les plateformes. Et la page officielle de Premium n'a pas changé depuis le huit octobre. Donc, encore une fois, rien de confirmé pour Premium. On surveille.

## Ce qu'on a écarté, et conclusion

JULIEN: Ce qu'on a écarté. D'abord l'annonce d'hier, le huit décembre : Intuit QuickBooks dans Claude, une intégration qui catégorise les transactions, fait les rapprochements, gère les factures et sort l'état des résultats ou les flux de trésorerie. Exactement ce qu'il faudrait à nos P D G. Mais la page d'aide est claire : c'est offert aux États-Unis. Pas au Canada pour l'instant.
CLAIRE: Ensuite Salesforce dans Claude, en bêta depuis le quinze septembre, intéressant pour un fonds qui gère son flux de dossiers dans Salesforce. Mais l'accès passe par une inscription que Salesforce approuve, et un administrateur doit connecter l'organisation. Ce n'est pas un outil qu'un abonné Pro active seul ce soir.
JULIEN: Et Claude dans Slack, officiel depuis hier aussi, mais réservé aux offres Team et Enterprise.
CLAIRE: Récapitulons. Le module Claude pour les petites entreprises, enrichi le quinze septembre, compris dans Pro : à tester, pour la prévision de trésorerie avant la rencontre bancaire et pour la clôture mensuelle d'une entreprise de portefeuille, avec des données fictives d'abord, et en vérifiant les intégrations au Canada.
JULIEN: L'utilisation de l'ordinateur en arrière-plan, en bêta depuis le deux septembre : pas prioritaire pour des données financières réelles, à réserver à des essais encadrés sur des vieux logiciels peu sensibles.
CLAIRE: Et chez Microsoft, des compétences prometteuses, mais rien de confirmé pour Premium.
JULIEN: Merci de nous avoir écoutés. Demain, nouveaux outils, nouveaux cas.
CLAIRE: À demain, et bonnes transactions.
