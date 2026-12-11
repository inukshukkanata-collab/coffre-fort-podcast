# Productiv'IA, épisode 1 : déléguer pour de vrai, avec Claude, Copilot et Gemini

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA, l'émission qui vous fait découvrir chaque matin des outils d'intelligence artificielle pour votre productivité personnelle, avec des cas pratiques à essayer le soir même.
CAMILLE: Et c'est un nouveau départ : épisode un, avec une formule revue. Jusqu'à cinq nouveautés ou fonctionnalités par jour, sorties dans les six derniers mois, et pour chacune, au moins un cas pratique complet.
ANTOINE: La méthode, en deux phrases. Tout ce qu'on vous dit vient des pages officielles des éditeurs, lues avant l'enregistrement, avec la date de lancement. Et quand une information n'y est pas, un prix au Canada par exemple, on vous le dit au lieu de deviner.
CAMILLE: Les priorités aussi sont claires. D'abord Claude, dans l'abonnement Pro, et Copilot, dans Microsoft 365 Premium, l'offre grand public. Les autres, Gemini, ChatGPT, Perplexity, Kimi ou DeepSeek, seulement quand leur nouveauté n'a pas d'équivalent chez ces deux-là, ou qu'elle fait mieux.
ANTOINE: Le fil conducteur d'aujourd'hui : déléguer. Passer de l'assistant qui répond à l'assistant qui fait le travail.
CAMILLE: Au programme, cinq éléments. Chez Claude : Cowork, qui s'est installé dans chaque conversation avec ses tâches planifiées, puis la lecture des pièces jointes de Gmail. Chez Microsoft : Cowork pour les comptes personnels, en préversion, puis une astuce avec l'agent Researcher. Et chez Google : les tâches de Gemini, devenues gratuites au Canada.
ANTOINE: Pour chaque cas, vous aurez la situation, la demande exacte, le résultat, la vérification, le piège et l'avant-après. On y va.

## Claude Pro : Cowork dans chaque conversation

ANTOINE: Camille, Cowork, c'est quoi ?
CAMILLE: C'est la partie de Claude qui exécute un travail complet, pas seulement une réponse dans une bulle. Lire un dossier de fichiers, produire un tableur, renommer des documents, faire une recherche et livrer un fichier fini.
ANTOINE: Et qu'est-ce qui a changé ?
CAMILLE: Le seize septembre deux mille vingt-six, Anthropic a annoncé dans ses notes de version que Cowork et la discussion ne font plus qu'un. Avant, il fallait choisir un mode. Maintenant, vous demandez ce dont vous avez besoin, et Claude décide lui-même quel outil utiliser.
ANTOINE: Pour qui, et où ?
CAMILLE: Offres Pro, Max et Ultra, sur le web, l'application de bureau et le mobile, avec un déploiement progressif. Deux personnes avec le même abonnement peuvent donc ne pas le voir le même jour. Depuis le six octobre, les nouvelles tâches tournent dans le nuage : une tâche longue continue même si vous fermez votre portable. Par contre, dès qu'elle a besoin de vos fichiers locaux, l'application Claude Desktop doit être ouverte.
ANTOINE: Le Canada et le prix ?
CAMILLE: Le Canada figure dans la politique des régions prises en charge par Anthropic, qui couvre explicitement Cowork. Pour le prix, la page officielle affiche Pro à vingt dollars par mois, ou dix-sept dollars par mois en paiement annuel, sans préciser la devise. Prix en dollars canadiens non vérifié au moment de l'enregistrement.
ANTOINE: Et les tâches planifiées ?
CAMILLE: C'est le morceau qui nous intéresse aujourd'hui. Le centre d'aide explique qu'on peut demander à Claude de refaire une tâche selon un horaire : chaque jour, chaque semaine. Le résultat vous attend quand vous revenez.

## Claude, cas pratique : le tableau des échéances de la maison

