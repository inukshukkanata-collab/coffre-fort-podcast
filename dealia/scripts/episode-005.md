# Deal'IA, épisode 5 : les teasers arrivés par Gmail, une petite application pour suivre ses clauses bancaires, et la limite hebdomadaire de Copilot au Canada

## Ouverture

JULIEN: Bonjour et bienvenue dans Deal'IA, l'émission qui cherche ce que l'intelligence artificielle change concrètement dans le monde des transactions et des P M E au Canada. Je suis Julien.
CLAIRE: Et moi Claire. La méthode, toujours la même. On parle à l'investisseur en capital-investissement, au banquier d'affaires qui accompagne des rachats de P M E dont le B A I I A est inférieur à cinq millions de dollars, à l'administrateur de ces P M E et à leur P D G. On ne retient que des nouveautés des six derniers mois, vérifiées sur les pages officielles des éditeurs, en priorité dans Claude Pro et dans Copilot pour Microsoft trois cent soixante-cinq Premium.
JULIEN: Et les deux rappels. Rien de ce qu'on dit n'est un conseil financier, juridique ou fiscal personnalisé. Et pas de données réelles de transaction ou de client dans un outil grand public : on anonymise, on relit son entente de confidentialité, ou on passe par une offre entreprise.
CLAIRE: Aujourd'hui, le fil conducteur, c'est le quotidien : la boîte de réception qui déborde, et les petits suivis qu'on fait encore à la main dans un coin de tableur. Deux nouveautés chez Anthropic, et un retour sur Microsoft.
JULIEN: Un : Claude peut maintenant ouvrir les pièces jointes de vos courriels Gmail. C'est depuis le douze novembre, dans Pro. Avec un investisseur qui trie les teasers reçus de plusieurs banquiers, et une P D G qui compare deux propositions de financement.
CLAIRE: Deux : on peut installer un artefact de Claude comme une vraie application sur son ordinateur. En bêta depuis le vingt-quatre novembre, sur toutes les offres. Avec une P D G qui se fabrique un petit outil de suivi de ses clauses bancaires, et un investisseur qui suit les échéances de ses dossiers.
JULIEN: Et trois : on avait mis Cowork, l'agent de Copilot pour les comptes personnels, sous surveillance. Il y a du nouveau depuis le premier décembre pour les abonnés canadiens, et on vous dit ce que ça change.

## Les pièces jointes Gmail dans Claude : ce que c'est

JULIEN: Claire, le connecteur Gmail existait déjà. Qu'est-ce qui est nouveau ?
CLAIRE: Jusqu'ici, Claude pouvait chercher et lire vos courriels. Depuis le douze novembre deux mille vingt-six, selon les notes de version d'Anthropic, il peut aussi télécharger un fichier joint à un courriel, comme un P D F ou un fichier Office, puis le lire ou travailler avec. Concrètement, vous n'avez plus à enregistrer la pièce jointe, puis à la glisser dans la conversation. Vous demandez, et Claude va la chercher.
JULIEN: Qui y a droit ?
CLAIRE: La note est explicite : Pro, Max, Ultra, Team et Enterprise. Donc pas l'offre gratuite pour cette fonction. Dans une conversation, il faut que l'exécution de code et la création de fichiers soient activées dans les réglages. Et dans les organisations Team et Enterprise, un propriétaire doit d'abord activer le connecteur.
JULIEN: Des limites à connaître ?
CLAIRE: La page d'aide sur les connecteurs Google en donne plusieurs. D'abord la taille : environ douze mégaoctets par pièce jointe. Au-delà, Claude ne peut pas l'ouvrir. Ensuite, certains filtres avancés de Gmail ne sont pas pris en charge, et les grosses boîtes de réception peuvent ralentir les recherches. Enfin, l'accès aux pièces jointes n'est pas offert dans toutes les organisations.
JULIEN: Et côté confidentialité ?
CLAIRE: Trois points écrits sur la page. Anthropic dit ne pas entraîner ses modèles sur les données des connecteurs Gmail, Drive et Agenda. Mais attention à la nuance : si vous avez accepté, dans un compte grand public, que vos conversations servent à améliorer les modèles, le contenu que vous copiez dans la conversation, ou les réponses de Claude qui reprennent des informations précises de vos courriels, peuvent être utilisés. Deuxième point : les données récupérées sont conservées avec la conversation, et supprimer la conversation les supprime. Troisième point : envoyer, répondre ou transférer un courriel demande votre approbation par défaut.
JULIEN: Et le prix ?
CLAIRE: C'est inclus dans l'abonnement. La page tarifaire officielle affiche Pro à vingt dollars par mois, ou dix-sept par mois en annuel, sans préciser la devise. Prix en dollars canadiens non vérifié au moment de l'enregistrement. La page d'aide ne mentionne aucune restriction régionale, et le Canada fait partie des pays pris en charge par Anthropic.

