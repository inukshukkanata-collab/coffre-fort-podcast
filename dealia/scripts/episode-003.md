# Deal'IA, épisode 3 : le chiffrier de Claude pour un premier LBO, une veille de cibles automatique, et Copilot Code au Canada

## Ouverture

JULIEN: Bonjour et bienvenue dans Deal'IA, l'émission qui cherche ce que l'intelligence artificielle change concrètement dans le monde des transactions et des P M E au Canada. Je suis Julien.
CLAIRE: Et moi Claire. La méthode, en deux phrases. On s'adresse à l'investisseur en capital-investissement, au banquier d'affaires qui accompagne des rachats de P M E dont le B A I I A est inférieur à cinq millions de dollars, à l'administrateur de ces P M E et à leur P D G. Et on ne retient que des nouveautés des six derniers mois, vérifiées sur les pages officielles des éditeurs, en priorité dans Claude Pro et dans Copilot pour Microsoft trois cent soixante-cinq Premium.
JULIEN: Les deux rappels habituels. Rien de ce qu'on dit n'est un conseil financier, juridique ou fiscal personnalisé. Et pas de données réelles de transaction ou de client dans un outil grand public : on anonymise, on relit son entente de confidentialité, ou on passe par une offre entreprise.
CLAIRE: Aujourd'hui, le fil conducteur, c'est le chiffre et l'automatisation. Trois nouveautés.
JULIEN: Un : Claude Sheets, le chiffrier intégré à Claude, en bêta depuis le dix novembre dans toutes les offres payantes. On s'en sert pour un premier modèle de rachat avec effet de levier, griffonné avant une rencontre, et pour le pont de normalisation du B A I I A d'un banquier.
CLAIRE: Deux : les tâches planifiées de Claude, qui tournent maintenant à distance, même quand votre ordinateur est fermé. Avec une veille hebdomadaire de cibles pour un investisseur, et une revue sectorielle pour une administratrice.
JULIEN: Et trois, une nouveauté d'hier : Copilot Code, qui construit de petites applications et des tableaux de bord sur votre P C, en préversion pour les abonnés Premium, aux États-Unis et au Canada seulement. Avec un P D G en plein plan des cent jours.

## Claude Sheets : ce que c'est

JULIEN: Claire, Claude Sheets, concrètement ?
CLAIRE: C'est un chiffrier, une feuille de calcul, que Claude crée et modifie directement dans la conversation. Anthropic l'a annoncé le dix novembre deux mille vingt-six, en même temps que les tableaux blancs. L'annonce dit que c'est disponible dans toutes les offres payantes, et la page d'aide nomme Pro, Max, Ultra, Team et Enterprise. L'offre gratuite n'est pas mentionnée. C'est une bêta.
JULIEN: Et qu'est-ce qu'on peut y faire ?
CLAIRE: Selon la page d'aide : plus de deux cent cinquante fonctions, des formules que Claude écrit à partir d'une description en langage courant, des graphiques en barres, en lignes ou en secteurs, la mise en forme conditionnelle, des listes déroulantes, des filtres, des commentaires et un historique des cellules. On peut partir d'un fichier Excel, d'un fichier C S V, d'une feuille Google, d'un copier-coller, ou d'une feuille vide. Et on exporte en Excel ou en C S V.
JULIEN: Et ce qu'il ne fait pas ?
CLAIRE: C'est important pour nos auditeurs. Pas de macros, pas de V B A, pas de Power Query, pas de mise en page pour l'impression. Pas encore d'export en P D F. Et surtout, une feuille ne peut pas tirer de données en direct d'une application connectée. Anthropic le dit franchement : les fonctions sont simples pour l'instant.
JULIEN: Le prix au Canada ?
CLAIRE: C'est inclus dans l'abonnement, et le travail de Claude sur les feuilles compte dans vos limites d'utilisation. La page tarifaire officielle affiche Pro à vingt dollars par mois, ou dix-sept dollars par mois en annuel, sans préciser la devise. Prix en dollars canadiens non vérifié au moment de l'enregistrement. Le Canada fait partie des pays pris en charge par Anthropic.

