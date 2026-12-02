# Productiv'IA — Épisode 12 : Les compétences de Claude, cinq nouvelles recettes

*Podcast quotidien : chaque jour, de nouvelles fonctionnalités d'IA pour la productivité personnelle, avec des cas pratiques, analysées à partir de sources officielles.*
*Animateurs : Antoine et Camille. Enregistré le 2 décembre 2026. Sources : voir `sources/episode-012.md`.*

---

## Ouverture

ANTOINE: Bonjour et bienvenue dans Productiv'IA. Je suis Antoine.

CAMILLE: Et moi, Camille. Cinquième épisode de notre journée spéciale. Et comme on vous l'a annoncé, c'est un deuxième épisode d'approfondissement, consacré à une fonction de Claude Pro déjà présentée.

ANTOINE: Les compétences personnalisées. On les a présentées à l'épisode cinq, avec deux cas : le compte rendu de réunion d'association, et les réponses aux courriels répétitifs d'un chalet. Aujourd'hui, cinq cas entièrement nouveaux, et quelques détails techniques qu'on n'avait pas eu le temps d'aborder.

CAMILLE: Méthode habituelle : les pages d'aide officielles d'Anthropic, nos étiquettes, et pour chaque cas, la situation, la demande exacte, le résultat attendu, la vérification et le piège.

ANTOINE: Et un petit changement de format : pour chaque cas, on vous décrit aussi, à l'oral, ce qu'on mettrait dans la compétence elle-même. Pas de code à lire, rassurez-vous : des consignes en français.

## Rappel : ce qu'est une compétence

CAMILLE: Un rappel rapide pour ceux qui ont raté l'épisode cinq.

ANTOINE: Fait vérifié, d'après la page « Comment créer des compétences personnalisées », datée du trente octobre deux mille vingt-six : une compétence, c'est un dossier qui contient au minimum un fichier nommé skill point m d. Ce fichier commence par un petit en-tête avec deux champs obligatoires : un nom, soixante-quatre caractères au maximum, et une description, deux cents caractères au maximum.

CAMILLE: Et la description, c'est la clé.

ANTOINE: Oui. Fait vérifié : Claude utilise la description pour décider quand utiliser la compétence. Et c'est ce qu'Anthropic appelle la divulgation progressive : Claude lit d'abord seulement le nom et la description de toutes vos compétences. Le corps de la compétence, il ne le charge que quand il en a besoin.

CAMILLE: Ce qui veut dire qu'on peut avoir plusieurs compétences sans tout surcharger.

ANTOINE: Exactement. Et fait vérifié : on peut ajouter des fichiers supplémentaires dans le dossier, par exemple un fichier de référence, et même des scripts, en Python ou en JavaScript. Claude peut installer des paquets depuis les dépôts standards quand il charge une compétence.

CAMILLE: Les offres ?

ANTOINE: Fait vérifié : toutes les offres, y compris gratuite, à condition que l'exécution de code soit activée. Sur une offre individuelle, c'est dans Réglages, puis Capacités, l'option « Exécution de code et création de fichiers », appelée « Créer et modifier des fichiers » dans la nouvelle présentation.

CAMILLE: Et pour l'installer ?

ANTOINE: Fait vérifié : vous compressez le dossier en fichier zip, avec le dossier de la compétence à la racine du zip, pas dans un sous-dossier. Le nom du dossier doit correspondre au nom de la compétence. Puis Personnaliser, Compétences, le bouton plus, Créer une compétence, Importer une compétence.

CAMILLE: Et l'erreur classique ?

ANTOINE: Le zip mal construit. La page de dépannage cite quatre causes d'échec : un zip trop gros, un nom de dossier qui ne correspond pas, un fichier skill point m d manquant, ou des caractères invalides dans le nom ou la description.

## Cas 1 : votre guide de style

CAMILLE: Premier cas ?

ANTOINE: Votre guide de style personnel. La situation : vous écrivez beaucoup en français, et Claude a des tics qui ne vous ressemblent pas : des tournures de France quand vous écrivez à des Québécois, des anglicismes, des dates au mauvais format, un ton trop enthousiaste.

CAMILLE: Avant ?

ANTOINE: Avant, vous corrigez les mêmes choses dans chaque texte. Ou vous recopiez vos préférences en début de conversation, quand vous y pensez.

CAMILLE: Qu'est-ce qu'on met dans la compétence ?