ANTOINE: Le cas pratique. La situation ?
CAMILLE: Vous avez un dossier « Maison » sur votre ordinateur, avec en vrac les polices d'assurance auto et habitation, le contrat d'internet, l'abonnement au cellulaire, la garantie de la thermopompe. Chacun a une date de renouvellement, et chaque année, l'une d'elles vous surprend avec une hausse de prix.
ANTOINE: L'avant, donc : on découvre le renouvellement quand le prélèvement passe.
CAMILLE: Exactement. La demande exacte, maintenant. Je la lis : « Lis les documents du dossier Maison, sans rien modifier ni déplacer. Pour chaque contrat, relève le fournisseur, la nature du contrat, le montant, la date de renouvellement ou de fin, et le délai de préavis s'il est écrit. Fais-moi un classeur Excel trié par date. Ajoute une colonne Source avec le nom du fichier et la page. Si une information est absente ou illisible, écris "non trouvé" plutôt que de l'estimer. »
ANTOINE: Pourquoi la colonne Source ?
CAMILLE: Parce que c'est elle qui rend la vérification rapide. Le résultat, c'est un classeur avec une ligne par contrat, et pour chaque date, l'endroit exact où Claude l'a lue.
ANTOINE: La vérification ?
CAMILLE: Ouvrez trois contrats au hasard, allez à la page indiquée, et comparez la date et le montant. Et regardez la liste des « non trouvé » : c'est souvent là qu'il y a un contrat à renouvellement automatique sans date claire.
ANTOINE: Et c'est là qu'arrive la tâche planifiée ?
CAMILLE: Oui. Deuxième demande, une fois le classeur validé : « Chaque premier lundi du mois, relis ce classeur et dis-moi quels contrats arrivent à échéance dans les soixante prochains jours, avec le délai de préavis. » Vous recevez un rappel mensuel, sans application de plus.
ANTOINE: Le piège ?
CAMILLE: Le premier, c'est de lui donner accès à tout votre disque. Donnez-lui le dossier Maison, et seulement lui. Le second, c'est de croire qu'un montant lu dans une police est le montant de l'année prochaine. Claude lit ce qui est écrit, il ne connaît pas votre prochaine facture.
ANTOINE: L'après ?
CAMILLE: Un tableau fait en un quart d'heure de vérification, et plus jamais de renouvellement découvert sur le relevé bancaire.

## Claude, deuxième cas, plus court : renommer les relevés téléchargés

ANTOINE: Un deuxième cas, plus rapide, toujours avec Cowork.
CAMILLE: La situation : votre dossier Téléchargements contient quarante relevés en P D F, nommés « document », « document un », « releve final ». Impossible de retrouver celui de mars.
ANTOINE: La demande exacte ?
CAMILLE: « Dans le dossier Relevés que je t'ai donné, ouvre chaque P D F, repère l'institution et le mois du relevé, et propose-moi un nouveau nom de la forme année, tiret, mois, tiret, institution. Montre-moi d'abord la liste des changements sous forme de tableau, ancien nom et nouveau nom, et attends mon accord avant de renommer quoi que ce soit. »
ANTOINE: Le résultat, puis la vérification ?
CAMILLE: Un tableau de propositions. Vous le parcourez, vous corrigez deux ou trois lignes, puis vous donnez votre accord. Vérifiez surtout les relevés à cheval sur deux mois : la date d'émission n'est pas toujours le mois couvert.
ANTOINE: Le piège ?
CAMILLE: Laisser Claude renommer directement des centaines de fichiers sans liste préalable. Gardez toujours l'étape « montre-moi d'abord ». Et travaillez sur une copie du dossier la première fois.
ANTOINE: L'avant-après ?
CAMILLE: Une heure de renommage à la main, contre cinq minutes de relecture d'un tableau.

## Claude Cowork : pas à pas, confidentialité et verdict

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : mettez à jour Claude Desktop. Deux : créez un dossier d'essai avec des copies de cinq documents sans rien de sensible. Trois : ouvrez une conversation, donnez accès à ce dossier seulement, et choisissez l'approbation manuelle pour cette première fois. Quatre : demandez le tableau, en précisant de ne rien modifier. Cinq : si le résultat est bon, demandez à Claude d'en faire une tâche planifiée.
ANTOINE: La confidentialité, en bref ?
CAMILLE: Selon le centre d'aide, vos dossiers restent sur votre ordinateur, et une tâche dans le nuage ne récupère qu'une copie du fichier dont elle a besoin. C'est une déclaration de l'éditeur. L'utilisation de vos conversations pour améliorer les modèles dépend d'un réglage que vous pouvez désactiver. Et tout compte dans les limites d'utilisation de votre offre, que vous suivez dans les réglages.
ANTOINE: Verdict ?
CAMILLE: À tester. C'est la fonction qui transforme le plus l'abonnement Pro, à condition d'un dossier dédié et d'une vérification systématique.

## Copilot dans Microsoft 365 Premium : Cowork pour les comptes personnels

