# Productiv'IA, épisode 3 : vos propres outils, vos documents au propre, et Claude au poignet

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA, l'émission qui vous fait découvrir des outils d'intelligence artificielle pour votre productivité personnelle, avec des cas pratiques à essayer le soir même.
CAMILLE: Épisode trois. Après la délégation et le courriel, le fil conducteur du jour, c'est fabriquer. Se fabriquer ses propres petits outils, produire des documents propres sans logiciel de mise en page, et avoir un assistant qui vous suit quand vous n'êtes pas devant l'écran.
ANTOINE: La méthode : les pages officielles des éditeurs d'abord, lues avant l'enregistrement, avec la date de lancement. Et ce qu'on n'a pas trouvé, on le dit.
CAMILLE: Au programme, cinq éléments, et Claude se taille la part du lion aujourd'hui. Trois nouveautés : installer un artefact comme une application sur votre ordinateur, Claude Design qui s'est installé dans Claude, et Claude pour Apple Watch.
ANTOINE: Puis deux astuces, parce que c'est notre règle quand il n'y a pas assez de nouveautés vérifiées : une astuce Claude Pro, les projets, pour ranger la paperasse d'une démarche longue. Et une astuce Copilot dans Microsoft 365, avec PowerPoint et Excel pour préparer un voyage en famille.
CAMILLE: Et pourquoi pas de nouveauté Copilot aujourd'hui ?
ANTOINE: Parce que les nouveautés de Copilot qu'on a lues ce mois-ci sur les pages officielles visent surtout les licences professionnelles, et que celles du grand public, on vous les a présentées aux épisodes un et deux. On préfère une astuce utile à une nouveauté inventée.

## Claude : installer un artefact comme application

ANTOINE: Camille, d'abord, un artefact, c'est quoi ?
CAMILLE: C'est ce que Claude fabrique à côté de la conversation : une petite page interactive, un outil, un tableau de bord, un formulaire. Jusqu'ici, ça vivait dans la fenêtre de Claude.
ANTOINE: Et la nouveauté ?
CAMILLE: Le vingt-quatre novembre deux mille vingt-six, Anthropic annonce qu'on peut installer un artefact comme une application sur Mac ou sur Windows. Il a sa propre fenêtre et sa propre icône. Sur Mac, il se range dans un dossier Claude Apps et se lance avec Spotlight. Sur Windows, il apparaît dans le menu Démarrer.
ANTOINE: Pour qui ?
CAMILLE: En bêta, en déploiement sur toutes les offres, gratuite, Pro, Max, Ultra, Team et Enterprise. Il faut l'application Claude pour Mac ou pour Windows à jour. Pas sur Linux, pas sur le web, pas sur mobile. Aucune restriction régionale sur la page, et le Canada fait partie des régions prises en charge par Anthropic. Inclus dans Pro, dont le prix en dollars canadiens n'a pas été vérifié au moment de l'enregistrement.
ANTOINE: Et les permissions ?
CAMILLE: C'est bien pensé. L'application demande chaque permission une par une : les notifications, les raccourcis clavier, flotter au-dessus des autres fenêtres, une icône dans la barre des menus. Et une dernière, beaucoup plus sérieuse : l'accès complet à l'ordinateur, c'est-à-dire exécuter des programmes, lire, modifier ou supprimer des fichiers sans redemander. Anthropic écrit noir sur blanc qu'il ne vérifie pas les applications avant que vous les installiez, et qu'il ne faut accorder cet accès que si vous faites confiance à ceux qui l'ont écrite.
ANTOINE: Une autorisation, c'est pour toujours ?
CAMILLE: Non, elle couvre une seule version. Après chaque mise à jour, même une modification que vous avez faite vous-même, l'application redemande.
ANTOINE: Et pour retirer une permission plus tard ?
CAMILLE: Sur Mac, cliquez sur le nom de l'application dans la barre des menus, puis Permissions. Sur Windows, clic droit sur la barre de titre. La page d'aide précise que retirer l'accès complet peut recharger ou fermer l'application, et arrête les programmes qu'elle a lancés, mais n'annule pas les changements déjà faits. D'où l'intérêt de ne pas l'accorder au départ.
ANTOINE: Et du code venu d'ailleurs ?
CAMILLE: Bonne question. La page d'aide prévient que du code chargé depuis d'autres sites peut changer sans nouvelle demande de permission. Pour un outil personnel, demandez à Claude de tout garder dans l'artefact, sans ressource externe.