## Pièces jointes Gmail : premier cas, le tri des teasers

JULIEN: Premier cas. Un investisseur dans un petit fonds de capital-investissement de Winnipeg, appelons-le Olivier. Exemple entièrement fictif. Le fonds cible des P M E manufacturières et de distribution des Prairies, avec un B A I I A entre un et quatre millions de dollars.
CLAIRE: Et son problème, c'est le volume.
JULIEN: Exactement. Chaque semaine, il reçoit des teasers de plusieurs banquiers d'affaires et de courtiers. Un teaser, rappelons-le, c'est la fiche anonyme d'une ou deux pages qui présente une entreprise à vendre, avant toute entente de confidentialité. Olivier les lit le dimanche soir, en retard, et il en rate.
CLAIRE: Alors, la demande. Olivier connecte son compte Gmail à Claude, et il écrit : « Cherche dans mes courriels des trente derniers jours ceux qui contiennent un teaser en pièce jointe. Ouvre chaque pièce jointe. Fais un tableau avec, pour chacun : le secteur, la province, le chiffre d'affaires et le B A I I A tels qu'annoncés, le motif de la vente, l'expéditeur, la date limite pour signer l'entente de confidentialité, et le nom du fichier. Ne devine rien : si une information n'est pas dans le document, écris non indiqué. »
JULIEN: J'aime la dernière phrase.
CLAIRE: C'est la phrase la plus importante. Sans elle, un modèle a tendance à combler les trous. Ensuite, Olivier ajoute : « Classe-les selon nos critères : B A I I A entre un et quatre millions, Manitoba, Saskatchewan ou Alberta, fabrication ou distribution. Mets à part ceux qui ne correspondent pas, avec la raison. »
JULIEN: Et le résultat ?
CLAIRE: Un tableau qu'on peut ensuite envoyer dans Claude Sheets dont on a parlé la semaine dernière, ou exporter. Et pour chaque ligne, le nom du fichier source, ce qui permet de revenir au document.
JULIEN: La vérification ?
CLAIRE: Pour les teasers retenus, on ouvre le P D F et on vérifie à la main les deux chiffres qui comptent : le B A I I A et la date limite. Un teaser annonce souvent un B A I I A ajusté, ou normalisé, et pas le B A I I A comptable. Si le tableau perd cette nuance, on compare des pommes et des oranges. Et on vérifie qu'aucun teaser n'a été oublié, par exemple un fichier de plus de douze mégaoctets, ou un teaser envoyé sous forme de lien plutôt qu'en pièce jointe.
JULIEN: Le piège ?
CLAIRE: La confidentialité, encore. Un teaser est anonyme par conception, et il circule avant l'entente de confidentialité. C'est pour ça qu'on l'a choisi. Mais certains banquiers ajoutent quand même des conditions d'utilisation dans leur courriel. Il faut les lire. Et surtout, dès que l'entente est signée et que le mémorandum d'information arrive, on change d'univers : le mémorandum ne va pas dans un compte personnel. Ça, c'est pour l'offre entreprise du fonds, avec les réglages de son administrateur.
JULIEN: Et l'avant, après ?
CLAIRE: C'est une hypothèse. Avant : une soirée par semaine à ouvrir les P D F un par un. Après : un tableau trié en quelques minutes, puis une demi-heure de vérification sur les dossiers retenus.
JULIEN: Et pour un banquier d'affaires, l'usage inverse existe aussi ?
CLAIRE: Oui, en restant sur des documents non confidentiels. Un banquier qui prépare un mandat peut demander à Claude de retrouver dans ses courriels les études sectorielles ou les présentations publiques reçues de partenaires, d'ouvrir les pièces jointes et d'en tirer une liste d'acheteurs stratégiques possibles, avec la source de chaque nom. La liste est un point de départ, à valider avec son propre réseau.