ANTOINE: Passons chez Microsoft, avec un nom qui va prêter à confusion : Microsoft a aussi son Cowork.
CAMILLE: Oui, Microsoft Copilot Cowork pour les comptes personnels, en préversion. Microsoft le décrit ainsi : vous définissez la tâche, et elle est exécutée de bout en bout. D'après la page d'aide, il peut créer et modifier des documents Word, des classeurs Excel, des présentations PowerPoint et des P D F, rédiger et envoyer des courriels, gérer votre agenda, gérer vos fichiers dans OneDrive, préparer des synthèses quotidiennes et exécuter des demandes selon un horaire. Il peut aussi faire des tâches dans le navigateur Edge, en cliquant comme un humain.
ANTOINE: Depuis quand ?
CAMILLE: Et là, honnêtement, il n'y a pas de date de lancement officielle précise. Les pages d'aide pour les comptes personnels ont été publiées et mises à jour entre septembre et novembre deux mille vingt-six. On est donc dans notre fenêtre de six mois, mais sans jour exact.
ANTOINE: Pour quel abonnement ?
CAMILLE: La page de Microsoft sur les changements de l'application Copilot le dit : Cowork est une fonction Premium ou Pro, en préversion. Les abonnés Personnel et Famille n'y ont pas accès. Et la page sur les limites d'utilisation précise : utilisation limitée pour Premium, actuellement disponible uniquement aux États-Unis et au Canada.
ANTOINE: Bonne nouvelle pour nous. Et le prix ?
CAMILLE: Là, on a un prix canadien officiel : Microsoft 365 Premium coûte vingt-sept dollars canadiens par mois, ou deux cent soixante-dix dollars canadiens par an. Et les fonctions d'intelligence artificielle sont réservées au titulaire de l'abonnement : elles ne se partagent pas avec la famille.
ANTOINE: Et pour ceux qui utilisaient Copilot Tasks ?
CAMILLE: Microsoft indique que Copilot Tasks migre vers Cowork pour les comptes personnels. Les tâches planifiées déplacées seront désactivées par défaut : il faudra les réactiver vous-même. Et Microsoft demande de se connecter à la nouvelle application Copilot avant le trente et un décembre deux mille vingt-six pour conserver vos conversations admissibles. C'est une date à noter.

## Copilot, cas pratique : le briefing du dimanche soir

ANTOINE: Le cas pratique. La situation ?
CAMILLE: Dimanche soir. Vous voulez savoir à quoi ressemble votre semaine avant qu'elle commence : les rendez-vous, les courriels restés sans réponse, ce qu'il faut préparer. Aujourd'hui, ça veut dire ouvrir l'agenda, puis la boîte de réception, puis faire une liste sur un bout de papier.
ANTOINE: La demande exacte ?
CAMILLE: « Chaque dimanche à dix-neuf heures, prépare dans OneDrive un document Word intitulé Semaine, suivi de la date. Mets-y mes rendez-vous de la semaine qui vient, jour par jour, puis la liste des courriels des sept derniers jours qui attendent une réponse de ma part, avec l'expéditeur et ce qui est demandé. Termine par trois choses à préparer avant lundi. N'envoie aucun courriel et ne modifie aucun rendez-vous. »
ANTOINE: Le résultat ?
CAMILLE: Un document qui apparaît chaque dimanche dans OneDrive. Vous le lisez en cinq minutes, sur l'ordinateur ou le téléphone.
ANTOINE: La vérification ?
CAMILLE: Les premières semaines, comparez avec votre agenda : un rendez-vous manquant, c'est souvent un agenda partagé auquel Cowork n'a pas accès. Et pour les courriels « en attente de réponse », ouvrez-en deux ou trois : c'est un jugement, pas un fait.
ANTOINE: Le piège ?
CAMILLE: La dernière phrase de la demande. Cowork sait envoyer des courriels et toucher à l'agenda. Pour une synthèse, vous voulez de la lecture seule, alors dites-le explicitement. Et c'est une préversion avec une utilisation limitée, non chiffrée par Microsoft : une tâche hebdomadaire est un bon usage, dix tâches par jour, peut-être pas.
ANTOINE: L'avant-après ?
CAMILLE: Avant, un quart d'heure de navigation entre trois applications. Après, cinq minutes de lecture d'un document déjà prêt.

