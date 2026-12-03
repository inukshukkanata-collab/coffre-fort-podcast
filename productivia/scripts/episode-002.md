# Productiv'IA, épisode 2 : Claude livre vos fichiers, Copilot passe aux actes

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA, l'émission qui vous fait découvrir des outils d'intelligence artificielle pour votre productivité personnelle, avec des cas pratiques à essayer le soir même.
CAMILLE: Épisode deux ! Et on garde la méthode d'hier : une fonctionnalité de Claude, dans l'abonnement Pro, une fonctionnalité de Copilot, dans l'abonnement Microsoft 365 Premium pour les particuliers, et pour chacune, des cas pratiques complets.
ANTOINE: Tout ce qu'on affirme vient des pages officielles des éditeurs. Et quand une information n'y figure pas, on vous le dit au lieu de la deviner.
CAMILLE: Aujourd'hui, les deux fonctionnalités ont un point commun. Elles s'attaquent au même petit irritant du quotidien : le dernier kilomètre.
ANTOINE: Le dernier kilomètre ?
CAMILLE: Oui. L'intelligence artificielle vous prépare un beau tableau, un beau résumé, une belle lettre. Et ensuite ? Il faut télécharger le fichier, le renommer, le déposer dans le bon dossier, l'envoyer par courriel, l'inscrire à l'agenda.
ANTOINE: Côté Claude, on découvre une nouveauté toute fraîche du vingt-quatre novembre : Claude peut maintenant envoyer des fichiers vers vos applications connectées, et aller y chercher des fichiers. En bêta.
CAMILLE: Et côté Copilot, on tient la promesse faite hier : on est allés voir Copilot Cowork pour les comptes personnels, en préversion, réservé aux abonnés Premium et Pro, et disponible pour l'instant aux États-Unis et au Canada. Copilot qui ne se contente plus de répondre, mais qui rédige vos courriels, gère votre agenda et travaille dans vos fichiers OneDrive.
ANTOINE: Deux fonctionnalités, pas plus. On préfère prendre le temps des cas pratiques. On y va.

## Claude Pro : envoyer et récupérer des fichiers dans vos applications connectées

ANTOINE: Camille, commençons par le contexte. C'est quoi, une application connectée dans Claude ?
CAMILLE: Ce sont les connecteurs. Des passerelles entre Claude et vos services en ligne, que vous activez depuis le répertoire des connecteurs de Claude. Jusqu'ici, un connecteur permettait surtout à Claude de lire ou de chercher de l'information dans un service.
ANTOINE: Et la nouveauté ?
CAMILLE: Le vingt-quatre novembre deux mille vingt-six, les notes de version d'Anthropic annoncent qu'on peut désormais envoyer des fichiers vers les applications connectées, et enregistrer des fichiers qui en viennent. L'exemple donné par le centre d'aide est parlant : Claude peut téléverser dans votre stockage infonuagique une présentation qu'il vient de créer.
ANTOINE: Donc dans les deux sens.
CAMILLE: Dans les deux sens. Envoyer : un fichier que vous avez joint, ou un fichier que Claude a fabriqué. Récupérer : vous demandez à Claude d'aller chercher un document dans un dossier de votre service connecté, et il l'enregistre dans la conversation, où vous pouvez l'ouvrir ou le télécharger.
ANTOINE: Avec n'importe quelle application ?
CAMILLE: Non, et c'est important. Il faut que l'application soit dans le répertoire officiel des connecteurs, et que son développeur ait ajouté la prise en charge des fichiers. Les connecteurs personnalisés, ceux que vous ajoutez vous-même, ne fonctionnent pas avec les transferts de fichiers. Et la page d'aide ne donne aucune liste des applications compatibles. On ne peut donc pas vous dire, sources à l'appui, lesquelles le font aujourd'hui. Il faudra regarder dans votre propre répertoire.
ANTOINE: Pour qui ?
CAMILLE: Le déploiement est progressif, en bêta, sur les offres Pro, Max et Ultra. L'offre gratuite suivra, sans date annoncée. Côté plateformes : Claude sur le web, l'application de bureau, iPhone, Android, et aussi Claude Code.
ANTOINE: Et au Canada ?
CAMILLE: La page d'aide ne mentionne aucune restriction régionale. Et le Canada figure dans la politique des régions prises en charge d'Anthropic. Mais comme c'est un déploiement progressif, il se peut que vous ne le voyiez pas encore.
ANTOINE: Le prix ?
CAMILLE: Pas de supplément annoncé : c'est inclus dans l'abonnement. La page de prix officielle affiche Pro à vingt dollars par mois en paiement mensuel, ou dix-sept dollars par mois en paiement annuel. Elle ne précise pas la devise et n'affiche aucun prix en dollars canadiens. Donc prix en dollars canadiens non vérifié au moment de l'enregistrement.
ANTOINE: Il y a des limites de taille ?
CAMILLE: Oui, et elles sont généreuses. Dans une conversation, vous pouvez envoyer jusqu'à dix fichiers à la fois, pour cinq cents mégaoctets au total, et quatre cents mégaoctets maximum par fichier. Pour récupérer, c'est jusqu'à dix fichiers à la fois, cinq cents mégaoctets chacun. Par contre, Claude envoie des fichiers, pas des dossiers. Et une application peut imposer une limite plus basse, ou n'accepter que certains types de fichiers.
ANTOINE: Et est-ce qu'il demande la permission ?
CAMILLE: C'est le point que j'aime. Claude demande toujours avant d'envoyer le premier fichier vers chaque application. Même en mode automatique, et même si l'outil du connecteur est réglé sur « toujours autoriser ». Ensuite, il peut envoyer d'autres fichiers sans demander, selon vos réglages. Pour la récupération, c'est le réglage de permission de l'outil du connecteur qui s'applique.
ANTOINE: Passons aux cas pratiques.