## Claude Sheets : premier cas, le LBO de coin de table

JULIEN: Premier cas. Une investisseuse d'un petit fonds de capital-investissement à Halifax, appelons-la Sophie. Exemple entièrement fictif. Elle rencontre jeudi le fondateur d'une entreprise de distribution de produits marins, qui pense à vendre. Elle n'a pas encore de données détaillées, seulement quelques ordres de grandeur.
CLAIRE: Et elle veut arriver avec une idée claire de ce qui est finançable, sans passer sa soirée à monter un modèle complet.
JULIEN: Elle écrit à Claude : « Crée une feuille de calcul pour un premier modèle de rachat avec effet de levier, avec des chiffres fictifs. B A I I A de départ : trois millions de dollars canadiens. Prix d'achat : cinq fois le B A I I A. Dette de premier rang : deux fois et demie le B A I I A, amortie sur cinq ans. Croissance du B A I I A : trois pour cent par année. Sortie à la fin de l'année cinq, au même multiple. Mets toutes les hypothèses dans un onglet séparé, en cellules modifiables. Calcule le multiple sur le capital investi et le taux de rendement interne. Ajoute un tableau de sensibilité du taux de rendement selon le multiple d'achat et le multiple de sortie. »
CLAIRE: Le résultat qu'on peut attendre, d'après la page d'aide : une feuille avec des onglets, des formules, et des changements que Claude affiche cellule par cellule. Sophie peut ensuite cliquer dans une cellule et voir la formule, pas seulement le chiffre.
JULIEN: Et la vérification ?
CLAIRE: Trois réflexes. D'abord, refaire un calcul à la main. Ici, c'est simple : trois millions de B A I I A à cinq fois, ça fait une valeur d'entreprise de quinze millions, et une dette de sept millions et demi, donc sept millions et demi de capital, avant les frais. Si la feuille dit autre chose, il y a un problème. Ensuite, vérifier la formule du taux de rendement interne : est-ce qu'elle prend bien les flux dans le bon ordre, avec le capital investi en négatif au départ ? Enfin, changer une hypothèse, par exemple la croissance à zéro, et voir si tout le modèle bouge comme prévu.
JULIEN: Le piège ?
CLAIRE: Le piège, c'est la fausse précision. Un modèle bien présenté donne l'impression d'être juste. Mais là, il n'y a pas d'impôts détaillés, pas de besoin en fonds de roulement, pas de dépenses en immobilisations, pas de frais de transaction. C'est un outil pour la conversation de jeudi, pas pour le comité d'investissement. Et deuxième piège : quand Sophie aura de vrais chiffres, sous entente de confidentialité, elle ne les mettra pas dans un compte personnel. La page d'aide précise d'ailleurs que Sheets n'est pas couvert par la conservation zéro des données dans les organisations qui l'ont pour Claude Code.
JULIEN: L'avant, après ?
CLAIRE: C'est une hypothèse, pas une mesure. Avant : une heure ou deux à monter la structure dans Excel. Après : une structure en quelques minutes, et le temps passe sur la vérification et sur les questions à poser au fondateur.

## Claude Sheets : deuxième cas, le pont de normalisation du B A I I A