## Artefact installé, cas pratique : le suivi des médicaments et rendez-vous d'un parent

ANTOINE: Le cas pratique. La situation ?
CAMILLE: Vous aidez un parent âgé. Il y a ses médicaments, ses rendez-vous chez le médecin, le renouvellement des ordonnances à la pharmacie. Aujourd'hui, c'est une feuille sur le frigo et des notes dans trois applications différentes.
ANTOINE: La demande exacte ?
CAMILLE: « Crée-moi un petit outil, en artefact, pour suivre les soins de ma mère. Un onglet Médicaments, avec le nom, la dose, l'heure et la date de renouvellement. Un onglet Rendez-vous, avec la date, le lieu et les questions à poser. En haut, un encadré qui affiche ce qui arrive dans les sept prochains jours. Les données restent dans l'outil, sans connexion à aucun service. Utilise de grosses polices, lisibles. »
ANTOINE: Le résultat ?
CAMILLE: Un outil qui fonctionne dans la conversation. Vous le testez, vous demandez deux ou trois ajustements, une couleur pour les renouvellements à moins de cinq jours par exemple. Puis clic droit sur l'artefact, Install as app. Et il est dans votre Dock ou votre menu Démarrer.
ANTOINE: La vérification ?
CAMILLE: Saisissez deux médicaments et un rendez-vous de test, puis vérifiez que l'encadré des sept jours affiche les bons éléments. Testez un renouvellement à cheval sur la fin du mois : c'est typiquement là qu'un petit outil fait maison se trompe de date.
ANTOINE: Le piège ?
CAMILLE: Le premier : croire que c'est un outil médical. C'est un pense-bête. La dose et l'horaire, c'est l'ordonnance et le pharmacien qui font foi. Le second : accorder l'accès complet à l'ordinateur. Cet outil n'en a aucun besoin. Les notifications, à la rigueur. Et un point qu'on n'a pas trouvé sur la page d'aide : comment et où sont conservées les données saisies dans une application installée. Donc pour un usage sensible, gardez aussi une copie papier.
ANTOINE: L'avant-après ?
CAMILLE: Avant, trois applications et une feuille sur le frigo. Après, une fenêtre qui s'ouvre en un clic et qui vous dit ce qui arrive cette semaine.

## Artefact installé : deuxième cas, pas à pas et verdict

ANTOINE: Un deuxième usage, plus léger ?
CAMILLE: Le compteur de temps par client, pour un travailleur autonome. Demande : « Crée un minuteur avec une liste de clients. Je clique sur un client pour démarrer, je clique pour arrêter, et un tableau cumule les heures par client et par semaine, avec un bouton pour exporter en C S V. » Vérification : chronométrez dix minutes avec votre téléphone en parallèle, et comparez. Piège : oublier d'exporter régulièrement, puisqu'on ne sait pas comment les données sont conservées d'une mise à jour à l'autre. Après : un outil taillé pour vous, au lieu d'un abonnement à une application de suivi du temps.
ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : mettez à jour Claude Desktop, menu Claude puis Check for Updates sur Mac, ou Help puis Check for Updates sur Windows. Deux : demandez un petit outil simple. Trois : testez-le et ajustez-le dans la conversation. Quatre : clic droit sur l'artefact, Install as app. Cinq : au premier lancement, lisez chaque demande de permission, et refusez l'accès complet. Si l'option n'apparaît pas, c'est peut-être que la bêta n'est pas encore arrivée chez vous, ou que c'est un ancien artefact.
ANTOINE: Verdict ?
CAMILLE: À tester. Avec une règle d'or : jamais d'accès complet à l'ordinateur sans raison précise.

## Claude Design arrive dans Claude