## Claude, cas pratique numéro un : le classeur des dépenses de la maison

ANTOINE: Premier cas. La situation : vous suivez les dépenses de la maison dans un classeur Excel rangé dans votre stockage infonuagique, dans un dossier Budget. Chaque mois, vous recevez vos factures d'électricité, d'internet et de cellulaire en P D F.
CAMILLE: Et chaque mois, la même corvée.
ANTOINE: L'avant ?
CAMILLE: L'avant : vous ouvrez chaque facture, vous recopiez la date et le montant dans le classeur, vous enregistrez, et vous espérez ne pas avoir créé une deuxième version du fichier sur votre bureau. Une vingtaine de minutes par mois.
ANTOINE: La demande exacte ?
CAMILLE: Vous joignez les trois factures du mois dans la conversation, et vous tapez : « Va chercher le fichier Dépenses maison deux mille vingt-six dans mon dossier Budget. Ajoute une ligne par facture jointe : date, fournisseur, montant taxes comprises, et le nom du fichier source. Ne modifie aucune ligne existante. Montre-moi les nouvelles lignes avant d'enregistrer, puis enregistre le classeur mis à jour sous un nouveau nom, Dépenses maison deux mille vingt-six, version de décembre, dans le même dossier. »
ANTOINE: Pourquoi un nouveau nom plutôt que d'écraser l'ancien ?
CAMILLE: Parce que la page d'aide ne dit rien sur ce qui se passe quand un fichier du même nom existe déjà. Rien sur l'écrasement. Donc par prudence, on demande un nouveau nom. Vous gardez l'ancienne version intacte tant que vous n'avez pas vérifié la nouvelle.
ANTOINE: Le résultat ?
CAMILLE: Claude récupère le classeur, ajoute les lignes, vous les montre, puis, au moment d'envoyer le fichier vers votre application de stockage pour la première fois, il vous demande votre accord. Vous vérifiez le nom du fichier et l'application de destination avant d'accepter. La page d'aide recommande justement de vérifier le fichier et l'application avant d'autoriser.
ANTOINE: La vérification ?
CAMILLE: Ouvrez le nouveau classeur dans votre stockage. Comparez les trois montants avec les factures. Vérifiez que les totaux et les formules existantes fonctionnent toujours. Et que le nombre de lignes anciennes n'a pas changé.
ANTOINE: Le piège ?
CAMILLE: Les formules et la mise en forme. Un classeur bien construit, avec des formules et des onglets, peut ressortir modifié d'une façon que vous n'aviez pas demandée. Testez d'abord sur une copie. Et bien sûr, ce classeur sert à suivre vos dépenses, ce n'est pas un conseil financier personnalisé.
ANTOINE: L'après ?
CAMILLE: Trois minutes de vérification au lieu de vingt minutes de saisie, et une seule version du fichier, au bon endroit. C'est notre estimation, pas une mesure.

