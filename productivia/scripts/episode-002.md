# Productiv'IA — Épisode 2 : Des agents qui travaillent dans vos applications

*Podcast quotidien : chaque jour, jusqu'à cinq nouveaux outils d'IA pour la productivité personnelle, analysés à partir de sources officielles.*
*Animateurs : Antoine et Camille. Enregistré le 1er décembre 2026. Sources : voir `sources/episode-002.md`.*

---

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA. Je suis Antoine.

CAMILLE: Et moi, Camille. Hier, pour notre premier épisode, on vous a présenté quatre outils : Amazon Quick Docs, le serveur M C P de Gemini Notebook, la capture de réunions de OneNote, et le tableau blanc et le tableur de Claude.

ANTOINE: Rappel de la méthode en trois phrases. On part des sources officielles des éditeurs. On regarde d'abord les dernières vingt-quatre heures, puis les sept derniers jours. Et on ne remplit jamais artificiellement.

CAMILLE: Et aujourd'hui, ça se traduit par trois outils, pas cinq. Plus une courte rubrique « en bref » pour des nouveautés plus modestes, qui ne méritent pas une analyse complète.

ANTOINE: Le fil rouge du jour : des agents d'IA qui ne restent plus dans une fenêtre de discussion, mais qui vont travailler dans vos applications. Votre messagerie, votre agenda, votre bureau.

CAMILLE: Et vous allez entendre nos étiquettes habituelles : fait vérifié, déclaration de l'éditeur, résultat indépendant, calcul, hypothèse et incertitude. On commence.

## Outil 1 : les capacités proactives d'AWS Quick

CAMILLE: Premier outil, et c'est le plus récent. On reste chez Amazon, mais ce n'est pas Quick Docs, dont on a parlé hier. C'est une autre nouveauté de la même plateforme : ce qu'Amazon appelle les capacités proactives de Quick.

ANTOINE: Fait vérifié : la page des nouveautés d'Amazon Web Services publiée le trente novembre deux mille vingt-six l'annonce en préversion. Le titre dit, en substance, que Quick repère ce qui change dans votre travail et fait les relances comme vous le feriez.

CAMILLE: Concrètement ?

ANTOINE: Fait vérifié, d'après l'annonce : Quick surveille vos courriels, vos réunions, vos discussions, vos documents, vos tableaux de bord et l'actualité. Quand quelque chose bouge, il prépare une relance dans votre style. Il montre ses sources, et il n'envoie rien sans votre accord. Les mises à jour urgentes peuvent déclencher une notification sur votre téléphone. Les autres attendent dans Quick, dans une sorte de fil.

CAMILLE: Quel problème ça résout ?

ANTOINE: Et la différence avec Quick Docs ? Quick Docs, c'est un document où l'agent travaille quand vous le lui demandez. Ici, c'est l'inverse : l'agent prend l'initiative de vous signaler quelque chose. Le problème résolu, c'est celui des relances oubliées. Un cas concret : vous êtes chargée de projet. Un client répond dans un fil de courriels qu'il décale sa livraison. En même temps, une réunion de la veille avait fixé une date dans un compte rendu. Avant : vous devez faire le lien vous-même, et souvent vous vous en rendez compte trois jours plus tard.

CAMILLE: Et après ?

ANTOINE: Après, si l'outil tient sa promesse, Quick remarque l'écart entre le courriel et le compte rendu, et vous propose un brouillon de message à l'équipe pour ajuster le calendrier. Vous relisez, vous corrigez, vous envoyez. Hypothèse : le gain se mesure surtout en oublis évités, pas en minutes gagnées.

CAMILLE: Déclaration de l'éditeur, je suppose, pour l'efficacité ?

ANTOINE: Exactement. Déclaration de l'éditeur : Amazon affirme que ça fonctionne dès le premier jour, sans configuration pour les utilisateurs, dans le cadre des permissions que l'entreprise a déjà. Nous n'avons trouvé aucun test indépendant de ces capacités. C'est trop récent.

CAMILLE: Niveau de maturité et accès ?

ANTOINE: Fait vérifié : c'est une préversion, et ce sont les administrateurs qui doivent demander l'accès, en s'inscrivant ou en passant par leur équipe de compte chez Amazon. Donc ce n'est pas un outil qu'un particulier active tout seul aujourd'hui.

