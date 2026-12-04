# Productiv'IA, épisode 4 : vos pièces jointes, votre boîte Outlook et vos visuels, avec Claude et Copilot

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA, l'émission qui vous fait découvrir des outils d'intelligence artificielle pour votre productivité personnelle, avec des cas pratiques à essayer le soir même.
CAMILLE: Épisode quatre ! Fil conducteur du jour : le courriel, ses pièces jointes, ses fils interminables, et les documents à mettre au propre ensuite.
ANTOINE: Rappel de la méthode en deux phrases. Tout ce qu'on vous dit vient des pages officielles des éditeurs, lues avant l'enregistrement. Et quand une information n'y est pas, on vous le dit au lieu de deviner.
CAMILLE: Au programme, cinq éléments. Trois nouveautés chez Claude, dans l'abonnement Pro : Claude qui lit désormais les pièces jointes de vos courriels Gmail, Claude pour Outlook qui sort de la version bêta, et Claude Design, qui vient de s'installer directement dans Claude.
ANTOINE: Et deux astuces côté Copilot dans Microsoft 365 Premium. Des astuces, et pas des nouveautés, on insiste. On n'a pas trouvé aujourd'hui sur les pages officielles de nouveauté grand public de moins de six mois qu'on ne vous ait pas déjà présentée. Alors plutôt que d'inventer, on vous montre deux usages concrets de fonctions qui sont bien incluses dans l'offre : l'agent Analyst pour décortiquer un relevé bancaire, et Copilot dans Outlook pour rattraper un fil de courriels.
CAMILLE: On commence par les pièces jointes.

## Claude : les pièces jointes de Gmail

ANTOINE: Camille, de quoi s'agit-il exactement ?
CAMILLE: Le douze novembre deux mille vingt-six, Anthropic annonce dans ses notes de version que, grâce au connecteur Gmail, Claude peut maintenant télécharger un fichier joint à un courriel, puis le lire et travailler avec. Les notes donnent l'exemple d'un P D F ou d'un fichier Office.
ANTOINE: Pour qui ?
CAMILLE: Selon l'annonce, offres Pro, Max, Ultra, Team et Enterprise. L'offre gratuite n'est pas mentionnée. Donc c'est inclus dans Pro, sans supplément annoncé. Pour le prix de Pro, la page officielle affiche vingt dollars par mois, sans préciser la devise. Prix en dollars canadiens non vérifié au moment de l'enregistrement.
ANTOINE: Et le Canada ?
CAMILLE: L'annonce ne mentionne aucune restriction régionale, et le Canada figure dans la liste des régions prises en charge par Anthropic.
ANTOINE: Comment on l'active ?
CAMILLE: Trois étapes, d'après l'annonce. Un : connecter Gmail dans la page des connecteurs de Claude. Deux : dans la conversation, activer l'exécution de code et la création de fichiers. C'est ce réglage qui permet à Claude de manipuler le fichier téléchargé. Trois : lui poser votre question sur la pièce jointe.

## Claude, cas pratique : le dossier des reçus pour les impôts

ANTOINE: Premier cas, côté paperasse. La situation : on est en décembre, et vous savez qu'au printemps il faudra retrouver vos reçus de dons de bienfaisance et vos reçus de frais médicaux. Ils sont tous arrivés par courriel, en P D F, au fil de l'année.
CAMILLE: L'avant, je le connais par cœur. On tape « reçu » dans la recherche Gmail, on ouvre trente messages, on télécharge chaque P D F, on recopie le montant et la date dans un tableur. Une soirée entière, minimum.
ANTOINE: La demande exacte ?
CAMILLE: Je la lis : « Cherche dans mon Gmail les courriels reçus depuis le premier janvier deux mille vingt-six qui contiennent un reçu de don ou un reçu de frais médicaux en pièce jointe. Pour chaque pièce jointe, relève l'émetteur, la date, le montant et le numéro de reçu s'il y en a un. Fais-moi un tableau, puis un fichier tableur que je peux télécharger. Signale-moi chaque pièce jointe que tu n'as pas réussi à lire. »
ANTOINE: Le résultat ?
CAMILLE: Un tableau, et un fichier tableur à télécharger, avec une ligne par reçu.
ANTOINE: La vérification ?
CAMILLE: Elle est indispensable. Prenez trois lignes au hasard, ouvrez le P D F correspondant dans Gmail, et comparez le montant et la date. Et faites le total vous-même dans le tableur plutôt que de croire le total écrit dans la conversation.
ANTOINE: Le piège ?
CAMILLE: Deux pièges. Le premier : la recherche. Si un organisme écrit « confirmation de paiement » au lieu de « reçu », Claude peut le manquer. D'où la dernière phrase de la demande, qui l'oblige à lister ce qu'il n'a pas pu lire, et l'intérêt de lui demander ensuite : « Quels autres mots pourrais-je chercher ? » Le second piège, c'est que c'est un tri pour vous, pas un conseil fiscal. Ce qui est déductible ou non, c'est votre déclaration et vos règles, pas Claude qui le décide.
ANTOINE: Et l'après ?
CAMILLE: Vingt minutes au lieu d'une soirée, et un fichier que vous complétez au fil des mois.

