# Edima — Note technique

SAFINUM Innovate Challenge 2026. Dépôt : https://github.com/HonluePetnou/edima.
Page de test utilisée pour toutes les vérifications : https://safinum.cm/hackathon-test.

## 1. Le problème et l'approche

Edima est une extension de navigateur (Chrome/Edge) qui rend les services financiers en
ligne accessibles en langues camerounaises — duala en priorité, ewondo en second —
sans modifier le site bancaire lui-même. Le risque principal n'est pas technique mais
linguistique : une mauvaise traduction d'un montant ou d'un numéro de compte peut coûter
de l'argent réel à quelqu'un. Toute la conception tourne autour d'un seul principe :
**ne jamais deviner une valeur protégée, et dire clairement ce qui est vérifié et ce qui
ne l'est pas.**

## 2. Architecture

```
apps/
  extension/   WXT + Preact — panneau latéral, content script, clips audio duala
  server/      Hono — relais local vers le sidecar M2M100 (port 8787)
packages/
  shared/      types, schémas Zod, glossaire, protection des valeurs (F10)
ml/
  inference/   sidecar FastAPI + CTranslate2 (modèle M2M100, port 8000)
  models/      modèle duala (téléchargé une fois, non commité)
```

- **Lecture de la page** : un content script en Shadow DOM isolé lit le texte visible
  (`utils/in-page.ts`), détecte les étapes du parcours (solde, formulaire, récapitulatif)
  et les nouveaux messages, sans jamais modifier le DOM du site par défaut.
- **Traduction** : chaîne en cascade — glossaire exact → phrase-modèle (avec capture de
  `{variables}`) → repli IA pour le texte réellement inédit. Chaque ligne affichée porte
  sa source (« Validé par un linguiste », « Proposition non vérifiée », « IA — non
  vérifiée », « Texte original »), jamais masquée.
- **Protection des valeurs (F10)** : montants, téléphones, comptes, références, dates,
  pourcentages et noms sont repérés par regex + `libphonenumber-js`, remplacés par des
  jetons avant tout envoi à un modèle, puis réinsérés et vérifiés **caractère par
  caractère** après coup. Une valeur qui ne survit pas intacte fait annuler la traduction
  et revenir au français — jamais une valeur approximative affichée.
- **Voix** : uniquement des voix locales de l'appareil (rien envoyé en ligne) ; jamais de
  texte duala lu par une voix française (ça sort en charabia) — un clip audio pré-enregistré
  est joué à la place quand il existe, sinon le français est lu.

## 3. Fonctionnalités livrées (cahier des charges)

| Code | Fonction | État |
|---|---|---|
| F1 | Surimpression des libellés traduits | ✅ |
| F2 | « Lis-moi cette page » (résumé) | ✅ |
| F3 | Boutons/liens parlants au survol | ✅ |
| F4 | Montants lus en toutes lettres (français complet ; duala/ewondo en attente de la grammaire des nombres) | ✅ FR |
| F5 | Parcours guidé en 3 étapes | ✅ |
| F6 | Récapitulatif avant confirmation | ✅ |
| F7 | Avertissements toujours prioritaires | ✅ |
| F9 | Contenu inédit → glossaire → phrase-modèle → IA (masquée, vérifiée) | ✅ |
| F10 | Protection des valeurs, jamais traduites ni envoyées | ✅ |
| F11 | Boutons parlants (surimpression accessible) | ✅ |
| D1/D3 | Badge de fiabilité et transparence par ligne | ✅ |
| D4 | Contrôle de cohérence (montant saisi ≠ récapitulatif) | ✅ |
| D5 | Changement de langue en direct | ✅ |
| D9 | Texte original en un clic | ✅ |
| D10 | « Explique-moi ce mot » (9 termes de jargon) | ✅ |
| D12 | Numéros lus par paires (convention camerounaise) | ✅ |

Détail et preuves : `docs/ETAT-PROJET.md`.

## 4. Langue nationale prise en charge et méthode de validation

- **Langue principale : le duala.** 48 termes du glossaire + 19 phrases-modèles sur un
  parcours bancaire réel (solde, frais, bénéficiaire, récapitulatif, sécurité) sont
  traduits et affichés.