CAMILLE: Disponibilité géographique ?

ANTOINE: Fait vérifié : dans toutes les régions d'Amazon Web Services où Quick est disponible. La page renvoie vers une liste de régions que nous n'avons pas détaillée.

CAMILLE: Les plateformes ?

ANTOINE: Pour cette fonction, la page parle seulement des notifications sur le téléphone. On sait depuis hier que Quick a une application de bureau pour mac O S et Windows, et des extensions de navigateur. Mais l'annonce ne dit pas sur quelles interfaces les relances proactives apparaissent. Incertitude.

CAMILLE: Les intégrations ?

ANTOINE: Courriel, réunions, messagerie instantanée, documents, tableaux de bord et actualités, d'après l'annonce. Elle ne cite pas de logiciel précis pour cette fonction.

CAMILLE: Et le prix ?

ANTOINE: Pour les capacités proactives elles-mêmes : prix non vérifié au moment de l'enregistrement. L'annonce ne dit pas non plus sur quelles offres de Quick elles seront incluses. Rappel, fait vérifié hier sur la page tarifaire officielle mise à jour le vingt-neuf novembre : Quick a une offre gratuite pour un seul utilisateur, et une offre Plus à vingt dollars américains par mois en paiement annuel. Mais on ne sait pas si la préversion proactive y est accessible. Période d'essai et limites gratuites pour cette fonction : rien trouvé.

CAMILLE: Sécurité, confidentialité ?

ANTOINE: Pour cette fonction précise : information de sécurité non trouvée dans les sources publiques consultées, en dehors du respect des permissions existantes et de la validation avant envoi. Hier, on avait relevé dans la foire aux questions de Quick une déclaration de l'éditeur : pas d'entraînement des modèles sur vos données, dans aucune offre. Rien de spécifique ici sur le stockage ou la conformité.

CAMILLE: Les limites et les risques ?

ANTOINE: Le premier, c'est le bruit. Un assistant qui surveille tout peut vous inonder de suggestions. Le deuxième, c'est la confiance excessive : un brouillon dans votre style, c'est tentant d'envoyer sans relire. Le troisième, c'est la surface d'accès : pour être proactif, l'outil doit lire beaucoup de choses. Hypothèse : c'est acceptable dans une entreprise qui a déjà tout chez Amazon, moins pour un usage personnel.

CAMILLE: Effort d'apprentissage ?

ANTOINE: Faible pour l'utilisateur, d'après l'éditeur. Plus élevé pour l'administrateur qui doit demander l'accès et régler les permissions.

CAMILLE: Verdict ?

ANTOINE: À surveiller. C'est une idée forte pour la productivité, mais c'est une préversion d'entreprise sur demande, sans prix ni détails de confidentialité.

## Outil 2 : Claude, « Installer comme application »

CAMILLE: Deuxième outil, chez Anthropic. Une fonction qui s'appelle « Installer comme application ».

ANTOINE: Fait vérifié : Anthropic l'a annoncée le vingt-quatre novembre deux mille vingt-six, sur son site et dans ses notes de version, en bêta. L'idée : transformer un artefact, c'est-à-dire une petite application que Claude a créée pour vous dans la conversation, en vraie application sur votre Mac ou votre PC Windows. Avec son icône et sa fenêtre.

CAMILLE: Un exemple ?

ANTOINE: L'éditeur cite une calculatrice, un outil de suivi ou un formulaire. Prenons un cas concret : vous suivez vos heures facturables. Avant : soit vous payez une application spécialisée, soit vous tenez un tableur, que vous ouvrez dix fois par jour.

CAMILLE: Et après ?

ANTOINE: Après, vous demandez à Claude un petit chronomètre de suivi d'heures par client. Vous l'ajustez en discutant. Puis, depuis le menu de partage de l'artefact, vous choisissez « Installer comme application ». Il apparaît sur votre bureau, et il peut même, si vous l'autorisez, avoir une icône dans la barre de menus, un raccourci clavier global, et envoyer des notifications.

CAMILLE: Et il peut utiliser Claude ?

ANTOINE: Fait vérifié : oui. L'application peut faire appel à Claude et à vos connecteurs, sans clé d'accès ni connexion séparée, puisqu'elle utilise votre compte. Et les requêtes qu'elle envoie comptent dans les limites d'utilisation de votre offre.

