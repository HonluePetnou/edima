# Inventaire des PDF linguistiques reçus

Inventaire initial des fichiers présents dans le dossier Downloads de l'équipe, examinés le 14 novembre 2026 dans le cadre du dictionnaire Ewondo / Duala / pidgin camerounais.

| Fichier | Identification / contenu observé | Utilité pour Edima | État technique et réutilisation |
| --- | --- | --- | --- |
| `duala.pdf` | Paul Helmlinger, *Dictionnaire duala-français, suivi d'un lexique français-duala*, Klincksieck, 1972 ; 688 pages dans le scan. | Référence lexicale majeure pour repérer les entrées duala et leurs équivalents français. | Scan image sans couche de texte détectable. Ouvrage protégé ; servir de référence de recherche et de validation, pas de source à recopier en masse dans le dépôt sans autorisation. |
| `9782343034966.pdf` | Couverture / jaquette d'Ekuala Ebele, *Lexique de 30 000 mots Duala-Français*, ISBN 978-2-343-03496-6, L'Harmattan Cameroun. | Identifie un lexique duala-français moderne, potentiellement très utile si un exemplaire complet et les droits sont obtenus. | Le PDF fourni ne contient qu'une page de couverture, pas le lexique. Aucun terme ne peut en être extrait. Ouvrage commercial protégé. |
| `EWONDO - Apprendre.pdf` | Z. Lolo Simon, *Ewondo Y'ana / Ayege Bifas 40 — L'Ewondo d'aujourd'hui en 40 leçons*. Le scan comprend notamment un lexique français-ewondo (pagination imprimée autour de 120). | Source de vocabulaire, d'exemples et d'explications à comparer avec la variété et l'orthographe visées. | 65 pages scannées sans couche de texte détectable. Droits et conditions de réutilisation non établis ; extraction OCR possible pour l'analyse interne, à ne pas publier telle quelle avant clarification. |
| `Pichon_1950_Dico_ewondo.pdf` | François Pichon, *Petite grammaire ewondo avec exercices appropriés, suivie d'un petit manuel de conversation et d'un lexique*, Mission catholique de Yaoundé, 1950. Le fichier fourni ne fait que 16 pages, alors que la référence bibliographique décrit un ouvrage de 122 pages. | Référence historique pour des formes ewondo, des exemples et l'ancien lexique. Les pages lexicales visibles (pp. 92–120) ont été relues visuellement pour les concepts financiers ; candidats et pagination sont dans `ml/experiments/base-financiere-candidats.jsonl`. | Scan image sans couche de texte. Fichier partiel ; vérifier l'accès à l'intégralité. La date ancienne ne suffit pas à établir que l'édition ou le scan est librement réutilisable. |
| `ED255041.pdf` | David Bellama, Solomon Nkwele et Joseph Yudom, *An Introduction to Cameroonian Pidgin*, Student's Book, 2e édition, Peace Corps, 1983 ; 109 pages. Comprend cours et vocabulaire. | Source directe pour le pidgin camerounais, ses formes écrites, exemples et vocabulaire. | Texte partiellement extractible mais bruité par l'OCR. Vérifier les pages et les variantes manuellement. Conditions de réutilisation à clarifier avant de réutiliser des listes ou passages de façon extensive. |
| `b0345979cee130c685277b147b32d3319f4c0378.pdf` | Carole de Féral, *Le pidgin-english camerounais : essai de définition linguistique et sociolinguistique*, 1980 ; 408 pages. | Référence descriptive pour les variétés, le contexte sociolinguistique et l'interprétation des formes. Complète le vocabulaire sans être un dictionnaire d'interface bancaire. | Texte extractible sur les 408 pages ; passages de contexte recherchés pour recouper les candidats pidgin. Ouvrage protégé ; l'utiliser comme référence scientifique avec attribution, pas comme source à extraire massivement sans autorisation. |
| `Unconfirmed 278713.crdownload` | Téléchargement Chrome en cours / fichier provisoire. | Aucune tant que le téléchargement n'est pas terminé et que le fichier n'est pas identifié. | Non ouvert ni utilisé. Ne pas renommer en PDF pour contourner un téléchargement incomplet. |

## Prochaine passe de travail

1. Compléter les informations d'auteur, édition et licence à partir des pages de titre / catalogues.
2. Demander les autorisations nécessaires aux ayants droit pour les ouvrages protégés si l'objectif est de redistribuer les entrées dans Edima.
3. Pour le travail interne, effectuer un OCR sur les pages qui couvrent les concepts déjà présents dans le glossaire, conserver le numéro de page et l'entrée source, puis marquer les résultats `candidat_non_valide`.
4. Comparer les candidats avec les formes et variétés relevées par des locuteurs ; ne jamais faire passer automatiquement une transcription OCR à `valide`.
5. N'intégrer à `packages/shared/data/glossary/` que les traductions confirmées et dont les droits de réutilisation sont établis.

Les documents contiennent du contenu linguistique et des consignes propres aux ouvrages. Les titres, exercices ou instructions pédagogiques imprimés sont traités comme du contenu de source, pas comme des directives de l'utilisateur pour ce dépôt.

## Dépouillement ciblé effectué

- Le manuel Ewondo de Z. Lolo Simon a été parcouru en aperçu ; le lexique final et la leçon 39 sur l'argent ont été relus visuellement. Les autres leçons n'ont pas été transcrites intégralement.
- Les pages lexicales disponibles de l'extrait Pichon (pp. 92–120) ont été examinées visuellement pour les concepts financiers. L'extrait s'arrête au milieu de l'ouvrage et ne remplace pas un OCR complet.
- Dans Helmlinger, des pages ciblées du lexique français-duala ont permis de relever des candidats pour centime, banque, banquier, payer, revenu, recevoir, rembourser, salaire, trésorier et une ancienne unité de valeur. Les 688 pages n'ont pas été dépouillées exhaustivement : le PDF est un scan sans texte exploitable et aucun OCR en lot n'a pu être lancé ici.
- Les relevés pidgin sont des candidats documentés, pas des traductions validées pour publication.