## Copilot Cowork : pas à pas, confidentialité et verdict

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : vérifiez que votre compte Microsoft personnel porte bien l'abonnement Premium. Deux : ouvrez l'application de bureau Microsoft Copilot ou la version web, et cherchez l'icône Cowork à côté de Chat. Si elle n'y est pas, le déploiement n'est probablement pas arrivé chez vous. Trois : commencez par une tâche sans conséquence, un document Word dans OneDrive. Quatre : seulement ensuite, programmez le briefing du dimanche.
ANTOINE: Côté confidentialité ?
CAMILLE: Selon la page officielle, Cowork n'accède pas aux fichiers stockés sur votre appareil, il travaille avec OneDrive et les services connectés. Il ne peut pas supprimer de fichiers dans OneDrive. Vos demandes sont conservées pour que vous puissiez revoir vos tâches, et certaines interactions sont révisées de façon automatisée et humaine. Microsoft recommande d'ailleurs de ne pas lui confier de données confidentielles ou sensibles.
ANTOINE: Verdict ?
CAMILLE: À tester, pour les abonnés Premium. Commencez par les documents, puis l'agenda, et gardez l'envoi de courriels pour plus tard.

## Claude Pro : les pièces jointes de Gmail

ANTOINE: Retour chez Claude, avec une nouveauté plus discrète, mais très pratique.
CAMILLE: Le douze novembre deux mille vingt-six, Anthropic annonce que grâce au connecteur Gmail, Claude peut maintenant télécharger un fichier joint à un courriel, un P D F ou un fichier Office par exemple, puis le lire et travailler avec.
ANTOINE: Pour qui ?
CAMILLE: Offres Pro, Max, Ultra, Team et Enterprise, selon l'annonce. L'offre gratuite n'est pas mentionnée. Aucune restriction régionale n'est indiquée. Pour l'activer : connecter Gmail dans la page des connecteurs, puis activer l'exécution de code et la création de fichiers dans la conversation.

## Claude, cas pratique : retrouver une garantie au moment où l'appareil tombe en panne

ANTOINE: La situation ?
CAMILLE: Votre lave-vaisselle s'arrête. Vous vous souvenez vaguement d'une garantie prolongée achetée en ligne, il y a deux ans, avec une facture reçue par courriel. Mais quel magasin, quelle date, quelle durée ?
ANTOINE: L'avant, c'est vingt minutes de recherches dans Gmail.
CAMILLE: Et souvent, on abandonne. La demande exacte : « Cherche dans mon Gmail les courriels des trois dernières années qui parlent d'un lave-vaisselle, d'une facture d'électroménager ou d'une garantie prolongée. Ouvre les pièces jointes. Dis-moi la date d'achat, le vendeur, le modèle, la durée de la garantie et ce qu'elle couvre, en citant le passage exact de la pièce jointe. Indique aussi les courriels que tu n'as pas pu lire. »
ANTOINE: Le résultat ?
CAMILLE: Une réponse qui cite le document : par exemple, la facture et la page des conditions de la garantie, avec la date de fin. Et la liste de ce qui n'a pas pu être lu.
ANTOINE: La vérification ?
CAMILLE: Ouvrez vous-même la pièce jointe citée et relisez le passage, surtout la durée et les exclusions. C'est ce document-là que vous présenterez au vendeur, pas la réponse de Claude.
ANTOINE: Le piège ?
CAMILLE: La recherche par mots-clés. Si la facture parle d'un « appareil encastrable » sans jamais écrire lave-vaisselle, elle peut passer sous le radar. Demandez ensuite : « Quels autres mots devrais-je chercher ? » Autre piège : une facture numérisée de mauvaise qualité peut être mal lue.
ANTOINE: L'avant-après ?
CAMILLE: Vingt minutes de recherche, ou un abandon, contre deux minutes et une citation exacte à montrer au service après-vente.
ANTOINE: Un deuxième usage rapide ?
CAMILLE: Les factures d'électricité. Demande : « Ouvre les factures d'électricité reçues en pièce jointe depuis janvier, et fais-moi un tableau mois par mois de la consommation en kilowattheures et du montant total. Signale le mois le plus élevé et cite la facture. » Vérification : faites vous-même le total dans le tableur plutôt que de croire le total écrit dans la conversation. Piège : une facture qui couvre deux mois peut fausser la comparaison. Après : un portrait de l'année en trois minutes, au lieu de douze P D F à ouvrir.
ANTOINE: Pas à pas et verdict ?
CAMILLE: Ce soir : connectez Gmail, puis posez une question simple sur la pièce jointe du dernier courriel de votre banque, et vérifiez en l'ouvrant vous-même. Limites : l'annonce ne donne ni la liste complète des types de fichiers ni de taille maximale. Et la pièce jointe est envoyée à Claude pour être lue, avec les règles générales de votre compte. Verdict : à tester.