JULIEN: Deuxième cas, côté banquier. Un banquier d'affaires de Calgary, Daniel, exemple fictif. Il prépare la mise en vente d'une entreprise familiale de services pétroliers. Le propriétaire se verse un salaire élevé, loue son entrepôt à une société qui lui appartient, et a eu une grosse poursuite réglée l'an dernier.
CLAIRE: Le classique. Le B A I I A comptable ne reflète pas le B A I I A qu'un acheteur va payer. Il faut un pont de normalisation, avec chaque ajustement justifié.
JULIEN: Daniel importe un fichier Excel anonymisé et fictif des résultats des trois dernières années, et il demande : « À partir de cet onglet, crée un pont de normalisation du B A I I A pour chacune des trois années. Une ligne par ajustement : écart entre la rémunération du propriétaire et un salaire de marché que je saisirai, écart entre le loyer payé à la société liée et un loyer de marché que je saisirai, frais juridiques non récurrents. Ajoute une colonne justification et une colonne pièce justificative à fournir. Mets en évidence en jaune toute cellule que je dois remplir. »
CLAIRE: Ce que j'aime, c'est qu'elle ne demande pas à Claude d'inventer un salaire ou un loyer de marché. Daniel garde la main sur les hypothèses que l'acheteur va contester, et la feuille sert de squelette.
JULIEN: La vérification ?
CLAIRE: Le total de chaque année doit se réconcilier avec le B A I I A comptable de départ, plus la somme des ajustements. Daniel le vérifie à la main sur une année. Et chaque ligne doit avoir une pièce justificative, parce que c'est exactement ce que la vérification diligente financière de l'acheteur va demander.
JULIEN: Le piège ?
CLAIRE: Laisser l'outil proposer des ajustements « créatifs ». Un acheteur sérieux et son prêteur vont refaire l'exercice. Pour le traitement fiscal, c'est le comptable du client qui tranche. Avant, après, en hypothèse : une première version du pont en une demi-heure au lieu d'une demi-journée, puis un export vers Excel.

## Claude Sheets : pas à pas et verdict

JULIEN: Le pas à pas pour ce soir.
CLAIRE: Un : ouvrez Claude avec votre compte Pro, et demandez simplement une feuille de calcul dans une conversation. Ou allez dans l'onglet des artefacts et choisissez la tuile Sheets. Deux : demandez le modèle de rachat de Sophie, avec des chiffres fictifs, et les hypothèses dans un onglet séparé. Trois : cliquez sur trois cellules de résultat pour lire les formules. Quatre : changez une hypothèse et regardez ce qui bouge. Cinq : exportez en Excel et ouvrez le fichier pour vérifier que les formules ont survécu.
JULIEN: Les limites en bref ?
CLAIRE: Bêta, fonctions simples, pas de macros, pas de données en direct, pas d'export P D F pour l'instant. Une feuille est privée tant qu'on ne la partage pas, mais un lien « toute personne ayant le lien » permet à n'importe quel utilisateur connecté de Claude de la consulter. Donc prudence avec le partage.
JULIEN: Le verdict ?
CLAIRE: À tester. Pour l'investisseur et le banquier, c'est un bon outil de première esquisse et de structure, à condition de vérifier chaque formule et d'exporter vers Excel pour le vrai travail.

## Les tâches planifiées de Claude : ce que c'est

JULIEN: Deuxième nouveauté. Les tâches planifiées de Claude.
CLAIRE: Le principe : vous décrivez une tâche une fois, et Claude la refait tout seul selon un horaire. Toutes les heures, chaque jour, chaque semaine, les jours de semaine, ou à la demande. La nouveauté qui nous intéresse date du sept juillet deux mille vingt-six. Ce jour-là, Anthropic annonce, en bêta, que Cowork, son mode agent, fonctionne sur le web et sur mobile, avec des sessions à distance. Et la phrase clé de l'annonce, c'est que les tâches planifiées s'exécutent même quand aucun de vos appareils n'est en ligne.
JULIEN: Donc on ferme l'ordinateur portable, et la veille continue.
CLAIRE: Exactement. La page d'aide le confirme. Une seule exception : si vous attachez un dossier de votre ordinateur à la tâche, elle ne tourne que quand l'ordinateur est allumé et l'application ouverte.
JULIEN: Et pour qui ?
CLAIRE: Toutes les offres payantes, selon la page d'aide : Pro, Max, Ultra, Team et Enterprise. Sur le web et le mobile, Pro, Max, Ultra et Team. Chaque exécution est une session de Cowork à part entière, avec les mêmes capacités, y compris la recherche web, les connecteurs et les compétences installées.

## Les tâches planifiées : premier cas, la veille de cibles