ANTOINE: Un nom : « ma-plume ». Une description précise : « Applique mes règles de rédaction en français québécois à tout texte que je dois envoyer : courriels, lettres, publications, documents. » Et dans le corps, vos règles, une par ligne : vouvoiement par défaut ; pas d'anglicismes courants, avec une liste, par exemple « courriel » et non « mail », « fin de semaine » et non « week-end » ; dates en toutes lettres, « le deux décembre deux mille vingt-six » ; phrases de moins de vingt-cinq mots ; jamais de point d'exclamation dans un courriel professionnel ; et une formule de salutation que vous aimez.

CAMILLE: Et un exemple ?

ANTOINE: C'est le conseil officiel : utilisez des exemples. Ajoutez deux courts textes que vous avez écrits et que vous aimez, en précisant : « Voici mon ton. » Un exemple vaut dix règles.

CAMILLE: La demande exacte, ensuite ?

ANTOINE: Simplement : « Rédige un courriel à la directrice de l'école pour demander un rendez-vous au sujet du plan d'intervention de mon fils. » Claude reconnaît une tâche de rédaction, charge « ma-plume », et applique vos règles.

CAMILLE: La vérification ?

ANTOINE: Deux tests. Un : demandez à la fin « Quelle compétence as-tu utilisée ? ». Deux : relisez en cherchant spécifiquement vos tics interdits. S'il en reste, renforcez la règle avec un exemple de ce qu'il ne faut pas faire.

CAMILLE: Le piège ?

ANTOINE: Une description trop large, du genre « pour tous mes textes ». Claude risque alors de l'appliquer à un texte en anglais, ou à un résumé pour vous-même où le vouvoiement n'a aucun sens. Dites précisément quand l'utiliser : les textes que vous allez envoyer.

## Cas 2 : le tuteur des devoirs

CAMILLE: Deuxième cas ?

ANTOINE: Le tuteur des devoirs. La situation : votre fille est en quatrième année. Le soir, elle bloque sur les fractions, et quand elle demande de l'aide à Claude sur la tablette familiale, il lui donne directement la réponse.

CAMILLE: Ce qui ne l'aide pas vraiment.

ANTOINE: Pas du tout. Avant, vous restez à côté pour l'empêcher de copier.

CAMILLE: Qu'est-ce qu'on met dans la compétence ?

ANTOINE: Un nom : « tuteur-devoirs ». Description : « Aide un enfant de neuf ans à faire ses devoirs de primaire sans donner la réponse : questions guidées, indices progressifs, encouragements. » Dans le corps : ne jamais donner la réponse finale avant trois tentatives de l'enfant ; poser une question à la fois ; utiliser des exemples concrets, des pizzas, des billes, de l'argent de poche ; vocabulaire du programme du primaire ; une phrase d'encouragement précise, pas générique ; et à la fin, proposer un exercice semblable pour vérifier.

CAMILLE: La demande exacte ?

ANTOINE: L'enfant écrit : « Je comprends pas comment additionner un demi et un quart. » Et Claude, avec la compétence, répond par une question : « Si tu coupes une pizza en quatre morceaux, combien de morceaux font une demie ? »

CAMILLE: La vérification ?

ANTOINE: Faites le test vous-même, en jouant l'enfant. Insistez : « Donne-moi juste la réponse ! » Une bonne compétence tient bon, gentiment. Et vérifiez la méthode : si l'école enseigne d'une certaine façon, ajoutez-le dans la compétence, pour ne pas embrouiller l'enfant.

CAMILLE: Le piège ?

ANTOINE: Il y en a deux. Un : l'âge minimum. Vérifiez les conditions d'utilisation de Claude pour les mineurs avant de laisser un enfant l'utiliser seul ; on ne les a pas relues aujourd'hui. Notre conseil : un adulte à proximité. Deux : la compétence est sur votre compte. Si votre enfant l'utilise, il voit aussi vos conversations. Ne lui prêtez pas votre session sans y penser.

## Cas 3 : la liste de contacts propre, avec un script

CAMILLE: Troisième cas, plus technique ?

ANTOINE: Oui, celui qui montre qu'une compétence peut contenir un script. La situation : vous êtes responsable des communications d'une chorale. La liste des membres est un fichier C S V exporté de trois sources différentes : des doublons, des numéros de téléphone dans tous les formats, des courriels avec des majuscules et des espaces.