## Claude, cas pratique : la facture contestée

ANTOINE: Deuxième cas, plus court. Votre fournisseur d'internet vous envoie une facture en P D F, et le montant vous paraît plus élevé que d'habitude.
CAMILLE: La demande : « Ouvre la pièce jointe du dernier courriel de mon fournisseur d'internet et celle du mois précédent. Compare-les ligne par ligne, dis-moi ce qui a changé, et cite-moi la ligne exacte de chaque facture. »
ANTOINE: Le résultat ?
CAMILLE: La liste des différences, avec les lignes citées. Par exemple, la fin d'un rabais promotionnel, ou des frais de location d'équipement apparus.
ANTOINE: La vérification ?
CAMILLE: Ouvrir les deux P D F et vérifier les lignes citées. C'est rapide, puisque Claude vous dit où regarder.
ANTOINE: Le piège : une facture numérisée de mauvaise qualité, que Claude lit de travers. Si un chiffre vous semble bizarre, c'est le P D F qui fait foi.

## Claude : pièces jointes, pas à pas et limites

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : dans Claude, ouvrez la page des connecteurs et connectez Gmail. Deux : ouvrez une nouvelle conversation et vérifiez que l'exécution de code et la création de fichiers sont actives. Trois : commencez petit, avec une seule demande : « Résume la pièce jointe du dernier courriel de ma banque. » Quatre : vérifiez en ouvrant vous-même la pièce jointe. Et ensuite seulement, passez au tableau des reçus.
ANTOINE: Les limites ?
CAMILLE: L'annonce ne donne ni la liste complète des types de fichiers, ni de taille maximale. Et elle précise que la fonction n'est pas disponible dans toutes les organisations, notamment quand une organisation bloque la lecture des courriels. Ça concerne surtout les comptes professionnels.
ANTOINE: Et la confidentialité ?
CAMILLE: La pièce jointe est envoyée à Claude pour être lue. L'annonce ne détaille pas de traitement spécifique : ce sont les règles générales de votre compte Claude qui s'appliquent. Pour un document très sensible, demandez-vous si c'est utile.
ANTOINE: Verdict ?
CAMILLE: À tester. C'est simple, c'est inclus dans Pro, et le gain de temps est immédiat sur la paperasse.

## Claude pour Outlook sort de la bêta

ANTOINE: Deuxième élément, toujours dans le courriel, mais côté Microsoft. Claude pour Outlook.
CAMILLE: C'est un complément qui s'installe dans Outlook et qui place Claude dans votre boîte de réception et votre agenda. Le dix-sept novembre deux mille vingt-six, Anthropic annonce qu'il sort de la bêta publique et qu'il est disponible pour toutes les offres payantes. La documentation nomme Pro, Max, Team et Enterprise.
ANTOINE: Qu'est-ce qu'il sait faire ?
CAMILLE: D'après la documentation officielle : trier vos courriels non lus entre ce qui demande votre attention, ce que Claude peut préparer, et le bruit à archiver. Rédiger des réponses dans votre style. Résumer un long fil avec une citation pour chaque affirmation. Lire les pièces jointes Word et Excel. Trouver un créneau commun et préparer une invitation.
ANTOINE: Et il envoie les courriels tout seul ?
CAMILLE: Non, et c'est le point le plus rassurant. La documentation dit que Claude n'envoie jamais de courriel ni d'invitation de lui-même. Le complément ne demande même pas la permission d'envoyer. Chaque brouillon atterrit dans la fenêtre de rédaction d'Outlook, et c'est vous qui cliquez sur Envoyer.
ANTOINE: Sur quels Outlook ?
CAMILLE: Outlook sur le web, le nouvel et l'ancien Outlook sur Windows, et Outlook sur Mac, ces deux derniers avec un abonnement Microsoft 365. Pas sur les applications Outlook pour iPhone et Android.
ANTOINE: Et maintenant, la question qui fâche.
CAMILLE: Oui. La documentation exige que la boîte aux lettres soit hébergée sur Exchange Online, par Microsoft 365. Et elle ne dit nulle part si un compte personnel, une adresse Outlook point com ou Hotmail, fonctionne. Tout le texte est écrit pour des professionnels. On n'a pas pu le vérifier, donc on ne vous promet rien.