CAMILLE: Parlons permissions, parce qu'une application installée, ce n'est pas anodin.

ANTOINE: C'est le cœur du sujet. Fait vérifié, il y a trois niveaux. Par défaut, l'application peut faire seulement ce qu'un navigateur peut faire. Ensuite, des permissions d'application : fenêtre toujours au premier plan, raccourcis globaux, notifications. Enfin, l'accès complet à l'ordinateur : lancer des programmes, lire, modifier ou supprimer des fichiers sans demander à chaque fois.

CAMILLE: Ça, c'est puissant.

ANTOINE: Et c'est encadré. Fait vérifié : l'accès complet est réservé aux applications que vous avez créées vous-même, ou, sur les offres Équipe et Entreprise, à celles créées par des membres de votre organisation. Et l'autorisation ne vaut que pour la version actuelle : après chaque mise à jour, Claude redemande.

CAMILLE: Et les risques ?

ANTOINE: Fait vérifié, Anthropic l'écrit lui-même : l'entreprise ne vérifie pas les applications avant que vous les installiez. Et les parties d'une application qui viennent d'un autre site web peuvent changer sans nouvelle demande de permission. Donc notre conseil : n'accordez jamais l'accès complet à une application que vous ne comprenez pas, et évitez celles qui chargent du contenu externe.

CAMILLE: Disponibilité ?

ANTOINE: Fait vérifié : en bêta sur toutes les offres, dans l'application Claude pour Mac et pour Windows uniquement. Pas sur le web ni sur mobile. Il faut être en ligne et connecté pour ouvrir l'application. Sur l'offre Équipe, c'est activé par défaut, mais sans l'accès complet. Sur l'offre Entreprise, c'est désactivé jusqu'à ce qu'un propriétaire l'active. Et les organisations configurées pour la conformité HIPAA, la loi américaine sur les données de santé, ne peuvent pas l'utiliser, ni les déploiements hybrides.

CAMILLE: Géographie ?

ANTOINE: Information non trouvée dans les sources consultées.

CAMILLE: Les limites techniques ?

ANTOINE: Fait vérifié : certains artefacts ne peuvent pas être installés, notamment les documents, les présentations et les feuilles de calcul de Claude. Et puisque l'application dépend de votre compte, elle ne fonctionne pas hors ligne.

CAMILLE: Le prix ?

ANTOINE: La fonction est incluse, sans supplément annoncé, mais elle consomme votre quota d'utilisation. Le prix des offres Claude : prix non vérifié au moment de l'enregistrement. Période d'essai : rien trouvé. Et l'annonce dit « toutes les offres », sans détailler les limites de l'offre gratuite.

CAMILLE: Confidentialité, entraînement, stockage ?

ANTOINE: Information non trouvée dans les sources publiques consultées pour cette fonction, en dehors de l'exclusion des organisations HIPAA. Hypothèse : les règles générales de votre offre Claude s'appliquent, mais nous ne l'avons pas vérifié aujourd'hui.

CAMILLE: Effort d'apprentissage ?

ANTOINE: Faible. On décrit l'outil en langage naturel, et l'installation tient en deux clics.

CAMILLE: Et si on veut l'essayer ce soir, par où on commence ?

ANTOINE: Trois étapes. Un : mettez à jour l'application Claude sur votre Mac ou votre PC. Deux : demandez un outil très simple, sans accès à vos fichiers, par exemple un minuteur Pomodoro qui note combien de séances vous avez faites dans la journée. Trois : installez-le, laissez les permissions par défaut, et utilisez-le une semaine. Si vous l'ouvrez tous les jours, vous saurez que le concept vous sert.

CAMILLE: Et un deuxième cas d'usage, plus ambitieux ?

ANTOINE: Un petit tableau de bord personnel qui, chaque matin, vous résume vos tâches à partir de vos connecteurs. Mais là, on touche à vos données et à votre quota d'utilisation. Hypothèse : c'est ce genre d'usage qui consommera le plus vite les limites de votre offre.

CAMILLE: Verdict ?

ANTOINE: À tester, pour se fabriquer de petits outils personnels sur mesure. Avec une règle simple : permissions minimales, et jamais l'accès complet sans comprendre ce que fait l'application.