JULIEN: Premier cas. Un investisseur dans un fonds de rachat torontois, Karim, exemple fictif. Son fonds cherche des entreprises de services industriels en Ontario et au Québec, avec un B A I I A entre un et cinq millions, et de préférence des entreprises familiales où la question de la relève se pose.
JULIEN: Karim crée une tâche hebdomadaire, le lundi à sept heures, avec cette consigne : « Recherche sur le web les nouvelles publiques des sept derniers jours concernant des entreprises privées de services industriels en Ontario et au Québec : annonces de départ à la retraite d'un fondateur, nominations d'un nouveau dirigeant hors de la famille, agrandissements, contrats importants, ventes à un concurrent dans le même créneau. Pour chaque nouvelle, donne le nom de l'entreprise, la ville, un résumé en une phrase, la date et le lien vers la source. N'invente aucun chiffre financier. Si une information n'est pas dans la source, écris : non mentionné. Termine par les trois pistes les plus intéressantes pour un premier contact, avec la raison. »
CLAIRE: Ce qu'il obtient chaque lundi, c'est une note de veille avec des liens. Et le point essentiel de la consigne, c'est l'interdiction d'inventer des chiffres. Une entreprise privée ne publie pas son B A I I A. Si la note affiche un chiffre de B A I I A pour une P M E privée, c'est presque certainement une invention ou une estimation d'un tiers, et ça doit allumer un voyant rouge.
JULIEN: La vérification ?
CLAIRE: Karim ouvre chaque lien avant de contacter qui que ce soit. Et il confirme le nom exact de l'entreprise dans un registre officiel des entreprises avant de l'ajouter à son outil de suivi.
JULIEN: Le piège ?
CLAIRE: Deux. Le premier, c'est le bruit : la première semaine, la note sera trop large. On ajuste la consigne deux ou trois fois, en précisant le secteur, la taille, les mots à exclure. Le deuxième, c'est la confidentialité du fonds lui-même. La consigne révèle votre thèse d'investissement. Elle est dans votre compte Claude, pas dans un outil public, mais si votre fonds a une politique sur les outils d'IA, c'est elle qui décide.
JULIEN: Avant, après ?
CLAIRE: Hypothèse : avant, une veille faite quand on a le temps, donc rarement. Après, une note qui arrive chaque lundi, et une demi-heure pour la trier.

## Les tâches planifiées : deuxième cas, l'administratrice et sa revue sectorielle

JULIEN: Deuxième cas, plus court. Une administratrice indépendante à Winnipeg, Nathalie, exemple fictif. Elle siège au conseil d'une P M E manitobaine de transformation alimentaire.
CLAIRE: Et elle veut arriver à chaque conseil avec une vue de l'extérieur : ce qui bouge chez les concurrents, chez les clients, dans la réglementation publique du secteur.
JULIEN: Elle crée une tâche hebdomadaire, le vendredi, avec cette consigne : « Résume en une page les nouvelles publiques de la semaine sur l'industrie de la transformation alimentaire au Canada : rappels de produits, annonces des grands détaillants, changements réglementaires publiés par les autorités fédérales ou provinciales, fusions et acquisitions dans le secteur. Pour chaque point, la source officielle ou le média, la date, et une question qu'une administratrice pourrait poser à la direction. »
CLAIRE: La dernière partie est celle qui fait la valeur : la question à poser.
JULIEN: Le piège pour elle ?
CLAIRE: Citer au conseil une règle lue dans un résumé. Le résumé sert à repérer, la source officielle sert à affirmer.

## Les tâches planifiées : pas à pas et verdict