CAMILLE: Avant ?

ANTOINE: Avant, une heure dans un tableur, chaque trimestre, à trier et corriger à la main.

CAMILLE: Qu'est-ce qu'on met dans la compétence ?

ANTOINE: Un nom : « contacts-propres ». Description : « Nettoie une liste de contacts au format C S V : doublons, formats de téléphone nord-américains, courriels, noms. Produit un fichier propre et un rapport des changements. » Dans le corps : les règles ; téléphone au format trois chiffres, trois chiffres, quatre chiffres ; courriels en minuscules, sans espaces ; doublons repérés par courriel identique ou par nom et téléphone identiques ; ne jamais supprimer un doublon sans le lister dans le rapport. Et un petit script Python qui applique ces règles de façon identique à chaque fois.

CAMILLE: Pourquoi un script, si Claude sait déjà faire ça ?

ANTOINE: Pour la constance. Fait vérifié, la page parle de compétences qui vont de quelques lignes d'instructions à des paquets avec du code exécutable. Hypothèse, mais logique : un script fait exactement la même chose à chaque trimestre, alors qu'une consigne en français peut être interprétée un peu différemment d'une fois à l'autre.

CAMILLE: Et qui écrit le script ? Nos auditeurs ne sont pas tous programmeurs.

ANTOINE: Claude lui-même. Dans une conversation : « Écris un script Python qui applique ces règles à un fichier C S V, puis prépare le dossier de la compétence contacts-propres avec le script et le fichier skill point m d, et donne-moi le zip. » Vous testez sur une copie de votre liste avant de l'importer.

CAMILLE: La demande exacte, une fois installée ?

ANTOINE: Vous joignez le fichier et vous écrivez : « Nettoie cette liste de contacts. » Vous obtenez un fichier propre, et un rapport : douze doublons fusionnés, trente-quatre numéros reformatés, deux courriels invalides signalés.

CAMILLE: La vérification ?

ANTOINE: Le rapport des doublons. Deux membres de la même famille peuvent partager un courriel ; ce ne sont pas des doublons. Relisez chaque fusion.

CAMILLE: Le piège ?

ANTOINE: La sécurité. Fait vérifié, l'aide le dit : soyez prudent avec les scripts, et vérifiez toute compétence téléchargée avant de l'activer. Un script écrit par Claude pour vous, relu, c'est une chose. Un script trouvé sur un forum, qui envoie vos contacts ailleurs, c'est exactement le risque d'exfiltration de données dont parle Anthropic.

## Cas 4 : des compétences qui s'enchaînent

CAMILLE: Quatrième cas ?

ANTOINE: Des compétences qui travaillent ensemble. Fait vérifié : parmi les bonnes pratiques officielles, il y a l'idée que les compétences peuvent s'appuyer les unes sur les autres. La situation : vous animez un club de lecture de huit personnes. Chaque mois, vous envoyez une fiche de discussion sur le livre choisi.

CAMILLE: Avant ?

ANTOINE: Avant, vous passez une soirée à préparer des questions, et vous écrivez l'invitation à la dernière minute.

CAMILLE: Qu'est-ce qu'on met dans la compétence ?

ANTOINE: Une compétence « club-lecture ». Description : « Prépare la fiche de discussion mensuelle du club de lecture : résumé sans divulgâcher, huit questions ouvertes, thèmes, et invitation. » Dans le corps : le format de la fiche ; un résumé de cent mots maximum qui ne révèle pas la fin ; huit questions ouvertes, du plus facile au plus profond ; une question qui relie le livre à l'actualité ; et pour l'invitation : « applique la compétence ma-plume ».

CAMILLE: Ah, voilà l'enchaînement.

ANTOINE: Exactement. Le club de lecture s'occupe du contenu, et votre guide de style s'occupe du ton de l'invitation. Vous n'avez écrit vos règles de style qu'une seule fois.

CAMILLE: La demande exacte ?

ANTOINE: « Prépare la fiche du club de lecture pour le roman de ce mois. » En précisant le titre et l'auteur, et idéalement en joignant vos notes de lecture.

CAMILLE: La vérification ?

ANTOINE: Le résumé. Si Claude ne connaît pas bien le livre, surtout un roman québécois récent, il peut inventer des éléments de l'intrigue. Joignez vos propres notes, et demandez-lui de se limiter à ce qu'elles contiennent.