## Claude pour Outlook, cas pratique : le fil de la rénovation

ANTOINE: Prenons un cas qui vaut pour ceux dont la boîte est compatible, par exemple un travailleur autonome avec une adresse Microsoft 365 à son nom.
CAMILLE: La situation : un fil de quarante courriels avec un entrepreneur pour la rénovation de la salle de bain. Des devis, des changements, des dates qui bougent. Et vous ne savez plus qui a promis quoi.
ANTOINE: L'avant : on relit tout, du plus ancien au plus récent, en prenant des notes. Une heure, et on rate quand même un détail.
CAMILLE: La demande exacte, avec le fil ouvert : « Qu'est-ce qui a été décidé, qu'est-ce qui reste ouvert, et qui doit quoi à qui ? Donne-moi les montants et les dates mentionnés, avec le courriel source pour chacun. »
ANTOINE: Le résultat ?
CAMILLE: Trois blocs : décisions, points ouverts, engagements. Et chaque ligne renvoie au courriel d'origine. Un clic sur la citation ouvre le message dans Outlook.
ANTOINE: La vérification ?
CAMILLE: Cliquer sur les citations des lignes qui comptent, surtout les montants et les dates de fin de chantier. C'est exactement pour ça que les citations existent.
ANTOINE: Le piège ?
CAMILLE: La documentation le dit elle-même : un courriel venant d'un expéditeur externe peut contenir des instructions cachées destinées à manipuler Claude. Par exemple, du texte invisible qui lui demande de transférer le fil. Comme Claude n'envoie rien seul, le risque est limité, mais relisez chaque brouillon et chaque liste de destinataires avant d'envoyer.
ANTOINE: Et l'après ?
CAMILLE: Cinq minutes pour une vue claire, puis une demande de suivi : « Rédige une réponse polie qui confirme la date de fin et rappelle le montant convenu. » Le brouillon arrive non envoyé, vous ajustez, vous envoyez.

## Claude pour Outlook, pas à pas, limites et verdict

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : ouvrez la fiche Claude pour Outlook dans la boutique de compléments de Microsoft et choisissez de l'obtenir. Deux : ouvrez Outlook, ouvrez n'importe quel courriel, et cliquez sur le bouton Claude dans le ruban du message. Trois : connectez-vous avec votre compte Claude. Quatre : premier essai, « Qu'est-ce qui demande mon attention ? ».
ANTOINE: La confidentialité ?
CAMILLE: Selon la documentation, le jeton d'accès à votre boîte reste dans votre navigateur et n'est jamais envoyé à Anthropic. En revanche, le contenu que Claude lit part chez Anthropic dans la demande, et les entrées et sorties sont supprimées sous trente jours, sauf exceptions prévues par la politique de confidentialité. Petite limite : les P D F joints ne sont pas encore lus directement dans le complément.
ANTOINE: Verdict ?
CAMILLE: À tester si votre boîte est sur Microsoft 365 au travail ou comme travailleur autonome. À surveiller pour les comptes personnels Outlook point com, tant que la compatibilité n'est pas confirmée.

## Claude Design arrive dans Claude