## Outil 3 : les serveurs M C P et l'outil en ligne de commande de Google Workspace

CAMILLE: Troisième outil, chez Google : les serveurs M C P et l'outil en ligne de commande officiels de Google Workspace.

ANTOINE: Fait vérifié : le blogue officiel des mises à jour de Workspace l'a annoncé le vingt-quatre novembre deux mille vingt-six. Les serveurs M C P et l'outil en ligne de commande passent en disponibilité générale. Le déploiement se fait sur deux semaines.

CAMILLE: On rappelle ce que ça permet ?

ANTOINE: Un assistant d'IA comme Claude, ou l'outil Antigravity de Google, peut travailler directement dans vos services Workspace. Fait vérifié : Gmail, Drive, Docs, Sheets, Slides, Agenda, Chat et Tasks. Keep est annoncé « bientôt ».

CAMILLE: Le cas concret ?

ANTOINE: La préparation de votre semaine, le lundi matin. Avant : vous ouvrez votre agenda, vous cherchez dans Gmail les fils liés à chaque réunion, vous retrouvez les documents dans Drive, et vous vous faites une liste à la main. Une demi-heure, facilement.

CAMILLE: Et après ?

ANTOINE: Après, vous demandez à votre assistant : « Pour chacune de mes réunions de la semaine, retrouve le dernier courriel échangé et le document lié, et prépare-moi une note d'une page. » L'assistant passe par les serveurs M C P officiels de Google. Et pour les actions sensibles, comme envoyer un courriel, une confirmation humaine peut être exigée.

CAMILLE: Qui peut l'utiliser ?

ANTOINE: Fait vérifié : tous les clients et développeurs de Google Workspace. Le guide de configuration précise que dans Claude, sur le web ou sur l'application de bureau, il faut une offre Pro, Max, Équipe ou Entreprise. Incertitude : l'annonce ne dit pas si les comptes Google personnels sont concernés. Et la documentation précise que certaines commandes, comme l'écriture dans Google Chat, ne fonctionnent pas avec un compte personnel.

CAMILLE: Les plateformes ?

ANTOINE: Les serveurs M C P sont en ligne, donc indépendants du système. L'outil en ligne de commande, d'après la documentation, fonctionne sur Linux, mac O S et Windows. Il s'adresse à des outils comme Claude Code, Codex ou Antigravity.

CAMILLE: Le prix ?

ANTOINE: Là, c'est intéressant. Fait vérifié : Google crée deux paliers d'utilisation. Le palier standard est gratuit, avec des quotas publiés : la documentation indique un plafond de cinq mille requêtes par jour, par projet et par produit, pour les serveurs M C P. Le palier étendu, pour les gros volumes, sera facturé à partir du premier avril deux mille vingt-sept. Déclaration de l'éditeur : Google estime que plus de quatre-vingt-dix-neuf pour cent des développeurs actifs resteront sur le palier gratuit.

CAMILLE: Et le prix du palier étendu ?

ANTOINE: Prix non vérifié au moment de l'enregistrement : la documentation parle de tranches de facturation sans donner de prix unitaire. Et l'abonnement Workspace lui-même, nous n'avons pas vérifié son prix aujourd'hui.

CAMILLE: Sécurité ?

ANTOINE: C'est le point fort de l'annonce. Fait vérifié : les administrateurs peuvent gérer les outils d'IA externes, les serveurs M C P et l'outil en ligne de commande depuis la console d'administration. Les agents doivent s'identifier lors de l'authentification. Des confirmations humaines peuvent être imposées pour les actions sensibles. Les règles existantes de protection contre la perte de données s'appliquent automatiquement. Et les actions des agents apparaissent dans les journaux d'audit.

CAMILLE: Et la confidentialité ?

ANTOINE: Déclaration de l'éditeur : Google affirme que les mêmes standards de confidentialité et de protection des données s'appliquent à tous les paliers. Un nouvel avenant sur les outils d'IA interdit de conserver certaines données issues des interfaces « pendant de longues périodes » et d'aspirer massivement les données. Sur l'entraînement des modèles : information non trouvée dans les sources publiques consultées. Petit détail technique : l'outil en ligne de commande envoie des statistiques d'utilisation par défaut, sans le contenu, et on peut les désactiver.

CAMILLE: Les limites opérationnelles ?