- **Méthode de validation actuelle** : chaque traduction a été proposée par un locuteur,
  puis relue avant d'être marquée affichable. Elle n'a **pas** été certifiée par un
  linguiste professionnel au sens strict, ni par un second locuteur indépendant — c'est
  la limite la plus importante du projet et nous le disons sans détour plutôt que de le
  présenter comme acquis.
- **Comment cette limite est gérée dans le produit, pas seulement documentée** : chaque
  ligne traduite affiche sa source exacte à l'utilisateur et au jury (« Validé par un
  linguiste », « Proposition non vérifiée », « IA — non vérifiée », « Texte original »,
  voir D1/D3 ci-dessus) — rien n'est présenté comme plus fiable qu'il ne l'est. Les
  valeurs financières (montants, numéros, bénéficiaires) ne sont **jamais** traduites,
  quel que soit leur statut (F10) : c'est la garantie qui compte le plus au regard du
  §8 du règlement (« les erreurs qui altèrent le sens d'une transaction, d'un montant ou
  d'une alerte de sécurité sont des défauts majeurs »).
- **Langue secondaire : l'ewondo**, glossaire préparé mais quasiment tout `a_traduire` —
  non démontrable sur un parcours complet à ce stade.

## 5. Vérification

- **169 tests unitaires** verts (`packages/shared` 106, `apps/server` 7,
  `apps/extension` 56) : protection des valeurs, glossaire, cohérence du récapitulatif,
  masquage du vocabulaire avant l'IA.
- **1 test de bout en bout** (Playwright + Edge, extension réelle chargée) rejoue le
  parcours complet sur la vraie page SAFINUM : solde → frais → bénéficiaire (alerte
  « jamais utilisé ») → récapitulatif (sans fausse alerte) → confirmation.
- Commande : `pnpm test && pnpm build:extension && pnpm test:e2e`.

## 6. Outils, modèles et services déclarés

Détail complet, avec licences : `docs/declaration-outils-safinum.md`. En résumé :

- **Pendant la démonstration, par défaut** : notre code (extension, glossaire), la
  synthèse vocale du système d'exploitation (voix locale uniquement), des clips audio
  duala pré-enregistrés (Africa TTS, CC-BY-NC-4.0, non commercial), `libphonenumber-js`
  (MIT).
- **Option désactivée par défaut** : un modèle M2M100 (418M, base Meta MIT) affiné sur
  le corpus MT560 (CC-BY-4.0), exécuté en local (`localhost`), jamais en ligne. N'est
  jamais exposé à une valeur protégée (voir F10 ci-dessus).

## 7. Limites connues (honnêtement)

- **Validation linguistique** : le glossaire duala (48 termes + 19 phrases) a été relu
  par un locuteur, pas formellement certifié par un linguiste. L'orthographe est encore
  « à la française » plutôt que l'alphabet officiel (ɛ, ɔ, ɓ, ɗ, ŋ). L'ewondo n'a que
  quelques candidats sourcés, non validés.
- **Nombres** : fiables en duala jusqu'à 99 (schéma confirmé par la source primaire
  MPI-EVA) ; au-delà, aucune règle de composition n'est confirmée — non codé plutôt que
  deviné. Aucun mot duala pour « francs » trouvé à ce jour.
- **Voix duala/pidgin pour texte libre** : inexistante — seuls des clips pré-enregistrés
  pour un nombre limité de phrases. Le reste est lu en français.
- **Pidgin camerounais** : pas encore une langue de l'extension (pas de glossaire, pas de
  sélecteur) ; aucune source trouvée à ce jour ne couvre le vocabulaire bancaire pour
  cette langue au-delà de 9 mots usuels.
- **Modèle IA** : jamais évalué formellement (pas de score chrF/BLEU mesuré) ; désactivé
  par défaut pour cette raison. Perd parfois une valeur protégée, auquel cas la
  traduction est rejetée et le français affiché — jamais une valeur fausse montrée.

## 8. Pistes identifiées pour la suite

Feuille de route détaillée : `docs/ETAT-PROJET.md` (§ Features futures). En priorité :
validation linguistique complète (duala puis ewondo), extension des nombres duala avec
un locuteur, entraînement d'une voix libre de droits (Piper/Coqui, corpus Common Voice
déjà en main), intégration du pidgin comme 3ᵉ langue, tests sur d'autres sites bancaires.
