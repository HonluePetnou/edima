# Candidats financiers — pidgin camerounais et ewondo

Document de travail issu du dépouillement des fichiers fournis. Les entrées
structurées et leurs sources se trouvent dans
[`ml/experiments/base-financiere-candidats.jsonl`](../ml/experiments/base-financiere-candidats.jsonl).
Ces formes restent des candidats à vérifier avec des locuteurs. Les formes
documentaires de confiance moyenne à graphie unique ont été versées au
glossaire applicatif avec le statut `a_valider` ; elles restent visiblement
non vérifiées. Les candidats ambigus, de confiance faible et pidgin restent
dans le fichier de recherche, car le pidgin n’est pas encore pris en charge
par le moteur de traduction de l’application.

## Pidgin camerounais

Source principale : *An Introduction to Cameroonian Pidgin*, Peace Corps,
2e édition, 1983. Pages PDF indiquées (la pagination imprimée n’a pas été
confirmée). Le manuel a été parcouru en texte intégral et les passages
pertinents ont été relevés ; l’extraction comporte du bruit OCR. La recherche
dans de Féral, *Le pidgin-english camerounais* (1980), 408 pages, sert de
recoupement contextuel, notamment pour `pe` (PDF pp. 367–368). Ce livre est une
étude linguistique, pas un dictionnaire financier.

| Forme source | Sens français provisoire | Page PDF | Note |
|---|---|---:|---|
| moni | argent | 26, 49, 74, 91 | Forme répétée dans le manuel. |
| pe | payer | 48, 55 | Dialogues de paiement et de salaire ; contexte recoupé chez de Féral. |
| boro / tros | emprunter ; prêter | 91 | Le manuel donne les deux sens selon le contexte. |
| bay | acheter | 23, 91 | Verbe général. |
| back | rendre ; rembourser | 91 | Sens de retour/remboursement dans le contexte de prêt. |
| jam moni | manquer d’argent | 49 | Exemple relevé dans le manuel ; construction à faire valider. |
| fo bank | à la banque ; en banque | 74 | Groupe de mots, probablement avec *bank* emprunté à l’anglais. |
| dye (plenti) | cher ; très cher | 12, 28, 78 | Indication de prononciation et contextes de prix. |
| chop moni | détourner/empocher de l’argent ; dépenser avec excès | 92 | Expression familière et péjorative selon le manuel ; sens à distinguer selon contexte. |

Les transcriptions ont été relues sur l’extraction texte, dont l’OCR présente
du bruit. La page imprimée, la graphie exacte et les nuances régionales restent
à vérifier sur le scan et auprès de locuteurs.

## Ewondo

Source : Z. Lolo Simon, *Ewondo Y’ana / Ayege Bifas 40 — L’Ewondo
d’aujourd’hui en 40 leçons*, lexique français-ewondo, pages imprimées 116–118
(PDF pages 60–61 de la copie fournie). Seules ces pages du lexique ont été
relues visuellement ; le scan complet de 65 pages n’a pas de couche texte et
Acrobat n’a proposé que l’anglais US dans le sélecteur OCR, sans possibilité
d’appliquer ici un profil français ; aucune couche OCR n’a donc été ajoutée au
PDF fourni.

Une leçon thématique sur l’argent (PDF p. 45, page imprimée 86) apporte aussi
un exemple en contexte : `Ngê a bëlê moni`, traduit dans le livre par « s’il
avait de l’argent ». Les pages des leçons ont été parcourues en aperçu pour
repérer ce thème ; le dialogue contient également des références à la loterie
et à des montants en francs, sans créer de candidats lexicaux supplémentaires
à partir des noms propres ou du français.

| Forme relevée | Sens français du document | Page imprimée | Note |
|---|---|---:|---|
| posi | portefeuille / monnaie | 116 | Le document associe les deux sens. |
| Mòn | monnaie / bonjour | 116 | Entrée ambiguë ; sens et ton à faire préciser. |
| Sia | argent | 118 | Traduction lexicale directe. |
| Silba | argent | 118 | Entrée distincte de `Sia` dans la source ; nuance à vérifier. |
| sinin | franc | 118 | Unité monétaire dans la liste. |
| Silfen | 50 centimes | 118 | Unité/valeur possiblement ancienne, à vérifier pour l’usage actuel. |
| Tas/Tôya ; Toya | taxe / impôt | 118 | Deux entrées proches dans la source ; statut de variante à vérifier. |
| Makid | marché | 117 | À distinguer de « marché » comme place et comme activité. |

Graphies et accents reproduits au mieux depuis le scan ; validation
linguistique nécessaire avant publication.

### Ancien lexique Pichon (1950)

Les pages lexicales visibles de l’extrait Pichon ont aussi été parcourues de
façon ciblée. Le document donne le sens français puis la forme ewondo ; ces
formes anciennes ne sont pas automatiquement équivalentes à l’usage moderne.