ANTOINE: Fait vérifié : à partir du premier février deux mille vingt-sept, Google exigera que les agents d'IA passent par ces serveurs M C P ou par l'outil en ligne de commande. Calcul : ça laisse environ deux mois aux développeurs d'outils non officiels pour s'adapter. Hypothèse : certains outils tiers que vous utilisez avec Gmail pourraient changer de fonctionnement d'ici là.

CAMILLE: Les risques ?

ANTOINE: Donner à un assistant l'accès à votre messagerie, c'est lui donner accès à beaucoup de données sensibles. Le bon réflexe : commencer en lecture seule, et garder la confirmation humaine pour tout envoi.

CAMILLE: Effort d'apprentissage ?

ANTOINE: Faible si votre administrateur l'a activé et que vous utilisez Claude : on ajoute le connecteur et on parle. Moyen à élevé pour l'outil en ligne de commande.

CAMILLE: Comment on démarre, concrètement ?

ANTOINE: Si vous êtes dans une organisation, la première étape, c'est votre administrateur : il doit autoriser les outils d'IA externes dans la console. Ensuite, dans Claude, vous ajoutez les serveurs Workspace comme connecteurs. Et commencez par une tâche en lecture seule : par exemple, « résume-moi les courriels non lus de mes trois principaux clients ». Ne donnez la permission d'envoyer ou de modifier qu'une fois que vous avez confiance dans les résultats.

CAMILLE: Et un autre cas d'usage ?

ANTOINE: Le classement de Drive. Avant : des dizaines de fichiers mal nommés dans un dossier « À trier ». Après : vous demandez à l'assistant de proposer un plan de classement et de nouveaux noms, vous validez, et il déplace les fichiers. Là encore, avec une confirmation humaine pour chaque modification.

CAMILLE: Verdict ?

ANTOINE: À tester, si vous travaillez dans Google Workspace avec un assistant compatible. C'est la voie officielle, gratuite pour un usage normal, avec de vrais garde-fous.

## En bref

CAMILLE: Et maintenant, notre rubrique en bref. Des nouveautés réelles, mais trop modestes pour une analyse complète.

ANTOINE: Chez Google, fait vérifié : depuis le vingt-quatre novembre, les fiches de révision de Gemini Notebook intègrent automatiquement des images tirées de vos sources, un chronomètre pour simuler un examen, et des rappels d'étude sur l'application mobile. Disponible pour les comptes personnels comme professionnels. Intéressant si vous apprenez une nouvelle compétence. Pas prioritaire pour la productivité au quotidien.

CAMILLE: Chez Anthropic, fait vérifié dans les notes de version du vingt-quatre novembre : Claude peut désormais envoyer des fichiers vers vos applications connectées et en récupérer, en bêta, sur les offres Pro, Max et Ultra, et sur les offres d'équipe quand un propriétaire l'active.

ANTOINE: Et le même jour, Anthropic a annoncé que les éditeurs d'applications connectées, comme HubSpot, Atlassian ou Shopify, peuvent fournir des compétences qui apprennent à Claude à bien utiliser leur outil. En bêta publique, activé par défaut sur les offres Pro, Max et Ultra.

CAMILLE: Et enfin, fait vérifié : le récapitulatif mensuel de Claude, qui résume votre activité du mois, est sorti de la bêta le vingt-quatre novembre, y compris sur l'offre gratuite.

## Conclusion

ANTOINE: On récapitule. Les relances proactives d'AWS Quick : à surveiller, c'est une préversion d'entreprise sur demande.

CAMILLE: « Installer comme application » dans Claude, pour se fabriquer de petits outils de bureau : à tester, avec des permissions minimales.

ANTOINE: Et les serveurs M C P officiels de Google Workspace : à tester si vous êtes dans Workspace avec un assistant compatible.

CAMILLE: Trois outils aujourd'hui. On aurait pu gonfler la liste avec les nouveautés de la rubrique en bref, mais elles ne méritaient pas une analyse complète.

ANTOINE: Toutes nos sources sont dans la description de l'épisode. Demain, on refait le tour des dernières vingt-quatre heures, et on continue de suivre l'ouverture de la préversion de Quick Docs.

CAMILLE: Merci de nous avoir écoutés. À demain dans Productiv'IA !