## Copilot Premium, astuce : Researcher pour préparer une décision

ANTOINE: Quatrième élément, et on le dit franchement : ce n'est pas une nouveauté, c'est une astuce. On n'a pas trouvé d'autre nouveauté grand public de Copilot de moins de six mois sur les pages officielles. Alors plutôt que de remplir, on vous montre une fonction bien incluse dans Premium.
CAMILLE: Researcher, l'agent de recherche de l'application Copilot. Microsoft le décrit comme un assistant pour les recherches complexes, en plusieurs étapes, qui livre un rapport structuré avec ses sources citées. Il est arrivé chez les particuliers avec le lancement de Premium, le premier octobre deux mille vingt-cinq. Il est réservé à Premium et Pro : non disponible pour Personnel et Famille, selon la page des limites.
ANTOINE: Le cas pratique ?
CAMILLE: La situation : vous déménagez le mois prochain, d'une province à l'autre. Il y a la carte d'assurance maladie, le permis de conduire, l'immatriculation, le changement d'adresse auprès des impôts. Vous ne savez pas dans quel ordre, ni avec quels délais.
ANTOINE: La demande exacte ?
CAMILLE: « Je déménage de l'Ontario vers le Québec le quinze janvier. Fais-moi un rapport sur les démarches à faire : assurance maladie, permis de conduire, immatriculation du véhicule, changement d'adresse auprès des gouvernements fédéral et provincial. Pour chaque démarche, donne le délai à respecter, l'organisme responsable et le lien vers sa page officielle. Privilégie les sites gouvernementaux. Indique la date de chaque information, et signale ce que tu n'as pas trouvé. »
ANTOINE: Le résultat ?
CAMILLE: Un rapport structuré, avec des citations vers les pages des organismes. Researcher peut d'abord vous poser des questions de clarification : répondez-y, c'est ce qui rend le rapport utile.
ANTOINE: La vérification ?
CAMILLE: Ouvrez chaque lien vers un site gouvernemental et vérifiez le délai sur la page officielle elle-même. Les délais, c'est exactement le genre de chiffre qu'un rapport peut résumer de travers.
ANTOINE: Le piège ?
CAMILLE: Prendre le rapport pour une liste complète. Ce que Researcher n'a pas trouvé, il peut l'oublier sans le dire, d'où la dernière phrase de la demande. Et aucune langue n'est garantie sur la page d'aide : testez en français.
ANTOINE: L'avant-après ?
CAMILLE: Une soirée et une dizaine d'onglets, contre un rapport sourcé à vérifier en une demi-heure.
ANTOINE: Pas à pas ?
CAMILLE: Dans l'application Copilot, sous Accueil, sélectionnez le plus, puis Insights, puis Research a topic, c'est le libellé anglais de la page d'aide. Si vous ne le voyez pas, passez par Agents. Microsoft ne donne pas de nombre de recherches par mois, seulement une utilisation étendue pour Premium. Verdict : à tester, pour les abonnés Premium.
ANTOINE: Et si on est abonné Personnel, ça vaut le coup de monter en gamme ?
CAMILLE: Faites le calcul avant. Sur la page canadienne officielle, Personnel coûte cent quinze dollars canadiens par an, et Premium deux cent soixante-dix. La différence, c'est cent cinquante-cinq dollars par an. Researcher seul ne la justifie pas forcément. Researcher plus Cowork, pour quelqu'un qui délègue beaucoup, c'est une autre discussion. Et une offre de mise à niveau existe pour la première année, réservée aux abonnés actuels : vérifiez les conditions sur la page officielle.

## Gemini : les tâches en arrière-plan, gratuites au Canada