## Pièces jointes Gmail : deuxième cas, deux propositions de financement

JULIEN: Deuxième cas, côté P M E. Une P D G, Geneviève, exemple fictif. Elle dirige une entreprise de transformation alimentaire à Saint-Hyacinthe, au Québec. Elle veut financer une nouvelle ligne de production, et elle a reçu par courriel deux propositions : une d'une banque à charte, et une de la B D C.
CLAIRE: Deux documents de quelques pages, chacun avec sa propre structure. C'est rarement facile à comparer.
JULIEN: Sa demande : « Ouvre les deux propositions de financement jointes aux courriels reçus cette semaine de mes deux prêteurs. Fais un tableau comparatif : montant, durée, amortissement, taux et type de taux, frais, garanties demandées, clauses financières et ratios à respecter, conditions préalables au déboursement. Pour chaque ligne, indique la page du document. Signale les différences importantes et les points ambigus, sans recommander un prêteur. »
CLAIRE: Et là, le résultat est un tableau côte à côte, avec les endroits où les deux offres diffèrent vraiment. Par exemple, l'une peut exiger un ratio de couverture du service de la dette, l'autre un ratio d'endettement. Ce n'est pas la même contrainte.
JULIEN: La vérification ?
CLAIRE: Chaque chiffre du tableau se vérifie dans la proposition, grâce au numéro de page. En particulier, la définition des ratios. Le tableau dira peut-être ratio dette sur B A I I A, mais la définition exacte, ce qui entre dans la dette, ce qui entre dans le B A I I A, est dans le texte, et c'est elle qui compte. Et pour la décision, on en parle avec son directeur financier, son comptable et, au besoin, son avocat.
JULIEN: Le piège ?
CLAIRE: Deux pièges. Le premier, c'est de croire que le tableau est complet : une condition en petits caractères dans une annexe peut changer beaucoup de choses. Le deuxième, c'est la confidentialité. Ce sont les documents de l'entreprise de Geneviève, pas ceux d'un client. Mais avant de les confier à un compte Pro, elle vérifie le réglage d'amélioration des modèles dans les paramètres de confidentialité, elle vérifie que la proposition ne lui impose pas de garder le contenu confidentiel, et au besoin elle travaille sur une version caviardée, sans numéros de compte.
JULIEN: L'avant, après ?
CLAIRE: Hypothèse : avant, une matinée à construire le tableau à la main. Après, un premier jet en quelques minutes, puis une heure de relecture avec le directeur financier.

## Pièces jointes Gmail : pas à pas et verdict

JULIEN: Le pas à pas pour essayer ce soir.
CLAIRE: Un : dans Claude, ouvrez la page des connecteurs, qui s'appelle maintenant la page des plugins, et connectez Gmail. Deux : dans les réglages, vérifiez que l'exécution de code et la création de fichiers sont activées. Trois : envoyez-vous à vous-même deux ou trois documents sans données confidentielles, par exemple des teasers fictifs ou des documents publics. Quatre : demandez à Claude de les retrouver, de les ouvrir et de les mettre en tableau, avec la consigne « non indiqué » quand l'information manque. Cinq : vérifiez chaque ligne contre le document.
JULIEN: Le verdict ?
CLAIRE: À tester. C'est simple, inclus dans Pro, et ça fait gagner du temps sur un vrai irritant. Avec deux réserves : la limite de douze mégaoctets, et la discipline de ne jamais y faire passer un mémorandum ou une donnée de client.