## Claude, cas pratique numéro deux : la présentation qui atterrit directement au bon endroit

ANTOINE: Deuxième cas. Vous êtes bénévole dans une association de quartier, et vous devez présenter le bilan de l'année à l'assemblée générale de janvier.
ANTOINE: L'avant ?
CAMILLE: L'avant : vous faites préparer les diapositives par Claude, vous téléchargez le fichier, vous le cherchez dans vos téléchargements, vous le renommez, vous ouvrez votre stockage, vous le glissez dans le dossier partagé du comité.
ANTOINE: La demande exacte ?
CAMILLE: « À partir des notes jointes, crée une présentation de huit diapositives sur le bilan deux mille vingt-six de l'association : activités, nombre de participants, budget, projets deux mille vingt-sept. Style sobre, une idée par diapositive. Quand j'aurai validé le contenu, enregistre-la dans le dossier Comité, sous-dossier Assemblée deux mille vingt-sept, avec le nom Bilan deux mille vingt-six, brouillon. »
ANTOINE: « Quand j'aurai validé le contenu. »
CAMILLE: Exactement. On sépare la création de la livraison. Vous relisez d'abord dans la conversation, vous corrigez, et seulement ensuite vous dites : « c'est bon, envoie ».
ANTOINE: La vérification ?
CAMILLE: Ouvrez le fichier depuis le dossier de destination, pas depuis la conversation, pour vous assurer que c'est bien la version finale qui est arrivée. Et relisez les chiffres du budget : Claude met en page ce que vous lui donnez, mais il peut mal recopier un nombre.
ANTOINE: Le piège ?
CAMILLE: Le dossier partagé. Si le dossier Comité est partagé avec dix personnes, le fichier sera visible par ces dix personnes dès son arrivée. D'où le mot brouillon dans le nom. Et autre point : la page d'aide précise que supprimer la conversation dans Claude ne supprime pas le fichier dans l'application connectée. Une fois envoyé, il vit sa vie là-bas.
ANTOINE: L'après ?
CAMILLE: Une présentation créée et rangée au bon endroit, dans la même conversation, sans passer par le dossier Téléchargements.

## Claude : le pas à pas pour essayer ce soir

ANTOINE: Le pas à pas, Camille ?
CAMILLE: Un : ouvrez le répertoire des connecteurs de Claude et connectez le service où vous rangez vos documents. Deux : démarrez une nouvelle conversation. La page d'aide précise que certaines anciennes conversations ne peuvent pas envoyer ni récupérer de fichiers, donc repartez à neuf. Trois : faites un premier test sans risque. Demandez à Claude de créer un petit fichier texte avec votre liste d'épicerie, et de l'envoyer dans un dossier Test.
ANTOINE: Et là, il doit demander la permission.
CAMILLE: Oui, la première fois pour chaque application. Quatre : vérifiez que le fichier est arrivé. Cinq : faites le chemin inverse. Demandez à Claude de récupérer ce même fichier, et de vous le résumer. Si ça ne fonctionne pas, c'est soit que la bêta n'est pas encore arrivée sur votre compte, soit que ce connecteur ne gère pas encore les fichiers.
ANTOINE: Des endroits où ça ne marche pas ?
CAMILLE: Oui : pas dans les conversations en mode incognito, et pas dans les tâches planifiées. Donc pas question, pour l'instant, d'une tâche planifiée qui déposerait un rapport chaque lundi matin dans votre stockage.
ANTOINE: Et la confidentialité ?
CAMILLE: Les fichiers passent par les serveurs d'Anthropic. La page d'aide dit qu'Anthropic garde une copie temporaire chiffrée des fichiers envoyés, que certaines images et vidéos peuvent être conservées pour une vérification de sécurité, en général supprimées sous deux semaines, et que les fichiers restent liés à la conversation et suivent les règles de conservation des offres grand public.
ANTOINE: Et la sécurité ?
CAMILLE: Un avertissement très clair d'Anthropic : un fichier venant d'une application peut contenir du texte écrit pour tromper Claude. Ne connectez que des applications de confiance.
ANTOINE: Le verdict ?
CAMILLE: À tester. C'est une bêta, le déploiement est progressif, et on ne connaît pas la liste des applications compatibles. Mais l'idée est excellente, la permission demandée à chaque nouvelle application est rassurante, et ça ferme enfin la boucle entre ce que Claude produit et l'endroit où vous rangez vos affaires.