ANTOINE: Deuxième nouveauté : Claude Design.
CAMILLE: Claude Design, c'est créer du visuel en discutant avec Claude : des designs, des prototypes interactifs, des documents d'une page. Claude construit le résultat sur un canevas, et vous l'ajustez par la discussion, par des commentaires posés sur le visuel, ou en modifiant le canevas vous-même.
ANTOINE: Qu'est-ce qui a changé ?
CAMILLE: Jusqu'ici, Design vivait sur un site séparé. Le premier décembre deux mille vingt-six, Anthropic annonce qu'il a emménagé dans Claude, comme un type d'artefact, sur toutes les offres, de la gratuite à Enterprise. Le site séparé ferme le quatorze décembre. Si vous y avez des projets, déplacez-les ou téléchargez-les avant cette date.
ANTOINE: Et on en sort quoi ?
CAMILLE: La page d'aide liste l'exportation en P D F, en PowerPoint, vers Google Slides, en page H T M L autonome, ou en archive compressée, et un envoi vers Canva. Le visuel ne reste pas prisonnier de Claude.
ANTOINE: Où le trouver ?
CAMILLE: Depuis une conversation, ou depuis l'onglet Artefacts, avec une tuile Design. Et aussi dans les applications iPhone et Android.

## Claude Design, cas pratique : l'affiche de la vente de garage du quartier

ANTOINE: La situation ?
CAMILLE: Vous organisez une vente de garage collective dans votre rue, au printemps. Il faut une affiche pour les poteaux et le babillard de l'épicerie, et une version pour le groupe du quartier en ligne. Vous n'avez ni logiciel de mise en page ni talent de graphiste.
ANTOINE: La demande exacte ?
CAMILLE: « Crée une affiche format lettre pour une vente de garage collective, rue des Érables, le samedi seize mai, de huit heures à quatorze heures, remise au dimanche en cas de pluie. Mets en avant trois catégories : vêtements d'enfants, outils, livres. Ajoute un encadré : Les profits d'une table vont à la bibliothèque de l'école. Style joyeux, très lisible de loin, couleurs de printemps. Puis fais une version carrée pour les réseaux sociaux. »
ANTOINE: Le résultat ?
CAMILLE: Une affiche sur le canevas, que vous ajustez. Vous cliquez sur la date et vous laissez un commentaire, plus gros. Puis vous exportez en P D F pour l'impression, et la version carrée en image ou vers Canva.
ANTOINE: La vérification ?
CAMILLE: La date, l'heure et l'adresse, lettre par lettre, sur le P D F exporté, pas seulement sur le canevas. Et vérifiez que le seize mai tombe bien un samedi l'année visée : un outil peut écrire un jour de la semaine qui ne correspond pas à la date.
ANTOINE: Le piège ?
CAMILLE: Un visuel soigné inspire confiance, même quand il contient une erreur. C'est le piège classique : on relit moins un beau document. Autre piège : la page d'aide signale qu'il n'y a pas d'historique des versions pour l'instant. Exportez une copie avant de grosses modifications.
ANTOINE: L'avant-après ?
CAMILLE: Avant, une heure dans un traitement de texte pour un résultat moyen. Après, quinze minutes, deux formats, et une affiche qui donne envie de venir.
ANTOINE: Un deuxième usage de Design, plus utile au quotidien ?
CAMILLE: L'horaire de garde partagée. La situation : deux parents séparés, deux enfants, des semaines en alternance, et des exceptions pour les fêtes. Demande : « Crée un calendrier d'une page pour janvier à juin, avec une couleur par parent, les semaines en alternance à partir du lundi cinq janvier, et les exceptions que je te liste. Ajoute en bas les numéros utiles de l'école et du service de garde. Exporte-le en P D F. » Vérification : prenez trois dates au hasard et refaites l'alternance de tête, puis contrôlez les exceptions une par une. Piège : une semaine décalée en milieu de calendrier, qui se propage jusqu'en juin. Après : un document clair que les deux parents et les enfants comprennent, au lieu d'un fil de textos.