## Les artefacts installés comme applications : ce que c'est

JULIEN: Deuxième nouveauté. Claire, installer un artefact comme application, ça veut dire quoi ?
CLAIRE: Un artefact, dans Claude, c'est ce que Claude fabrique à côté de la conversation : une page, un petit outil, un calculateur. Depuis le vingt-quatre novembre deux mille vingt-six, selon les notes de version, on peut l'installer comme une application de bureau, avec sa propre icône et sa propre fenêtre. Dans le menu de l'artefact, on choisit installer comme application.
JULIEN: Et qui y a droit ?
CLAIRE: La note dit : toutes les offres, dans l'application de bureau Claude, sur Mac et Windows. La page d'aide ajoute Linux, et précise que c'est en bêta pour les offres Free, Pro, Max, Ultra, Team et Enterprise. Pas sur le web ni sur mobile. Et petite précision : la semaine dernière, on avait écarté cette fonction parce que l'offre n'était pas précisée. C'est maintenant écrit noir sur blanc, donc on en parle.
JULIEN: Qu'est-ce qu'une application installée peut faire de plus qu'un artefact ?
CLAIRE: Selon la page d'aide, si vous le permettez : réagir à un raccourci clavier pendant que vous êtes dans une autre application, afficher une icône dans la barre des menus ou la zone de notification, envoyer des notifications, ouvrir des fenêtres flottantes. Et il existe une permission beaucoup plus large, appelée accès complet à cet ordinateur, qui permet à l'application de lancer des programmes et de lire, modifier ou supprimer des fichiers sans demander à chaque fois.
JULIEN: Ça, c'est le point sensible.
CLAIRE: Oui. Et la page le dit clairement : Anthropic ne vérifie pas les applications avant que vous les installiez. Une application venant de l'extérieur de votre organisation, ou d'un auteur inconnu, affiche un avertissement. Autres limites : il faut être en ligne et connecté à Claude pour ouvrir l'application. Les demandes que l'application fait à Claude comptent dans vos limites d'utilisation. Les applications ne sont pas couvertes par la conservation zéro des données. Et les artefacts faits à partir des modèles Docs, Slides ou Sheets ne peuvent pas être installés.
JULIEN: Le prix ?
CLAIRE: Inclus, puisque c'est sur toutes les offres. Même remarque sur le prix de Pro en dollars canadiens : non vérifié au moment de l'enregistrement.

## Applications installées : premier cas, le suivi des clauses bancaires

JULIEN: Premier cas. Un P D G, Marc, exemple fictif. Il dirige une entreprise de fabrication de remorques agricoles à Saskatoon, rachetée il y a deux ans par un fonds. La convention de crédit lui impose deux ratios, vérifiés chaque trimestre. Et chaque trimestre, c'est la même course : le contrôleur refait le calcul dans un fichier qui a changé trois fois de forme.
CLAIRE: Et le conseil d'administration veut savoir, avant la fin du trimestre, si on s'approche de la limite.
JULIEN: Alors Marc demande à Claude : « Crée une petite application de suivi de deux ratios financiers. Je saisis à la main chaque mois : le B A I I A des douze derniers mois, la dette totale, les paiements de capital et d'intérêts des douze derniers mois. L'application calcule le ratio dette sur B A I I A et le ratio de couverture du service de la dette, les compare à des seuils que je saisis moi-même, et affiche en vert, orange ou rouge. Ajoute un graphique sur douze mois et un bouton pour exporter un résumé d'une page. N'invente aucune définition : affiche un champ où je colle la définition exacte de la convention. »
CLAIRE: Il fait des essais avec des chiffres fictifs, il corrige, et quand il est satisfait, il l'installe comme application. Elle apparaît avec son icône, à côté de son tableur.
JULIEN: La vérification ?
CLAIRE: Avant de s'y fier, on refait le calcul à la main pour deux ou trois mois, avec une calculatrice ou dans le tableur habituel, et on compare. Ensuite, on fait relire la logique par le contrôleur, qui connaît la définition exacte des ratios dans la convention. Parce que c'est là que tout se joue : par exemple, est-ce que les contrats de location entrent dans la dette, est-ce que certains éléments non récurrents sont ajoutés au B A I I A ? Claude ne le sait pas. C'est écrit dans la convention.
JULIEN: Le piège ?
CLAIRE: Trois pièges. Un : se fier à l'outil sans l'avoir vérifié. Deux : accorder l'accès complet à l'ordinateur alors qu'une petite calculatrice n'en a aucun besoin. On refuse. Trois : la confidentialité des chiffres. La page d'aide ne dit pas où sont conservées les données saisies dans une application installée. C'est une incertitude. Donc, dans un compte personnel, on se limite à des données fictives ou arrondies, et on garde les vrais chiffres dans les systèmes de l'entreprise.
JULIEN: Et l'avant, après ?
CLAIRE: Hypothèse : avant, une demi-journée par trimestre à reconstruire le calcul et à le présenter. Après, un tableau de bord prêt à montrer, à condition qu'il ait été validé une fois par le contrôleur.

