# Script de démo — Edima (SAFINUM Innovate Challenge 2026)

Durée visée : ~2 min 30 à 3 min. **À ajuster selon ce que demande réellement le
formulaire de dépôt** — cette durée n'a jamais été confirmée par un document officiel
avant l'e-mail des organisateurs du 14/11 (qui ne précise pas de format vidéo).

Préparatifs juste avant d'enregistrer : `pnpm build:extension`, recharger l'extension
dans `chrome://extensions`, recharger l'onglet SAFINUM, vérifier qu'une voix française
locale est installée (Windows : Paramètres → Heure et langue → Voix), laisser l'IA
désactivée sauf si vous voulez la présenter explicitement comme expérimentale.

---

## 0:00 – 0:20 — Le problème (à l'écran : page d'accueil SAFINUM, en français)

*« Voici un service bancaire en ligne, en français. Au Cameroun, des millions de
personnes ne lisent pas confortablement le français, mais utilisent ces services tous
les jours. Edima traduit et lit ces pages en duala, sans toucher au site bancaire. »*

Cliquer sur la mascotte flottante en bas à droite → le panneau s'ouvre.

## 0:20 – 0:45 — Le solde, lu à voix haute

*« Edima détecte qu'on est sur une page financière et propose de lire la page. »*

Cliquer « Lis-moi cette page ». Laisser le solde (250 000 FCFA) se faire lire en
français (chiffre toujours affiché à côté du mot).

*« Chaque élément traduit porte une étiquette de confiance — ici on voit que le solde
est encore en français parce que personne n'a validé ce terme précis pour le duala. »*
(Montrer un élément déjà traduit si disponible — « Bénéficiaire » → mukousédi.)

## 0:45 – 1:30 — Le transfert, le parcours guidé

Cliquer « Effectuer un transfert » → « Continuer ». Montrer le panneau qui explique
chaque champ du formulaire au survol.

Saisir un bénéficiaire jamais utilisé → **l'alerte de sécurité apparaît en premier
dans le panneau**, avant tout le reste. C'est un contenu qui n'existait pas à l'écran
une seconde plus tôt — Edima le détecte et le lit dès son apparition, sans rechargement
de page.

*« Ce message vient d'apparaître sur la page, Edima ne le connaissait pas à l'avance —
il le détecte et le priorise immédiatement. C'est exactement ce qu'on vous montrera si
vous introduisez vous-même un nouveau message pendant la démonstration : le même
mécanisme s'applique, qu'il s'agisse d'une alerte du site ou d'un texte ajouté par le
jury. Edima priorise toujours les avertissements de sécurité, même sans rien demander —
c'est lu avant tout le reste. »*

## 1:30 – 2:00 — Le récapitulatif, le filet de sécurité

Avancer jusqu'au récapitulatif. Montrer que montant + frais = total est vérifié
automatiquement.

*« Si quelqu'un modifiait discrètement le montant entre la saisie et la confirmation,
Edima le détecterait et l'annoncerait en priorité — exactement le genre d'erreur qui
coûte de l'argent réel à quelqu'un qui ne relit pas le français couramment. »*

(Optionnel, si le temps le permet : retourner en arrière, changer le montant affiché
à l'écran via les outils de développement pour simuler une attaque, montrer l'alerte
rouge sur la mascotte.)

## 2:00 – 2:25 — Transparence et langue

Ouvrir l'écran « Transparence ». Montrer les 4 niveaux de confiance (validé par un
linguiste / proposition non vérifiée / IA non vérifiée / texte original).

*« On ne cache jamais ce qui n'est pas encore vérifié. C'est la seule règle qui compte
plus que le code : ne jamais deviner une traduction, surtout pour un montant. »*

## 2:25 – 2:45 — Conclusion

*« Edima fonctionne aujourd'hui en duala sur un vrai parcours bancaire, avec 169 tests
automatisés et un test de bout en bout contre cette page réelle. L'ewondo et le pidgin
camerounais sont les prochaines langues — la feuille de route est dans notre dépôt. »*

Afficher à l'écran : lien du dépôt GitHub (`https://github.com/HonluePetnou/edima`).

---

## Notes pour l'enregistrement

- Enregistrer avec votre propre voix, pas de narration synthétique — mieux reçu par un
  jury et plus honnête sur qui a fait le travail.
- Si une étape ne se déroule pas comme prévu en direct (ex. une traduction manque), le
  dire à l'oral plutôt que de couper au montage et faire comme si de rien n'était —
  cohérent avec la transparence qu'Edima revendique.
- Couper au montage seulement les temps morts (chargement, hésitation), jamais le
  contenu d'une démonstration.