JULIEN: Le pas à pas pour ce soir.
CLAIRE: Un : dans Claude, ouvrez Cowork, puis la rubrique « planifiées » dans la barre latérale, et cliquez sur nouvelle tâche. Si votre interface n'a plus le choix entre discussion et Cowork, décrivez simplement la tâche et sa fréquence dans la boîte de message. Deux : choisissez « créer avec Claude » pour être guidé, ou la configuration manuelle. Trois : collez une consigne inspirée de celle de Karim, sur votre secteur, avec l'interdiction d'inventer des chiffres. Quatre : n'attachez pas de dossier local, pour que la tâche tourne même ordinateur fermé. Cinq : lancez-la une première fois à la main, lisez le résultat, et resserrez la consigne avant de la laisser tourner.
JULIEN: Le verdict ?
CLAIRE: À tester. C'est simple, c'est inclus dans Pro, et c'est exactement le genre de travail régulier que personne ne fait faute de temps. Avec une réserve : les sessions à distance étaient annoncées en bêta en juillet, et la date d'arrivée pour chaque offre n'est pas précisée.

## Copilot Code : ce que c'est

JULIEN: Troisième nouveauté, côté Microsoft. Copilot Code. On l'avait écarté à l'épisode deux parce qu'il était encore marqué « bientôt disponible ». Ça a changé hier.
CLAIRE: Oui. Le quatre décembre deux mille vingt-six, le blogue Windows Insider annonce que Copilot Code est disponible en préversion pour les membres du programme Windows Insider aux États-Unis et au Canada, qui se connectent avec un compte Microsoft personnel abonné à Microsoft trois cent soixante-cinq Premium ou Pro. La page d'aide le dit aussi : au lancement, seulement les États-Unis et le Canada. Pour une fois, le Canada est servi en même temps que les Américains.
JULIEN: Et ça fait quoi ?
CLAIRE: Vous décrivez en langage courant un outil dont vous avez besoin, et Copilot le construit sur votre P C. La page d'aide parle d'applications, de tableaux de bord, de sites web statiques, de scripts et de transformations de données. On peut lui donner des chiffriers, des fichiers C S V, des P D F, des documents. Il pose des questions de précision, et il montre un aperçu en direct de l'application.
JULIEN: Et il faut savoir coder ?
CLAIRE: Non. Il y a trois modes : interactif, par défaut ; plan, où il propose avant de modifier ; et automatique, pour les tâches bien définies. Et un sélecteur de modèles, avec des modèles d'Anthropic et d'OpenAI, ou un mode automatique.
JULIEN: Pour nos auditeurs, la question qui compte : où vont les données ?
CLAIRE: Le blogue indique que les projets sont enregistrés sur votre P C, avec leurs conversations, et qu'un bac à sable est activé par défaut pour les projets locaux. Il limite les fichiers et les ressources réseau auxquels l'outil a accès. Par défaut, Copilot demande votre accord avant d'aller ailleurs que dans le dossier du projet, de se connecter à internet, d'exécuter une commande ou de supprimer un fichier. En revanche, ni la page d'aide ni la page sur la sécurité ne disent si le contenu de vos fichiers est envoyé aux modèles dans le nuage. On le classe en incertitude. Et la page sécurité est claire : pas de mots de passe, de clés ou d'autres données sensibles dans les demandes ou les fichiers du projet.
JULIEN: Le prix ?
CLAIRE: Copilot Code est inclus dans Premium et Pro, et il consomme votre allocation d'utilisation de l'I A, sans chiffre publié. Microsoft trois cent soixante-cinq Premium est à vingt-sept dollars canadiens par mois sur la page canadienne de Microsoft, lue cette semaine. Et c'est Windows seulement, dans l'application Copilot, avec un téléchargement unique d'environ trois cents mégaoctets au premier lancement.

## Copilot Code : le cas du plan des cent jours