## Copilot Premium : Cowork pour les comptes personnels

ANTOINE: Passons à Copilot. Camille, hier, on avait repéré une ligne mystérieuse sur la page des limites d'utilisation de Microsoft.
CAMILLE: Oui. Sur la page qui compare les abonnements Personnel, Famille, Premium et Pro, il y a une ligne Cowork, en préversion. Non disponible pour Personnel et Famille. Utilisation limitée pour Premium. Utilisation la plus élevée pour Pro. Avec une note : actuellement disponible uniquement aux États-Unis et au Canada, et la disponibilité varie selon la plateforme et l'appareil.
ANTOINE: Bonne nouvelle pour nous, donc.
CAMILLE: Et cette fois, on a trouvé la page d'aide officielle : « Bien démarrer avec Microsoft Copilot Cowork pour les comptes personnels ».
ANTOINE: Qu'est-ce que c'est ?
CAMILLE: Cowork, c'est le mode de Copilot pour le travail qu'on délègue. Microsoft le décrit ainsi : vous définissez la tâche, et elle est exécutée de bout en bout pour vous rendre un résultat terminé. Selon la page d'aide, Cowork peut créer et modifier des documents Word, des classeurs Excel, des présentations PowerPoint et des P D F. Rédiger des courriels, y répondre, les envoyer, et gérer votre agenda. Gérer vos fichiers dans OneDrive. Faire des recherches sur plusieurs sources et compiler les résultats. Préparer des synthèses quotidiennes. Et exécuter des demandes selon un horaire, pour que les tâches récurrentes se fassent toutes seules.
ANTOINE: Il navigue aussi sur le web ?
CAMILLE: Oui. Pour les tâches dans le navigateur, Cowork interagit avec les sites comme un humain : il clique, fait défiler, tape. Vous pouvez regarder la tâche se dérouler, l'arrêter à tout moment, ou reprendre la main. Pour l'instant, c'est le navigateur local, Microsoft Edge, qui sert. Un navigateur distant est annoncé comme « bientôt disponible ».
ANTOINE: Où est-ce qu'on le trouve ?
CAMILLE: Dans le navigateur, à l'adresse de Microsoft 365 indiquée sur la page d'aide, et dans l'application de bureau Microsoft Copilot. La page parle aussi d'une application mobile Cowork. Dans l'application Copilot, il y a une icône Cowork à côté de Chat, en haut à gauche. Mais attention, Microsoft prévient que l'accueil, là où Chat et Cowork se rejoignent, est encore en déploiement. Ce que vous voyez peut différer.
ANTOINE: Depuis quand ?
CAMILLE: Et là, honnêtement, on n'a pas de date de lancement précise. Les pages d'aide sur Cowork pour les comptes personnels ont été publiées et mises à jour entre septembre et novembre deux mille vingt-six, donc dans notre fenêtre de six mois. Mais aucune annonce officielle ne donne le jour exact de l'ouverture de la préversion aux particuliers.
ANTOINE: Et l'abonnement ?
CAMILLE: La page sur les changements de l'application Copilot est claire : Cowork est une fonctionnalité Premium ou Pro, en préversion. Les abonnés Personnel ou Famille n'y ont pas accès. Au Canada, Microsoft 365 Premium coûte vingt-sept dollars canadiens par mois, ou deux cent soixante-dix dollars canadiens par an, selon la page canadienne officielle.
ANTOINE: Et combien de tâches, avec utilisation limitée ?
CAMILLE: Aucun chiffre. Microsoft dit seulement que les limites peuvent varier selon la fonction, le point d'entrée et l'état du système.
ANTOINE: Et un détail pour ceux qui utilisaient Copilot Tasks.
CAMILLE: Oui. Copilot Tasks migre vers Cowork pour les comptes personnels, dans les prochaines semaines selon Microsoft. Les tâches planifiées déplacées seront désactivées par défaut, donc il faudra les réactiver. Et Microsoft demande de se connecter à la nouvelle application Copilot avant le trente et un décembre deux mille vingt-six pour conserver vos conversations admissibles.