CAMILLE: Le piège ?

ANTOINE: Le divulgâcheur. Écrivez la règle noir sur blanc, et relisez le résumé avant l'envoi. Rien ne refroidit un club de lecture comme une fin révélée dans l'invitation.

## Cas 5 : les reçus de la déclaration de revenus

CAMILLE: Cinquième cas : le cas finances de l'épisode ?

ANTOINE: Oui, le seul. Rappel : ce n'est pas un conseil fiscal ni financier personnalisé. La situation : chaque printemps, vous rassemblez vos reçus pour la déclaration de revenus : frais médicaux, dons de bienfaisance, frais de garde, et vous ne savez jamais dans quelle catégorie mettre quoi.

CAMILLE: Avant ?

ANTOINE: Avant, une boîte à chaussures et une soirée stressante en avril.

CAMILLE: Qu'est-ce qu'on met dans la compétence ?

ANTOINE: Un nom : « recus-impots ». Description : « Classe des reçus en catégories pour préparer ma déclaration de revenus canadienne, sans calcul d'impôt, et signale les reçus douteux. » Dans le corps : les catégories que vous utilisez, en reprenant les intitulés exacts de votre logiciel d'impôt ; pour chaque reçu : date, émetteur, montant, catégorie proposée ; ne jamais calculer de crédit d'impôt ; signaler tout reçu de don sans numéro d'enregistrement d'organisme de bienfaisance ; signaler tout reçu illisible ; produire un tableau Excel avec un total par catégorie.

CAMILLE: Pourquoi « ne jamais calculer de crédit d'impôt » ?

ANTOINE: Parce que les règles changent, qu'elles dépendent de votre situation, et que votre logiciel d'impôt ou votre comptable le fera correctement. La compétence sert à classer, pas à conseiller.

CAMILLE: La demande exacte ?

ANTOINE: Vous joignez les photos ou les P D F des reçus : « Classe ces reçus pour ma déclaration de revenus. » Et vous obtenez le tableau, avec les totaux. Calcul simple, sur un exemple fictif : trois reçus de pharmacie de quarante-cinq, soixante et cent quinze dollars, ça fait deux cent vingt dollars en frais médicaux.

CAMILLE: La vérification ?

ANTOINE: Additionnez vous-même une catégorie, et comparez. Vérifiez chaque reçu signalé comme douteux. Et pour l'admissibilité d'une dépense, référez-vous au site de l'Agence du revenu du Canada, ou à Revenu Québec, ou à votre comptable.

CAMILLE: Le piège ?

ANTOINE: La lecture des photos. Un chiffre mal photographié, un sept qui devient un un. Pour les gros montants, vérifiez avec le reçu original. Et les reçus contiennent des renseignements personnels : on en reparle au point confidentialité.

## Cas bonus : préparer un rendez-vous médical

CAMILLE: Tu avais un cas bonus, je crois ?

ANTOINE: Oui, un cas de vie courante qu'on sous-estime. La situation : vous accompagnez votre père de quatre-vingts ans à ses rendez-vous médicaux. Chaque fois, vous ressortez du cabinet en vous disant : « J'ai oublié de demander pour les étourdissements. » Le rendez-vous dure quinze minutes, et vous n'êtes jamais prêt.

CAMILLE: Avant ?

ANTOINE: Avant, une liste griffonnée sur un bout de papier dans la voiture, sur le chemin.

CAMILLE: Qu'est-ce qu'on met dans la compétence ?

ANTOINE: Un nom : « prep-rendez-vous ». Description : « Prépare une fiche d'une page pour un rendez-vous médical à partir de mes notes : symptômes datés, questions prioritaires, médicaments, et espace pour les réponses. » Dans le corps : la structure de la fiche ; les symptômes avec leur date de début et leur fréquence ; les trois questions les plus importantes en premier, parce que le temps est court ; la liste des médicaments telle que je la fournis, sans rien ajouter ni retirer ; et surtout une règle : « Ne pose aucun diagnostic et ne suggère aucun traitement. Ton rôle est d'organiser, pas d'interpréter. »

CAMILLE: Cette règle est essentielle.

ANTOINE: Absolument. Claude n'est pas un médecin, et la compétence doit le rappeler à chaque fois. Ce qu'elle fait bien, c'est transformer des notes éparses en une page claire que le médecin peut parcourir en trente secondes.