JULIEN: Le cas. Un P D G à Moncton, Étienne, exemple fictif. Il a été nommé il y a six semaines à la tête d'une P M E de fabrication de fenêtres, rachetée par un fonds. Il doit présenter l'avancement du plan des cent jours au conseil chaque mois.
JULIEN: Il met trois fichiers C S V fictifs dans un dossier, il ouvre Copilot Code en mode plan, et il écrit : « Construis une petite application locale de tableau de bord pour mon plan des cent jours. Elle lit les trois fichiers C S V de ce dossier. Elle affiche le chiffre d'affaires mensuel contre le budget, le taux de livraison à temps, et l'avancement des quinze initiatives du plan avec leur responsable et leur statut. Pas de connexion à internet. Ajoute un bouton pour exporter une page de résumé que je pourrai coller dans le dossier du conseil. »
CLAIRE: En mode plan, Copilot propose d'abord sa démarche, Étienne l'approuve, puis l'aperçu apparaît. Le mois suivant, il remplace les fichiers, et le tableau se met à jour.
JULIEN: La vérification ?
CLAIRE: Comparer trois chiffres du tableau avec les fichiers sources, à la main. Vérifier les cas limites : un mois sans données, une initiative sans responsable. Et regarder chaque demande d'autorisation : si l'outil veut se connecter à internet alors qu'on lui a dit non, on refuse.
JULIEN: Le piège ?
CLAIRE: Le piège, c'est la confiance dans un outil qu'on n'a pas écrit soi-même. La page d'aide le rappelle : Copilot peut se tromper ou mal interpréter les consignes. Un tableau de bord qui affiche un mauvais taux de livraison devant le conseil, c'est pire que pas de tableau du tout.
JULIEN: Avant, après ?
CLAIRE: Hypothèse encore : avant, une demi-journée par mois à refaire les mêmes tableaux à la main. Après, quelques heures la première fois pour construire et vérifier, puis quelques minutes chaque mois.

## Copilot Code : pas à pas et verdict

JULIEN: Le pas à pas pour ce soir.
CLAIRE: Un : vérifiez que vous êtes sur Windows, inscrit au programme Windows Insider, avec un compte personnel Premium. Si ce n'est pas le cas, notez que Microsoft annonce un déploiement plus large aux utilisateurs de l'application Copilot sur Windows dans les prochaines semaines. Deux : mettez à jour l'application Copilot depuis le Microsoft Store. Trois : choisissez Code dans le sélecteur d'onglets à gauche. Quatre : créez un dossier avec un fichier C S V fictif, ouvrez-le comme projet, et passez en mode plan. Cinq : demandez un tableau de bord simple, et lisez chaque demande d'autorisation avant de dire oui.
JULIEN: Le verdict ?
CLAIRE: À surveiller. Le Canada est servi dès le lancement, les projets restent sur le P C, et l'idée est excellente pour le P D G qui doit rendre des comptes chaque mois. Mais c'est une préversion réservée aux Insiders, sur Windows seulement, la limite d'utilisation n'est pas chiffrée, et le traitement des données par les modèles n'est pas documenté.

## Ce qu'on a écarté, et conclusion

JULIEN: Ce qu'on a écarté. Chez Microsoft, les compétences comptables de Copilot dans Excel, annoncées en novembre : elles passent par le programme Frontier, et l'offre concernée n'est pas précisée. Même chose pour les nouveaux modèles facturés à l'usage dans Excel, qui demandent un administrateur.
CLAIRE: Chez Anthropic, Claude Data, l'ancien Claude Dashboards, devenu disponible en novembre : il demande un connecteur vers un entrepôt de données, ce qui n'est pas la réalité de la plupart des P M E du lower mid market. Et Claude Design, intégré à Claude le premier décembre : l'offre n'est pas précisée dans les notes de version.
JULIEN: Récapitulons. Claude Sheets, en bêta dans toutes les offres payantes dont Pro depuis le dix novembre : à tester, pour une première esquisse de modèle et un pont de normalisation, à exporter vers Excel.
CLAIRE: Les tâches planifiées de Claude, qui tournent à distance depuis l'arrivée de Cowork sur le web en juillet, incluses dans Pro : à tester, pour la veille de cibles et la revue sectorielle avant le conseil.
JULIEN: Et Copilot Code, en préversion depuis le quatre décembre pour les abonnés Premium inscrits au programme Insider, au Canada et aux États-Unis : à surveiller.
CLAIRE: Merci de nous avoir écoutés. Demain, nouveaux outils, nouveaux cas.
JULIEN: À demain, et bonnes transactions.