## Copilot, cas pratique numéro un : la synthèse du matin

ANTOINE: Premier cas. La situation : vous jonglez entre le travail, les enfants, les activités. Votre boîte Outlook personnelle déborde : infolettres, rappels de l'école, confirmations de rendez-vous.
CAMILLE: Et l'agenda familial qui n'est jamais à jour.
ANTOINE: L'avant ?
CAMILLE: L'avant : chaque matin, dix minutes à faire défiler les courriels pour repérer ce qui compte vraiment, et la découverte, à seize heures, que la sortie scolaire c'est aujourd'hui.
ANTOINE: La demande exacte ?
CAMILLE: Dans Cowork : « Chaque jour de semaine à six heures trente, prépare-moi une synthèse de mes courriels personnels reçus depuis la veille et de mon agenda de la journée. Mets en premier ce qui demande une action de ma part avant la fin de la semaine, avec la date limite. Ensuite les rendez-vous du jour. Ignore les infolettres et les promotions. Ne réponds à aucun courriel et ne modifie pas mon agenda. »
ANTOINE: Encore une fois, on borne ce qu'il ne doit pas faire.
CAMILLE: Toujours. Le résultat attendu, c'est une synthèse prête au réveil, grâce à la planification, puisque Cowork peut exécuter des demandes selon un horaire.
ANTOINE: La vérification ?
CAMILLE: Les premiers jours, comparez la synthèse avec votre boîte. Est-ce qu'un courriel important a été rangé dans les promotions ? Est-ce qu'une date limite a été mal lue ? Faites ça une semaine avant de faire confiance.
ANTOINE: Le piège ?
CAMILLE: Les instructions cachées. La page d'aide de Microsoft le dit elle-même : Copilot peut se tromper, mal interpréter des consignes, ou être trompé par des instructions malveillantes cachées. Un courriel d'hameçonnage peut contenir du texte destiné à l'intelligence artificielle. D'où l'intérêt de la consigne « ne réponds à aucun courriel ». Et autre piège : si vous aviez une tâche similaire dans Copilot Tasks, elle arrivera désactivée.
ANTOINE: L'après ?
CAMILLE: Deux minutes de lecture au lieu de dix minutes de défilement.

## Copilot, cas pratique numéro deux : organiser le souper des fêtes

ANTOINE: Deuxième cas, de saison. Vous recevez la famille pour un souper des fêtes. Il faut trouver une date, inviter tout le monde, et répartir qui apporte quoi.
ANTOINE: L'avant ?
CAMILLE: L'avant : un courriel groupé, quinze réponses dans tous les sens, deux personnes qui n'ont pas vu le message, et un tableau griffonné sur un coin de papier.
ANTOINE: La demande exacte ?
CAMILLE: « Regarde mes disponibilités dans mon agenda entre le vingt décembre et le quatre janvier, le soir et les fins de semaine. Propose-moi trois dates. Ensuite, rédige un courriel d'invitation chaleureux pour ma famille, avec ces trois dates au choix, et une question sur les allergies. Crée aussi un classeur Excel dans OneDrive avec les colonnes : invité, date préférée, allergies, plat apporté. Ne m'envoie rien avant que j'aie relu le courriel. »
ANTOINE: Et c'est là que l'approbation intervient.
CAMILLE: Oui. Selon la page d'aide, vous révisez et approuvez les actions sensibles avant qu'elles se produisent. Copilot vous demande votre accord, ou vous rend la main. Et parmi les points à surveiller de près, Microsoft cite justement les communications avec d'autres personnes. Une petite nuance, par contre : la page ne dit pas précisément quelles actions sont considérées comme sensibles. D'où notre consigne explicite.
ANTOINE: La vérification ?
CAMILLE: Relisez le courriel, et surtout la liste des destinataires. Vérifiez que les trois dates proposées sont vraiment libres dans votre agenda. Et ouvrez le classeur dans OneDrive pour voir s'il est bien là.
ANTOINE: Le piège ?
CAMILLE: Les destinataires. Si vous avez deux contacts qui s'appellent Michel, Copilot peut choisir le mauvais. Et Microsoft le rappelle noir sur blanc : vous êtes responsable des actions que Copilot effectue en votre nom. La page sur les données de Cowork ajoute : traitez les courriels générés comme des brouillons, et relisez toujours avant d'approuver un envoi ou un partage.
ANTOINE: L'après ?
CAMILLE: Une invitation envoyée et un tableau de suivi créé en dix minutes, au lieu d'une soirée de messages.