ANTOINE: Troisième élément : Claude Design.
CAMILLE: Claude Design, c'est une façon de créer du visuel en discutant avec Claude. La page d'aide parle de designs, de prototypes interactifs, de documents d'une page, et d'autres travaux visuels. Claude construit le résultat sur un canevas à côté de la conversation, et vous l'ajustez par la discussion, par des commentaires posés directement sur le visuel, ou en modifiant le canevas vous-même.
ANTOINE: Et la nouveauté ?
CAMILLE: Jusqu'ici, Claude Design vivait sur un site séparé. Le premier décembre deux mille vingt-six, Anthropic annonce qu'il a emménagé dans Claude, comme un type d'artefact, sur toutes les offres, de la gratuite à Enterprise. Le site séparé ferme le quatorze décembre : si vous y avez des projets, déplacez-les ou téléchargez-les avant cette date.
ANTOINE: Comment on commence ?
CAMILLE: Depuis une conversation, ou depuis l'onglet Artefacts, où une tuile Design apparaît sous « Créer quelque chose de nouveau ». C'est aussi possible depuis les applications iPhone et Android.
ANTOINE: Et ce qui m'intéresse pour la productivité : on peut en sortir quoi ?
CAMILLE: La page d'aide liste l'exportation en P D F, en PowerPoint, vers Google Slides, en page H T M L autonome, ou en archive compressée. Le visuel ne reste donc pas prisonnier de Claude.

## Claude Design, cas pratique : la fiche d'une page pour le projet familial

ANTOINE: Un cas concret ?
CAMILLE: La situation : vous organisez une réunion de famille pour les fêtes, avec un partage des coûts. Il faut que tout le monde comprenne le programme, qui apporte quoi, et combien chacun doit.
ANTOINE: L'avant : un long courriel que personne ne lit jusqu'au bout, et des questions en double sur le groupe de discussion.
CAMILLE: La demande exacte : « Crée un document d'une page, lisible sur téléphone, pour notre réunion de famille du vingt-six décembre. En haut, l'heure et l'adresse. Ensuite, un tableau de qui apporte quoi. Enfin, le partage des coûts : location de salle trois cents dollars, traiteur quatre cent cinquante dollars, divisés entre six ménages. Style chaleureux, couleurs d'hiver. »
ANTOINE: Le résultat ?
CAMILLE: Une fiche visuelle sur le canevas, que vous retouchez par la discussion. « Mets le montant par ménage en gros », par exemple. Puis vous l'exportez en P D F pour l'envoyer.
ANTOINE: La vérification ?
CAMILLE: Refaire le calcul. Sept cent cinquante dollars divisés par six, ça donne cent vingt-cinq dollars par ménage. Si la fiche affiche autre chose, corrigez. Et relisez l'adresse et l'heure lettre par lettre, c'est là que les erreurs coûtent cher.
ANTOINE: Le piège ?
CAMILLE: La page d'aide dit que Claude Design n'a pas encore d'historique des versions. Si vous aimez une version, exportez-la avant de demander une grosse modification. Et l'édition à plusieurs en même temps est encore basique, selon la page.
ANTOINE: L'après ?
CAMILLE: Un P D F clair d'une page, fait en dix minutes, au lieu d'un courriel touffu.

## Claude Design, pas à pas, limites et verdict

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : ouvrez Claude et allez dans l'onglet Artefacts. Deux : choisissez la tuile Design. Trois : décrivez une fiche d'une page pour quelque chose de réel dans votre semaine. Quatre : demandez deux retouches. Cinq : exportez en P D F, et ouvrez le fichier pour vérifier.
ANTOINE: Les limites ?
CAMILLE: L'utilisation de Design puise dans les mêmes limites que le reste de votre usage de Claude, selon la page d'aide. Si vous atteignez la limite, Design est indisponible jusqu'à la remise à zéro. Côté confidentialité, la page ne donne rien de spécifique à Design ; ce sont les règles générales de votre compte qui s'appliquent.
ANTOINE: Verdict ?
CAMILLE: À tester. Surtout pour l'exportation en P D F et en PowerPoint, qui en fait un vrai outil de tous les jours.

## Copilot Premium, astuce : Analyst et le relevé bancaire