## Claude Design : pas à pas, limites et verdict

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : ouvrez Claude, onglet Artefacts. Deux : choisissez la tuile Design. Trois : décrivez une fiche d'une page pour quelque chose de réel dans votre semaine, une recette de famille, un horaire de garde partagée, une invitation. Quatre : faites deux retouches par commentaire. Cinq : exportez en P D F, ouvrez le fichier, et relisez-le.
ANTOINE: Les limites ?
CAMILLE: L'utilisation de Design puise dans les mêmes limites que le reste de votre usage de Claude ; si vous atteignez la limite, Design est indisponible jusqu'à la remise à zéro. Pas de règle de confidentialité propre à Design dans la page d'aide : ce sont celles de votre compte. Et sur mobile, on ne peut pas modifier le partage.
ANTOINE: Verdict ?
CAMILLE: À tester, surtout pour l'exportation en P D F et en PowerPoint.

## Claude pour Apple Watch

ANTOINE: Troisième nouveauté, la plus récente : le premier décembre deux mille vingt-six, Anthropic a lancé Claude pour Apple Watch.
CAMILLE: Et ce qu'on y fait, c'est parler. Des conversations vocales avec Claude depuis le poignet, en démarrant une nouvelle session ou en reprenant une conversation récente.
ANTOINE: Pour qui ?
CAMILLE: Toutes les offres, même la gratuite. Il faut une Apple Watch sous watchOS vingt-six ou plus récent, et un iPhone jumelé avec la dernière version de l'application Claude. La montre fonctionne sans l'iPhone sur le Wi-Fi ou le cellulaire, mais environ tous les quatorze jours, elle a besoin de l'iPhone à côté pour se reconnecter.
ANTOINE: Au Canada, et en français ?
CAMILLE: Aucune restriction régionale sur la page d'aide. Pour la langue, la page mentionne un réglage de langue pendant l'appel, sans liste des langues prises en charge. Et la réponse vocale par oui ou non pour approuver une action est décrite en anglais. En français, comptez sur les boutons.
ANTOINE: Les approbations ?
CAMILLE: Quand Claude a besoin d'une permission, la montre affiche une carte : autoriser une fois, toujours autoriser, ou refuser. Pour la position, l'agenda et les rappels, seulement autoriser une fois ou refuser. Et depuis la montre, Claude ne peut ni créer ni modifier d'événements ou de rappels ; il peut les consulter si vous l'autorisez dans les réglages de l'iPhone.

## Claude au poignet, cas pratique : l'épicerie et le souper, les mains pleines

ANTOINE: La situation ?
CAMILLE: Dix-sept heures trente, vous sortez du travail à pied. Vous savez qu'il faut passer à l'épicerie, mais vous n'avez aucune idée du souper. Le téléphone est dans le sac, les mains sont prises.
ANTOINE: La demande exacte, à voix haute ?
CAMILLE: « J'ai du poulet, du riz et des poivrons à la maison. Propose-moi un souper pour quatre, prêt en trente minutes, sans arachides. Dis-moi seulement ce que je dois acheter en plus, en moins de dix articles. » Puis, en reprenant la conversation : « Récapitule la liste d'achats. »
ANTOINE: Le résultat ?
CAMILLE: Une idée de recette et une courte liste, dictée et lue sur la montre. Et comme la conversation est la même, vous la retrouvez ensuite sur l'iPhone pour lire la recette complète en cuisinant.
ANTOINE: La vérification ?
CAMILLE: L'allergie. Si quelqu'un est allergique, relisez les ingrédients de chaque produit acheté sur l'emballage. Une recette sans arachides ne garantit pas une sauce du commerce sans arachides.
ANTOINE: Le piège ?
CAMILLE: Croire que Claude a ajouté la liste à vos Rappels. Depuis la montre, il ne peut pas créer de rappel, la page d'aide le dit. La liste reste dans la conversation. Et parler à sa montre dans la rue, c'est parler à voix haute : rien de confidentiel.
ANTOINE: L'avant-après ?
CAMILLE: Avant, s'arrêter sur le trottoir pour taper sur le téléphone. Après, une question parlée, une liste, et on continue de marcher.
ANTOINE: Un autre usage au poignet ?
CAMILLE: Préparer un rendez-vous en marchant. Vous allez chez le comptable dans dix minutes. Demande : « Reprends notre conversation d'hier sur mes questions d'impôts, et récapitule-moi les trois questions que je voulais poser. » Vérification : rien de bien sorcier, vous les relirez sur le téléphone dans la salle d'attente. Piège : demander à Claude de créer un rappel pour la réponse du comptable ; depuis la montre, il ne peut pas. Notez-le sur le téléphone. Après : vous arrivez au rendez-vous avec vos questions en tête, plutôt qu'en cherchant dans vos notes.
ANTOINE: Pas à pas et verdict ?
CAMILLE: Mettez à jour l'application Claude sur l'iPhone, vérifiez que la montre est sous watchOS vingt-six, puis ouvrez Claude sur la montre et posez une question simple sur votre journée. Dans les réglages de l'iPhone, décidez si Claude peut consulter votre agenda depuis la montre. Verdict : à tester, si vous avez une Apple Watch récente.