| Forme source | Sens français | Page imprimée | Note |
|---|---|---:|---|
| dzam | affaire | 96 | Sens français large ; sens commercial à confirmer. |
| esa | marchandise | 97 | Entrée lexicale directe. |
| ewoli | caisse / malle | 98 | Variante possible d’ewuli ; le livre donne aussi ezimbi. |
| kus | acheter | 99 | Entrée lexicale directe. |
| akuma | richesse / fortune | 93, 118 | Relevé deux fois dans le même ouvrage. |
| bisa | marchandise | 95 | À distinguer du vocabulaire moderne de commerce. |
| ewuli / ezimbi | caisse | 110 | La source propose deux formes ; sens concret à préciser. |
| ntet | cent | 104 | Numéral dans le lexique historique. |
| folan | échanger | 112 | Verbe général ; emploi pour change monétaire à confirmer. |
| mvakuma | monnaie | 115 | Traduction lexicale directe dans l’édition de 1950. |
| lugu | emprunter | 114 | Entrée abrégée ; valence incertaine. |
| yan | payer | 107, 116 | Entrée relue à deux pages du même ouvrage. |
| mɔn | paiement / salaire | 116 | Le lexique associe les deux sens. |
| man | salaire | 100 | Relevé dans le lexique Ewondo-Français. |
| suk | salaire | 118 | Entrée distincte de paiement. |
| mòni | argent | 101 | La graphie porte un ton marqué dans cette source. |
| sinin | shilling / franc | 105 | Recoupe la forme sinin du manuel moderne ; unité historique. |
| mevèk | dot à payer pour une femme | 101 | Sens spécialisé, pas un équivalent général de « payer ». |
| mfi | profit | 117 | Sens financier explicite. |
| dugan | rendre | 118 | Sens de remboursement à faire confirmer. |
| kuan | vendre | 120 | Traduction lexicale directe. |

## Duala

Le dictionnaire de Paul Helmlinger, *Dictionnaire duala-français, suivi d’un
lexique français-duala* (1972), est un scan de 688 pages sans texte exploitable
par recherche. Une lecture visuelle ciblée a cependant relevé `kapa` pour
« centime » (PDF p. 580, pagination imprimée p. 558), explicitement marqué
comme emprunt dans l’ouvrage. C’est un candidat isolé, pas un dépouillement du
dictionnaire complet. Le fichier nommé
`9782343034966.pdf` ne contient que la couverture d’un lexique duala moderne,
pas ses entrées. L’extrait Pichon fourni ne fait que 16 pages : les pages du
lexique visibles ont fait l’objet d’une lecture ciblée, mais il manque le reste
de l’ouvrage annoncé à 122 pages.

Quelques entrées directement lisibles du dictionnaire Helmlinger sont
maintenant enregistrées comme candidats : `kapa` (« centime », emprunt marqué),
`bank` (« banque », emprunt marqué), `binda` (« banquier ») et des formes pour
« payer » relevées p. 626. Les formes de paiement sont fragiles sur ce scan et
doivent être relues avant tout usage.

| Forme source | Sens relevé | Page imprimée | Note |
|---|---|---:|---|
| kapa | centime | 558 | Marqué « étranger » par le dictionnaire. |
| bank | banque | 550 | Marqué « étranger » par le dictionnaire. |
| binda | banquier | 550 | Lecture à confirmer sur une meilleure copie. |
| musibi / asúa / ngóngolo | payer ; comptant | 626 | Plusieurs formes regroupées provisoirement ; à faire relire avant distinction des sens. |
| mukwélán | revenu | 640 | Le livre le donne sous « rapport (revenu) ». |
| kasa / kusa / sangwa | recevoir | 640 | Verbe général ; contexte de transfert à valider. |
| sáwa | rembourser | 642 | Entrée lexicale directe. |
| malakako | remise de dette | 642 | Sens financier explicite dans l’entrée. |
| bówèn / musáwedi | salaire | 646 | Deux formes données ; distinction à vérifier. |
| londise songo | s’acquitter d’une dette | 648 | Expression repérée sous l’entrée « s’acquitter ». |
| mukómb’éd’a móni | trésorier | 658 | Graphie à vérifier sur le scan. |
| yòm’a pɔp | unité de valeur pour l’achat de marchandises | 614 | Notion ancienne/contextuelle ; probablement pas une unité actuelle. |

## Portée et suite

Cette livraison est une **base initiale**, pas un dictionnaire complet : 9
candidats pidgin, 30 ewondo et 12 duala sont structurés en JSONL. Les sens
incertains restent marqués avec une confiance faible et chaque ligne conserve
le fichier et la page source. Les pages de lexique Ewondo visibles ont été
dépouillées de façon ciblée ; les deux ouvrages pidgin ont été parcourus pour
repérer et recouper les passages financiers.

Pour compléter réellement le grand dictionnaire scanné, il faut obtenir un OCR
français approprié ou une version interrogeable, puis rechercher les concepts
financiers et relire les résultats à l’image. Acrobat contient un moteur OCR,
mais sa configuration visible ici est restée en anglais US ; le téléchargement
d’un moteur alternatif depuis PyPI a échoué faute de résolution DNS. Tant que les formes
ne sont pas validées par des locuteurs et que les droits de réutilisation ne
sont pas établis, conserver ces données dans le lot expérimental.

## Réutilisation et prochaines étapes

Ce relevé reste exploratoire. Vérifier les droits et conditions de
réutilisation des ouvrages avant toute redistribution de données dérivées.
Faire relire chaque entrée par des locuteurs, noter la variété, le ton et les
exemples construits indépendamment, puis seulement décider de l’intégration au
glossaire actif.