ANTOINE: Passons à Copilot dans Microsoft 365 Premium, avec notre première astuce.
CAMILLE: On le répète : ce n'est pas une nouveauté. L'agent Analyst fait partie de Premium depuis le lancement de l'offre, annoncé par Microsoft le premier octobre deux mille vingt-cinq.
ANTOINE: Qu'est-ce que c'est ?
CAMILLE: Un agent d'analyse de données. Selon le centre d'aide de Microsoft, il peut calculer des statistiques, repérer des tendances et faire ressortir les valeurs aberrantes, avec des graphiques et des tableaux dans son rapport. On lui donne un fichier, typiquement un classeur Excel ou un fichier C S V.
ANTOINE: Il est bien inclus dans Premium ?
CAMILLE: Oui. La page officielle de Microsoft sur l'utilisation de l'I A dans les abonnements pour particuliers indique qu'Analyst n'est pas disponible dans Personnel ni Famille, et qu'il est inclus dans Premium avec une utilisation étendue. Le prix de Premium au Canada, selon la page canadienne de Microsoft, est de vingt-sept dollars canadiens par mois.
ANTOINE: Comment on l'ouvre ?
CAMILLE: D'après le centre d'aide : dans Microsoft Copilot, sous Accueil, choisissez Insights, puis Analyser des données. Ensuite, le bouton plus permet de joindre un fichier, depuis votre appareil ou depuis OneDrive.

## Analyst, cas pratique : où part l'argent

ANTOINE: Le cas pratique. Et il est parfait pour ceux qui ne veulent pas brancher leur banque à une application.
CAMILLE: Exactement. La situation : vous voulez comprendre vos dépenses des trois derniers mois. Mais vous refusez de donner l'accès à vos comptes à un service tiers.
ANTOINE: L'avant : on fait défiler l'historique dans l'application de la banque, on additionne de tête, et on abandonne au bout de dix minutes.
CAMILLE: La méthode : depuis le site de votre banque, vous téléchargez vous-même l'historique des transactions en C S V. Puis vous retirez les colonnes inutiles, comme le numéro de compte. Seuls la date, la description et le montant sont utiles.
ANTOINE: La demande exacte ?
CAMILLE: « Voici mes transactions des trois derniers mois. Classe chaque dépense dans une catégorie : épicerie, restaurants, transport, logement, abonnements, autres. Donne-moi le total par catégorie et par mois, un graphique de l'évolution, et liste les prélèvements qui reviennent chaque mois. Signale les transactions que tu n'as pas su classer. »
ANTOINE: Le résultat ?
CAMILLE: Un rapport avec des totaux par catégorie, un graphique, et la liste des paiements récurrents.
ANTOINE: La vérification ?
CAMILLE: Le total général de toutes les catégories doit être égal au total des dépenses de votre fichier. Faites cette somme vous-même dans Excel. Et regardez la liste des transactions non classées.
ANTOINE: Le piège ?
CAMILLE: Les virements entre vos propres comptes, ou le paiement de la carte de crédit, peuvent être comptés comme des dépenses, et gonfler les totaux. Dites-le explicitement dans la demande : « Exclus les virements entre mes comptes et les paiements de carte. » Et rappel important : c'est une analyse de vos chiffres, pas un conseil financier personnalisé.
ANTOINE: L'après ?
CAMILLE: Trois mois de dépenses clarifiés en un quart d'heure, sans connecter votre banque à quoi que ce soit.

## Analyst, pas à pas, limites et verdict

ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : téléchargez un mois de transactions en C S V depuis le site de votre banque. Deux : supprimez la colonne du numéro de compte. Trois : ouvrez Copilot, Insights, Analyser des données, et joignez le fichier. Quatre : posez la demande avec les catégories. Cinq : vérifiez le total.
ANTOINE: Les limites ?
CAMILLE: La page d'aide d'Analyst ne précise ni la taille maximale des fichiers, ni de limite de lignes, ni de section dédiée à la confidentialité. Et elle ne mentionne pas explicitement les comptes personnels, même si la page des abonnements confirme qu'Analyst fait partie de Premium. Le fichier est envoyé à Microsoft pour l'analyse : c'est pour ça qu'on retire le numéro de compte avant.
ANTOINE: Verdict ?
CAMILLE: À tester, pour les abonnés Premium. Pour les autres, ce n'est pas une raison suffisante de changer d'abonnement à elle seule.

## Copilot, astuce : rattraper un long fil dans Outlook