## Claude Pro, astuce : un projet pour une démarche longue

ANTOINE: Place aux astuces. La première chez Claude, et ce n'est pas une nouveauté : les projets.
CAMILLE: Selon le centre d'aide, un projet est un espace de travail autonome, avec son propre historique de conversations et sa propre base de connaissances. Vous y déposez des documents, vous donnez des instructions propres au projet, et toutes les conversations du projet s'en servent. Les projets existent sur toutes les offres ; sur les offres payantes, dont Pro, quand les documents approchent de la limite, Claude passe en mode de recherche dans la base, ce qui augmente la capacité jusqu'à dix fois, selon Anthropic. Une nouvelle version, en bêta, est en déploiement pour Pro.
ANTOINE: Le cas pratique ?
CAMILLE: La situation : vous faites une réclamation à votre assurance habitation après un dégât d'eau. Il y a la police, les photos, les soumissions des entrepreneurs, les échanges avec l'expert en sinistre. Ça va durer des semaines, et à chaque appel, vous cherchez le bon document.
ANTOINE: La demande exacte ?
CAMILLE: D'abord, les instructions du projet : « Ce projet concerne ma réclamation pour le dégât d'eau du sous-sol. Réponds toujours en citant le document et la page. Si l'information n'est pas dans les documents du projet, dis-le. » Puis vous déposez la police et les soumissions. Et avant chaque appel : « Prépare-moi une fiche pour mon appel avec l'expert : ce que couvre ma police pour les dégâts d'eau, la franchise, les montants des soumissions, et les questions encore sans réponse dans nos échanges. »
ANTOINE: Le résultat ?
CAMILLE: Une fiche d'appel avec des citations vers la police. Et au fil des semaines, chaque nouveau document s'ajoute au projet.
ANTOINE: La vérification ?
CAMILLE: La franchise et les exclusions, directement dans la police, à la page citée. C'est le passage qui décidera du chèque.
ANTOINE: Le piège ?
CAMILLE: Prendre la lecture de Claude pour une interprétation juridique de votre contrat. En cas de désaccord avec l'assureur, c'est le texte de la police, et éventuellement un professionnel, qui tranchent. Autre piège : déposer des documents qui ne concernent pas la réclamation. Plus la base est propre, plus les réponses sont précises.
ANTOINE: L'avant-après ?
CAMILLE: Avant, un dossier de courriels et de photos à fouiller à chaque appel. Après, une fiche prête en deux minutes, avec les références. Verdict : à tester, pour toute démarche qui s'étale sur plusieurs semaines.
ANTOINE: D'autres démarches où ça marche ?
CAMILLE: Toutes celles qui durent : une rénovation avec plusieurs soumissions, la succession d'un parent, une demande d'aide financière pour les études, un dossier d'immigration d'un proche. Le principe est le même : un projet par démarche, des instructions qui exigent des citations, et une fiche avant chaque appel ou chaque rendez-vous.

## Copilot, astuce : préparer un voyage en famille avec PowerPoint et Excel