## Copilot : le pas à pas pour essayer ce soir

ANTOINE: Le pas à pas, Camille ?
CAMILLE: Un : vérifiez que vous êtes bien abonné à Microsoft 365 Premium ou Pro, sur le compte Microsoft personnel que vous utilisez. Les fonctions d'intelligence artificielle sont réservées au titulaire de l'abonnement et ne se partagent pas. Deux : ouvrez l'application de bureau Microsoft Copilot, ou la version web, et connectez-vous avec ce compte. Trois : cherchez l'icône Cowork à côté de Chat. Si vous ne la voyez pas, c'est probablement que le déploiement n'est pas encore arrivé chez vous.
ANTOINE: Et le premier test ?
CAMILLE: Quatre : commencez par une tâche sans conséquence, comme : « Crée un document Word dans OneDrive avec une liste de cadeaux de Noël en trois colonnes : personne, idée, budget. » Cinq : regardez le fichier apparaître dans OneDrive. Six : seulement ensuite, essayez une tâche liée au courriel ou à l'agenda, en précisant ce qu'il ne doit pas faire.
ANTOINE: Côté confidentialité ?
CAMILLE: Plusieurs éléments, tous tirés de la page officielle sur ce que Cowork utilise et conserve. Cowork ne peut pas accéder aux fichiers stockés sur votre appareil : il travaille avec OneDrive et les autres services infonuagiques connectés. Il ne peut pas supprimer de fichiers ni de dossiers dans OneDrive. Il accède aux informations de vos services connectés seulement au besoin, et ne les stocke pas de façon indépendante. Vos demandes et ses réponses sont conservées pour que vous puissiez revoir vos tâches. Les captures d'écran prises pendant les tâches dans le navigateur sont conservées pour une durée limitée et ne servent pas à l'entraînement.
ANTOINE: Et l'entraînement des modèles, de façon générale ?
CAMILLE: La page sur Cowork ne le dit pas explicitement. Elle indique que Microsoft utilise les données d'interaction avec Cowork pour des fins limitées, comme le dépannage, la prévention des abus et l'amélioration des performances, et que certaines interactions font l'objet d'une révision automatisée et humaine. Et Microsoft recommande de ne pas donner à Cowork accès à des données personnelles confidentielles ou sensibles.
ANTOINE: Le verdict ?
CAMILLE: À tester, pour les abonnés Premium. C'est le complément naturel de Researcher, qu'on a vu hier : Researcher cherche, Cowork agit. Mais c'est une préversion, avec une utilisation limitée et non chiffrée, une date de lancement non publiée, et une liste d'actions sensibles qui reste floue. Commencez par OneDrive et les documents, puis l'agenda, et gardez l'envoi de courriels pour plus tard, une fois la confiance établie.

## Conclusion

ANTOINE: Récapitulons. Côté Claude Pro : l'envoi et la récupération de fichiers dans vos applications connectées, en bêta depuis le vingt-quatre novembre. Claude demande la permission avant le premier envoi vers chaque application. Verdict : à tester.
CAMILLE: Côté Microsoft 365 Premium : Copilot Cowork pour les comptes personnels, en préversion, disponible aux États-Unis et au Canada. Documents, OneDrive, courriels, agenda, tâches planifiées. Verdict : à tester pour les abonnés Premium, en commençant par des tâches sans conséquence.
ANTOINE: Et le point commun aux deux, c'est une seule consigne : dites toujours à l'outil ce qu'il ne doit pas faire. Ne rien supprimer, ne rien envoyer avant relecture, ne rien modifier sans accord.
CAMILLE: Et donnez des noms de fichiers nouveaux plutôt que d'écraser les anciens. Vous remercierez votre vous du futur.
ANTOINE: Merci de nous avoir écoutés. À demain, pour une nouvelle fonctionnalité de Claude, une nouvelle fonctionnalité de Copilot, et de nouveaux cas pratiques.
CAMILLE: Bonne journée, et bons essais !