## Applications installées : deuxième cas, les échéances des dossiers

JULIEN: Deuxième cas, chez l'investisseur. Une associée d'un fonds de Toronto, Priya, exemple fictif. Elle suit en parallèle une dizaine de dossiers à différentes étapes : teaser reçu, entente de confidentialité signée, offre indicative, lettre d'intention, vérification diligente.
CLAIRE: Et les échéances se bousculent. La date limite des offres indicatives, la fin de l'exclusivité, le comité d'investissement.
JULIEN: Sa demande : « Crée une application de suivi de dossiers. Pour chaque dossier : un nom de code, l'étape, la prochaine échéance et sa nature. Une vue en liste triée par échéance, une alerte trois jours avant chaque date, et un raccourci clavier qui ouvre une petite fenêtre pour noter une idée sur un dossier. Pas de nom réel d'entreprise : seulement des noms de code. »
CLAIRE: Elle installe l'application, autorise le raccourci clavier, les notifications et l'icône dans la barre des menus. Et c'est tout. Pas d'accès complet à l'ordinateur.
JULIEN: La vérification ?
CLAIRE: Tester l'alerte avec une fausse échéance pour s'assurer qu'elle se déclenche. Et vérifier ce qui se passe quand l'ordinateur est hors ligne : la page dit qu'il faut être en ligne et connecté pour ouvrir l'application. Donc ce n'est pas un outil sur lequel on parie sa date d'exclusivité. Le calendrier officiel du fonds reste la référence.
JULIEN: Le piège ?
CLAIRE: Le nom de code est essentiel. Même anonymisé, un tableau de dossiers en cours est une information sensible : savoir qu'un fonds regarde une entreprise est en soi confidentiel. Et deuxième piège : multiplier les petites applications que personne d'autre ne connaît. Si l'outil devient important pour l'équipe, il doit migrer vers les outils approuvés du fonds.
JULIEN: L'avant, après ?
CLAIRE: Hypothèse : moins un gain de temps qu'une baisse du risque d'oubli, avec une liste visible en permanence au lieu de dates dispersées entre courriels et calendrier.

## Applications installées : pas à pas et verdict

JULIEN: Le pas à pas pour ce soir.
CLAIRE: Un : installez ou mettez à jour l'application de bureau Claude. Deux : demandez un petit outil avec des données fictives, par exemple un calculateur de ratios. Trois : testez-le dans la conversation, faites-le corriger, puis refaites un calcul à la main. Quatre : dans le menu de l'artefact, choisissez installer comme application. Cinq : à chaque permission demandée, posez-vous la question : est-ce que cet outil en a vraiment besoin ? Pour l'accès complet à l'ordinateur, la réponse est presque toujours non.
JULIEN: Le verdict ?
CLAIRE: À tester, avec prudence. L'idée est excellente pour les petits suivis qu'on bricole dans un coin de tableur. Mais c'est une bêta, l'endroit où sont conservées les données saisies n'est pas documenté, et on n'y met que des données fictives ou anonymisées.