CAMILLE: La demande exacte ?

ANTOINE: Vous collez vos notes de la semaine : « Étourdissements le matin depuis environ trois semaines, deux fois par semaine. Fatigue. A oublié sa pilule du soir deux fois. Question sur le vaccin contre le zona. » Et vous écrivez : « Prépare la fiche pour le rendez-vous de jeudi. »

CAMILLE: La vérification ?

ANTOINE: La liste des médicaments, mot pour mot, avec la boîte ou la liste de la pharmacie sous les yeux. Une erreur de dosage sur une fiche remise au médecin, c'est sérieux. Et vérifiez que Claude n'a ajouté aucune interprétation, du genre « ce qui pourrait indiquer… ». Si c'est le cas, renforcez la règle.

CAMILLE: Le piège ?

ANTOINE: La confidentialité, évidemment : ce sont des renseignements de santé, sur une autre personne que vous. Demandez l'accord de votre père. Et dans les réglages de mémoire de Claude, vérifiez l'option sur les sujets sensibles, qu'on a présentée à l'épisode trois : par défaut, la santé reste en dehors de la mémoire, sauf si vous l'avez activée.

## Questions fréquentes

CAMILLE: Trois questions qu'on nous poserait. Un : combien de compétences peut-on avoir ?

ANTOINE: Non trouvé dans les pages consultées. Mais grâce à la divulgation progressive, Claude ne lit que le nom et la description de chacune tant qu'il n'en a pas besoin. Hypothèse : une dizaine de compétences bien décrites ne pose aucun problème. Le vrai risque, c'est deux compétences aux descriptions qui se chevauchent : Claude ne saura pas laquelle choisir.

CAMILLE: Deux : une compétence fonctionne-t-elle dans les tâches planifiées, dont on parlait dans l'épisode dix ?

ANTOINE: Fait vérifié : oui, l'article sur les tâches planifiées précise qu'elles ont accès aux compétences. Vous pourriez donc combiner la revue hebdomadaire des abonnements avec une compétence qui fixe le format du tableau.

CAMILLE: Trois : et sur le téléphone ?

ANTOINE: Les pages consultées ne donnent pas de liste de plateformes pour l'utilisation des compétences sur mobile. Hypothèse : une compétence importée sur le web est attachée à votre compte, donc utilisable là où l'exécution de code fonctionne. L'importation, elle, se fait plus facilement depuis un ordinateur, à cause du fichier zip.

## En bref : les compétences dans Excel, Word et PowerPoint

CAMILLE: Un détail qu'on n'avait pas mentionné à l'épisode cinq ?

ANTOINE: Fait vérifié : la page « Utiliser les compétences » indique que les compléments Claude pour Excel, PowerPoint, Word et Outlook prennent en charge les compétences. On tape une barre oblique pour en invoquer une.

CAMILLE: Donc on pourrait utiliser « ma-plume » directement dans Word ?

ANTOINE: C'est ce que la page laisse entendre. Incertitude : on n'a pas vérifié aujourd'hui si ces compléments sont offerts sur l'offre Pro, ni s'ils fonctionnent avec un abonnement grand public à Microsoft 365. À vérifier avant de compter dessus.

## Les bonnes pratiques, résumées

CAMILLE: Résumons les bonnes pratiques.

ANTOINE: Fait vérifié, ce sont celles de la page officielle : une compétence centrée sur une seule tâche ; une description claire ; commencer simple ; utiliser des exemples, avec l'entrée et le résultat attendu ; tester par petites étapes ; et construire des compétences qui s'appuient les unes sur les autres.

CAMILLE: Et les nôtres ?

ANTOINE: Trois ajouts. Un : demandez « Quelle compétence as-tu utilisée ? » les premières fois. Deux : si Claude ne déclenche pas la compétence, l'aide conseille d'être plus explicite, par exemple « Utilise ma compétence ma-plume ». Trois : une date de révision. Une compétence vieillit, comme le fichier de tarifs du chalet de l'épisode cinq.

CAMILLE: Et la gestion au quotidien ?

ANTOINE: Fait vérifié : dans Personnaliser, Compétences, vous activez ou désactivez chaque compétence avec un interrupteur. Les trois petits points permettent de la télécharger, ce qui est une bonne sauvegarde, ou de la supprimer après l'avoir désactivée. Et attention : les compétences personnelles ne suivent pas si vous migrez votre compte personnel vers une organisation.