ANTOINE: Dernière astuce, chez Microsoft. Pas une nouveauté non plus.
CAMILLE: Selon la page de Microsoft sur Copilot dans les abonnements Personnel, Famille et Premium, Copilot dans PowerPoint permet de passer d'une diapositive vide à une présentation complète, et Copilot dans Excel peut analyser votre budget de voyage et suggérer des idées pour le respecter. La page cite aussi OneNote pour créer un itinéraire. Avec deux réserves : dans Famille et Premium, ces fonctions sont réservées au titulaire, et elles comptent dans les limites d'utilisation de l'I A.
ANTOINE: Le cas pratique ?
CAMILLE: La situation : vous voulez convaincre la famille de partir une semaine en Gaspésie l'été prochain, plutôt qu'à la plage habituelle. Il faut un budget crédible, et une présentation pour le conseil de famille du dimanche.
ANTOINE: La demande exacte ?
CAMILLE: D'abord dans Excel, sur votre classeur de budget avec l'hébergement, l'essence, les repas et les activités : « Analyse ce budget de voyage. Indique le total, la part de chaque poste, et propose trois façons de réduire le total de quinze pour cent sans retirer d'activité. » Puis dans PowerPoint : « Crée une présentation de six diapositives pour convaincre ma famille de partir une semaine en Gaspésie en juillet : le parcours, trois activités pour les enfants, le budget total et la comparaison avec nos vacances habituelles. Ton enthousiaste, peu de texte par diapositive. »
ANTOINE: Le résultat ?
CAMILLE: Une analyse du budget avec des pistes d'économie, puis une présentation prête à retoucher.
ANTOINE: La vérification ?
CAMILLE: Le total dans Excel : refaites la somme vous-même. Et dans PowerPoint, vérifiez chaque chiffre repris du budget, ainsi que les activités proposées : horaires, prix et ouverture en juillet, sur les sites officiels des attraits. Une présentation peut décrire une activité qui n'existe plus.
ANTOINE: Le piège ?
CAMILLE: Les suggestions d'économie trop belles. Un hébergement « moins cher » proposé sans source n'est qu'une idée, pas un prix. Vérifiez tout ce qui est chiffré avant de présenter.
ANTOINE: L'avant-après ?
CAMILLE: Une soirée à monter la présentation, contre une demi-heure de vérification et de retouches. Verdict : à tester, pour les abonnés Personnel, Famille ou Premium.
ANTOINE: Et OneNote, dont tu parlais ?
CAMILLE: Oui, troisième étape une fois le voyage accepté. La page de Microsoft cite justement Copilot dans OneNote pour créer un itinéraire de voyage. Demande : « Crée un itinéraire jour par jour pour une semaine en Gaspésie en juillet, au départ de Québec, avec au plus quatre heures de route par jour, une activité pour les enfants chaque jour et une option en cas de pluie. » Vérification : les temps de route, sur une application de cartes, et les réservations à faire tôt. Piège : un itinéraire qui enchaîne trop de kilomètres avec des enfants ; demandez à Copilot de l'alléger si une journée dépasse votre limite. Après : un carnet de voyage partagé dans OneNote, prêt pour la famille.
ANTOINE: Et la langue ?
CAMILLE: La page de Microsoft ne précise pas les langues prises en charge par Copilot dans ces applications. Testez vos demandes en français, et voyez.

## Conclusion

ANTOINE: On récapitule les verdicts.
CAMILLE: Installer un artefact comme application : à tester, sans jamais accorder l'accès complet sans raison. Claude Design dans Claude : à tester, pour ses exportations en P D F et en PowerPoint. Claude pour Apple Watch : à tester, si vous avez une montre récente. Les projets de Claude Pro, en astuce : à tester pour les démarches longues. Et Copilot dans PowerPoint et Excel, en astuce : à tester.
ANTOINE: Le fil rouge du jour : plus un résultat est beau ou pratique, plus il mérite d'être relu. Une affiche, un outil maison, une présentation : vérifiez les dates et les chiffres sur le fichier final.
CAMILLE: Votre devoir : fabriquez un seul petit outil ou une seule fiche, pour un vrai besoin de votre semaine, et relisez-la comme si quelqu'un d'autre l'avait faite.
ANTOINE: Les sources officielles sont dans la description de l'épisode. À partir de demain, un nouvel épisode chaque matin vers six heures.
CAMILLE: Merci de votre écoute, et à demain sur Productiv'IA.