## Retour sur Copilot : la limite hebdomadaire au Canada

JULIEN: Troisième partie : Microsoft. Lors de l'épisode deux, on avait mis Cowork dans Copilot, l'agent qui exécute des tâches pour les comptes personnels, sous surveillance. Qu'est-ce qui a changé ?
CLAIRE: La page d'aide officielle de Microsoft sur l'utilisation de l'I A et les crédits Copilot, mise à jour en décembre, confirme ceci : depuis le premier décembre deux mille vingt-six, Cowork, en préversion, et Code, annoncé comme à venir, ont une limite d'utilisation hebdomadaire pour les abonnés Microsoft trois cent soixante-cinq Premium et Pro, aux États-Unis et au Canada. La limite se réinitialise tous les sept jours.
JULIEN: Et elle est de combien, cette limite ?
CLAIRE: La page ne donne aucun chiffre. Elle dit seulement que l'offre Pro comprend une limite plus élevée que Premium. Et elle précise qu'il n'y a pas de changement pour les abonnements Personnel et Famille pour l'instant.
JULIEN: Et les crédits Copilot ?
CLAIRE: Ce sont des achats optionnels pour dépasser la limite, mais la page est claire : ils ne sont offerts qu'aux États-Unis pour le moment. Donc, pour un abonné canadien, quand la limite de la semaine est atteinte, il n'y a pas de recharge possible selon cette page. Il faut attendre la réinitialisation.
JULIEN: Concrètement, pour nos auditeurs ?
CLAIRE: Prenons la P D G qui, dans l'épisode deux, faisait préparer par Cowork son rapport hebdomadaire du plan des cent jours. Si elle utilise Cowork pour beaucoup d'autres choses dans la semaine, elle pourrait arriver au vendredi sans capacité restante. Le conseil pratique : garder les tâches récurrentes importantes en début de semaine, et noter quand la limite est atteinte pour savoir si l'offre suffit.
JULIEN: Et le verdict ?
CLAIRE: On reste à surveiller. La limite est maintenant confirmée au Canada, ce qui est une bonne chose pour la transparence, mais sans chiffre, impossible de dire si elle suffit pour un usage professionnel régulier.
JULIEN: Et d'autres nouveautés Copilot pour Premium cette semaine ?
CLAIRE: On a cherché. Les annonces récentes, comme les Workspaces, Office dans Copilot ou l'enregistrement d'une compétence dans Excel, visent les comptes professionnels ou ne nomment pas l'offre grand public. Sans confirmation officielle pour Premium, on n'en parle pas.

## Ce qu'on a écarté, et conclusion

JULIEN: Ce qu'on a écarté chez Anthropic. Claude for Manufacturing, lancé le douze novembre : un plugin avec dix-sept compétences pour rédiger des soumissions, des rapports qualité et des demandes aux fournisseurs. Intéressant pour une P D G manufacturière, mais réservé aux offres Team et Enterprise.
CLAIRE: Claude Duet, l'application où Claude agit de façon proactive : en aperçu de recherche, sur liste d'attente, en commençant par les abonnés américains. Et la fonction de finances personnelles de Claude, qui se connecte aux comptes bancaires : réservée aux États-Unis, et de toute façon hors sujet pour une émission qui parle de transactions.
JULIEN: Récapitulons. Les pièces jointes Gmail dans Claude, depuis le douze novembre dans Pro : à tester, pour trier ses teasers et comparer des propositions de financement.
CLAIRE: Les artefacts installés comme applications de bureau, en bêta depuis le vingt-quatre novembre sur toutes les offres : à tester avec prudence, pour suivre ses ratios bancaires ou les échéances de ses dossiers, avec des données fictives.
JULIEN: Et Cowork dans Copilot, avec sa limite hebdomadaire désormais confirmée au Canada, sans chiffre publié : toujours à surveiller.
CLAIRE: Merci de nous avoir écoutés. Demain, nouveaux outils, nouveaux cas.
JULIEN: À demain, et bonnes transactions.