ANTOINE: Deuxième astuce Copilot, et elle prolonge notre fil du jour : le courriel.
CAMILLE: Selon la foire aux questions de Microsoft sur Copilot dans les abonnements Personnel, Famille et Premium, Copilot vous aide à écrire des courriels avec le bon ton et à rattraper les longs fils de discussion dans Outlook. Et la page de présentation de Copilot pour ces abonnements cite justement le résumé d'une discussion par courriel.
ANTOINE: Donc c'est une piste pour ceux dont le compte personnel ne fonctionnerait pas avec Claude pour Outlook.
CAMILLE: C'est ça, sans être un équivalent complet : la page ne parle ni de tri de la boîte, ni d'agenda.
ANTOINE: Attention, nuance sur l'offre.
CAMILLE: Oui. La foire aux questions précise que ces fonctions d'I A dans Word, Excel, PowerPoint et Outlook, pour Famille et Premium, sont réservées au titulaire de l'abonnement. Elles ne se partagent pas avec les autres membres de la famille.

## Copilot dans Outlook, cas pratique : le comité de parents

ANTOINE: Le cas pratique.
CAMILLE: La situation : vous revenez de trois jours sans écran, et le fil du comité de parents de l'école compte vingt-cinq réponses. Quelque part là-dedans, quelqu'un vous a peut-être demandé quelque chose.
ANTOINE: L'avant : on fait défiler en diagonale et on espère ne rien rater.
CAMILLE: La demande, avec le fil ouvert dans Outlook : « Résume ce fil. Qu'est-ce qui a été décidé, est-ce que quelqu'un m'a posé une question ou confié une tâche, et y a-t-il une date limite ? »
ANTOINE: Le résultat ?
CAMILLE: Un résumé en quelques points. Ensuite, deuxième demande : « Rédige une réponse courte et chaleureuse qui confirme que je m'occupe des collations du quinze, et demande à quelle heure arriver. »
ANTOINE: La vérification ?
CAMILLE: Retrouvez dans le fil le message où l'on vous mentionne. Si le résumé dit qu'on vous a confié une tâche, il doit y avoir un courriel qui le dit vraiment.
ANTOINE: Le piège ?
CAMILLE: Un résumé peut aplatir une nuance. « On pourrait peut-être » devient « il a été décidé ». Pour une date ou un montant, remontez toujours au message d'origine. Et la page de Microsoft ne dit pas quelles langues sont prises en charge : essayez en français, et vérifiez la qualité.
ANTOINE: L'après ?
CAMILLE: Deux minutes au lieu de quinze, et une réponse envoyée avant le souper.
ANTOINE: Le pas à pas pour ce soir ?
CAMILLE: Un : ouvrez Outlook avec le compte lié à votre abonnement Premium. Deux : ouvrez le plus long fil de votre boîte. Trois : cherchez le bouton Copilot et demandez un résumé. Quatre : comparez avec le dernier message du fil.
ANTOINE: Les limites ?
CAMILLE: La page consultée ne détaille ni les versions d'Outlook concernées, ni le traitement spécifique des courriels. L'utilisation compte dans les limites d'I A de votre abonnement.
ANTOINE: Verdict ?
CAMILLE: À tester, pour les abonnés Personnel, Famille ou Premium titulaires de l'abonnement.

## Conclusion

ANTOINE: On récapitule les verdicts du jour.
CAMILLE: Claude lit les pièces jointes de Gmail, depuis le douze novembre, inclus dans Pro : à tester.
ANTOINE: Claude pour Outlook, sorti de la bêta le dix-sept novembre, inclus dans Pro : à tester si votre boîte est sur Microsoft 365, à surveiller pour les comptes personnels, dont la compatibilité n'est pas confirmée.
CAMILLE: Claude Design, installé dans Claude le premier décembre, sur toutes les offres : à tester, pour ses exportations en P D F et en PowerPoint. Et si vous avez des projets sur l'ancien site, agissez avant le quatorze décembre.
ANTOINE: Côté Copilot dans Microsoft 365 Premium, deux astuces. Analyst pour décortiquer un relevé bancaire téléchargé à la main, sans connecter votre banque : à tester. Et Copilot dans Outlook pour rattraper un long fil : à tester.
ANTOINE: Merci de nous avoir écoutés. Les sources officielles de chaque élément sont dans la description de l'épisode.
CAMILLE: À demain dans Productiv'IA !