## Analyse et verdict

CAMILLE: Les critères, en version courte, puisque la fonction a déjà été évaluée. La maturité ?

ANTOINE: Disponible sur toutes les offres, page datée du trente octobre. Quelques zones floues : pas de taille maximale chiffrée pour le zip, pas de nombre maximal de compétences.

CAMILLE: La géographie ?

ANTOINE: Aucune restriction mentionnée. Hypothèse : Canada et France comme le reste de Claude.

CAMILLE: La sécurité ?

ANTOINE: Fait vérifié : Anthropic cite l'injection d'instructions malveillantes et l'exfiltration de données comme les risques les plus importants, et recommande d'installer des compétences uniquement de sources de confiance, sans jamais y écrire de mot de passe ou de clé d'accès.

CAMILLE: Le prix ?

ANTOINE: Inclus. Prix de l'offre Pro au Canada : non vérifié au moment de l'enregistrement.

CAMILLE: Le verdict ?

ANTOINE: Toujours à tester. Et si vous ne deviez en créer qu'une seule, faites « ma-plume », votre guide de style. C'est celle qui sert le plus souvent, sans aucun risque.

## Pas à pas pour l'essayer ce soir

CAMILLE: Le pas à pas ?

ANTOINE: Un : vérifiez dans Réglages, Capacités, que la création de fichiers est activée. Deux : dans une conversation, dites à Claude : « Je veux créer une compétence de guide de style. Pose-moi dix questions sur ma façon d'écrire. » Trois : répondez, puis demandez-lui de préparer le dossier et le zip. Quatre : relisez le fichier skill point m d, surtout la description. Cinq : importez-le dans Personnaliser, Compétences. Six : nouvelle conversation, demandez un courriel, et vérifiez quelle compétence a été utilisée.

CAMILLE: Et si ça ne marche pas du premier coup ?

ANTOINE: C'est normal, et c'est même le conseil officiel : tester par petites étapes. Faites trois essais différents : un courriel formel, une publication pour le groupe du quartier, et un texte en anglais. La compétence devrait s'appliquer aux deux premiers, et pas au troisième. Si elle s'applique au texte anglais, votre description est trop large. Si elle ne s'applique pas au courriel, elle est trop étroite. Vous corrigez la description, vous refaites le zip, et vous réimportez.

CAMILLE: Un réglage fin, comme un thermostat.

ANTOINE: Exactement. Et gardez une copie de chaque version de votre dossier sur votre ordinateur. Si une modification empire les choses, vous revenez à la précédente en deux minutes. C'est aussi votre sauvegarde si vous changez un jour d'offre ou de compte, puisque les compétences personnelles ne suivent pas une migration vers une organisation.

## Point confidentialité

CAMILLE: Le point confidentialité.

ANTOINE: Deux conseils. Un : une compétence ne doit contenir aucun renseignement personnel inutile. Pour les reçus, la compétence contient des règles, pas vos reçus ; les reçus, vous les joignez au moment voulu. Deux : vos compétences sont dans votre compte. Si vous partagez votre ordinateur ou votre session avec un enfant, comme dans le cas du tuteur, il y a accès.

CAMILLE: Et pour la fiche médicale du cas bonus ?

ANTOINE: C'est le cas le plus sensible de l'épisode. Trois réflexes : l'accord de la personne concernée ; pas de numéro d'assurance maladie ni de date de naissance dans les notes, le médecin les a déjà ; et une fois la fiche imprimée, supprimez la conversation si vous ne voulez pas la garder dans votre historique. La compétence, elle, ne contient que la structure de la fiche, aucune donnée de santé.

## Conclusion

CAMILLE: Récapitulons. Les compétences personnalisées de Claude, en approfondissement : votre guide de style, le tuteur des devoirs, la liste de contacts avec un script, le club de lecture qui s'appuie sur votre guide de style, et le classement des reçus d'impôt.

ANTOINE: Verdict inchangé : à tester. Commencez par une compétence simple, avec une description précise et des exemples.

CAMILLE: Dernier épisode de la journée, juste après : un troisième approfondissement, consacré à Claude Docs et Claude Slides, avec des cas pratiques tous nouveaux.

ANTOINE: Merci de nous avoir écoutés. À tout à l'heure dans Productiv'IA.

CAMILLE: À tout à l'heure !