ANTOINE: Dernier élément, chez Google. Pourquoi Gemini, alors que Claude et Copilot ont déjà des tâches planifiées ?
CAMILLE: Parce que notre règle permet d'inclure un autre outil quand il fait mieux, et ici, l'argument, c'est le prix. Selon les notes de version de Google, depuis le dix-sept novembre deux mille vingt-six, les tâches dans Gemini sont gratuites, notamment au Canada. Les tâches planifiées de Claude demandent une offre payante, et Cowork chez Microsoft demande Premium. Et si votre vie est dans Gmail et Google Agenda, Gemini y travaille directement.
ANTOINE: Concrètement ?
CAMILLE: Des tâches qui travaillent en arrière-plan, sur des projets en plusieurs étapes ou des routines récurrentes, avec vos applications Google connectées : Gmail, Agenda, Drive, Keep, Google Tasks, entre autres. Il faut dix-huit ans ou plus, un compte Google personnel et l'historique activé. Google la présente comme une fonction expérimentale.
ANTOINE: Les limites de la version gratuite ?
CAMILLE: Sans abonnement, une tâche planifiée tourne au plus une fois par jour, dans une plage générale : nuit, jour ou soir. Maximum dix planifications actives. Pour une heure précise, il faut Google AI Pro, dont le prix au Canada n'a pas été vérifié au moment de l'enregistrement.

## Gemini, cas pratique : le résumé des courriels de l'école

ANTOINE: Le cas pratique ?
CAMILLE: La situation : l'école des enfants, le service de garde et le club de soccer envoient chacun plusieurs courriels par semaine. Les sorties, les journées pédagogiques, les formulaires à signer. Il y en a toujours un qui passe à la trappe.
ANTOINE: La demande exacte ?
CAMILLE: « Chaque soir, lis les courriels reçus dans la journée de l'école, du service de garde et du club de soccer. Fais-moi un résumé avec les dates à retenir, les formulaires à remplir et l'argent à prévoir. Ajoute chaque date importante à ma liste Google Tasks intitulée Famille. N'envoie aucune réponse. »
ANTOINE: Le résultat ?
CAMILLE: Un résumé chaque soir, et des tâches datées dans Google Tasks.
ANTOINE: La vérification ?
CAMILLE: La première semaine, relisez les courriels originaux en parallèle. Vérifiez surtout les dates : un « vendredi prochain » mal interprété, et la sortie est notée la mauvaise semaine.
ANTOINE: Le piège ?
CAMILLE: Le centre d'aide le précise : Gemini demande votre accord avant d'envoyer des communications ou de supprimer des données, mais il peut faire des actions en lot sur vos tâches privées de Google Tasks sans confirmation. Utilisez une liste dédiée. Et les pages lues ne disent rien sur la prise en charge du français par les tâches : testez.
ANTOINE: L'avant-après ?
CAMILLE: Avant, un formulaire oublié une fois par mois. Après, une liste à jour, pour le prix de zéro dollar.
ANTOINE: Pas à pas et verdict ?
CAMILLE: Connectez-vous à Gemini avec un compte personnel, vérifiez que l'historique est activé, cliquez sur Task sous la zone de texte, et testez avec Run now dans la page Scheduled. Côté confidentialité, ne mettez jamais d'identifiants ni d'informations de paiement dans une tâche. Verdict : à tester, surtout si vous êtes dans Gmail sans abonnement. Si vous êtes déjà abonné à Claude Pro ou Premium, l'intérêt est moindre.

## Conclusion

ANTOINE: On récapitule les verdicts du jour.
CAMILLE: Claude Pro, Cowork dans chaque conversation avec ses tâches planifiées : à tester, avec un dossier dédié. Claude Pro, la lecture des pièces jointes de Gmail : à tester. Copilot Cowork pour les comptes personnels, en préversion dans Premium : à tester, en commençant par les documents. Researcher, en astuce pour Premium : à tester. Et les tâches de Gemini, gratuites au Canada : à tester si vous vivez dans Gmail.
ANTOINE: Et le fil rouge : déléguer, oui, mais en lecture seule d'abord, et avec une demande qui dit ce que l'outil ne doit pas faire.
ANTOINE: Et si vous ne deviez en garder qu'un ?
CAMILLE: Si vous êtes abonné Claude Pro, le tableau des échéances avec la tâche planifiée : c'est le meilleur rapport entre l'effort et le gain. Si vous êtes abonné Premium, le briefing du dimanche. Et si vous ne payez rien, les tâches de Gemini.
CAMILLE: Votre devoir pour ce soir : choisissez un seul de ces cas, le plus proche de votre vie, et essayez-le sur des copies, sans rien de sensible.
ANTOINE: Toutes les sources officielles sont dans la description de l'épisode. Demain, épisode deux, on parle courriel et fichiers : Outlook, iCloud et les classeurs qui se rangent tout seuls.
CAMILLE: Merci de nous avoir écoutés, et à demain sur Productiv'IA.
