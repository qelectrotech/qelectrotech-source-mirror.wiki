# Référence des préférences

*Édition → Préférences* ouvre **cinq** pages : Général, Nouveau projet,
Export, Impression, Raccourcis. C'est toute la liste — il n'existe pas de
catégorie distincte « Affichage » ou « Grille » ; ces réglages vivent dans
Général.

Un second dialogue apparenté — **Propriétés du projet** — réutilise l'une de
ces pages (Nouveau projet/Nouveau folio) pour modifier les valeurs par
défaut du *projet en cours* plutôt que celles de l'application. Voir §2.

Source : `sources/configdialog.cpp` (l'enveloppe du dialogue),
`sources/ui/configpage/` (les cinq pages),
`QETApp::configureQET()` (où elles sont assemblées).

---

## 1. Général

La page la plus fournie, en plusieurs groupes :

### Chemins des collections et des cartouches

Six sélecteurs de dossier, permettant de relocaliser chaque collection que
l'application lit : éléments communs, éléments entreprise, éléments
personnels, modèles de cartouche entreprise, modèles de cartouche
personnels, et macros personnelles.

> **C'est précisément le réglage à l'origine d'un vrai bogue.** Relocaliser
> la collection commune vers un chemin sans barre oblique finale cassait
> silencieusement la résolution des préfixes IEC 81346 de chaque élément
> (bugtracker #671) — corrigé en amont. Si les préfixes cessent de
> fonctionner après avoir utilisé ce dialogue, voilà pourquoi.

### Interface

- Utiliser les couleurs du système
- Utiliser les gestes du pavé tactile
- Autoriser le dézoom au-delà du folio
- Politique d'arrondi de la mise à l'échelle HDPI (arrondi supérieur à
  partir de 0,5, toujours supérieur, toujours inférieur, arrondi supérieur
  à partir de 0,75, ou aucun arrondi) — pertinent sur les écrans à échelle
  fractionnaire
- Langue

### État au démarrage

- Afficher la grille par défaut (pris en compte au **prochain** lancement,
  pas immédiatement)
- Afficher les guides par défaut (idem — prochain lancement)

### Gestion des éléments

- Mettre en évidence les éléments intégrés au projet (par opposition à ceux
  référencés depuis une collection)
- Un plafond au nombre de primitives que la liste des parties de l'éditeur
  d'élément affichera avant d'abandonner — l'augmenter peut ralentir
  l'éditeur ou le faire planter sur un élément très complexe

### Textes d'éléments, textes indépendants, autres textes

La taille de police par défaut et le comportement pour chacune de ces trois
catégories séparément — les textes dynamiques propres à un élément, le
texte libre sur un folio, et tout le reste, respectivement.

### Grille et déplacement au clavier

- Espacement de grille (1–30)
- Pas de déplacement au clavier (1–30) — de combien les flèches déplacent
  une sélection
- Pas de déplacement au clavier avec **Alt** enfoncé (1–9) — le modificateur
  de déplacement fin

---

## 2. Nouveau projet / Nouveau folio

**La même page, deux noms**, selon d'où vous l'ouvrez :

| Ouverte depuis | Titre | Modifie |
|---|---|---|
| *Édition → Préférences* | **Nouveau projet** | les valeurs par défaut de tout futur nouveau projet |
| Les *Propriétés* d'un projet | **Nouveau folio** | les valeurs par défaut de ce seul projet |

Cinq onglets, et c'est la page derrière tout ce que documente le bloc
`newdiagrams` de **[Project XML](project_XML)** :

| Onglet | Règle |
|---|---|
| **Folio** | le cadre (lignes/colonnes/taille) et le modèle de cartouche |
| **Conducteur** | les propriétés par défaut de tout nouveau fil |
| **Reports de folio** | la formule d'étiquette des éléments `next_report`/`previous_report` — voir **[Lier des fils d'une page à l'autre](folio_links-FR)** §4 |
| **Références croisées** | les formules d'étiquette maître/esclave — voir **[Lier des éléments](element_linking-FR)** |
| **Guides** | les guides d'alignement par défaut |

Modifier ceci depuis *Préférences* (aucun projet ouvert) change ce que les
**nouveaux** projets reçoivent ; cela ne modifie rétroactivement aucun
projet déjà ouvert. Le modifier depuis les *Propriétés* d'un projet ne
change que ce projet-là.

---

## 3. Export et Impression

**Ces deux pages partagent le même composant sous-jacent** — Impression est
le composant d'export avec le mode impression activé, pas une implémentation
distincte. Les deux exposent :

- Format de sortie : PNG, JPG, BMP, SVG ou DXF (l'impression le restreint
  naturellement davantage)
- Exporter le folio entier (cadre + cartouche + contenu) ou les éléments
  seuls
- Dessiner la grille / dessiner le cadre / dessiner le cartouche
- Dessiner les bornes / dessiner les noms de bornes — désactivé par défaut,
  car les marqueurs de bornes de l'éditeur interactif ne sont pas censés
  apparaître dans la sortie
- Conserver les couleurs des conducteurs
- SVG uniquement : fond transparent

Ce sont les mêmes réglages que ceux exposés par le dialogue **Fichier →
Exporter** lui-même — cette page définit simplement ce avec quoi commence un
*nouvel* export, la même relation qu'entre Nouveau projet/Nouveau folio et
un projet flambant neuf.

Pour les limites de fidélité propres au format DXF (ce qui survit ou non à
l'export), voir **[Import et export DXF](dxf-FR)**.

---

## 4. Raccourcis

Un tableau consultable et filtrable de chaque action enregistrée et de sa
combinaison de touches, avec un bouton **Tout réinitialiser** et une
réinitialisation par raccourci. Le filtre rapide restreint à : tous,
attribués uniquement, non attribués uniquement, ou **conflits
uniquement** — le moyen rapide de repérer deux actions se disputant la même
touche après avoir personnalisé les réglages.

Un conflit est signalé, pas silencieusement autorisé — QET indique quelle
autre action utilise déjà la touche que vous êtes sur le point de
réattribuer.

---

## 5. Ce qui, notablement, n'est *pas* là

- **Aucun intervalle de sauvegarde automatique par folio.** QET écrit une
  sauvegarde de secours périodique en arrière-plan, mais son rythme n'est
  pas un réglage — voir la note du manuel utilisateur à ce sujet.
- **Aucun réglage de « taille de page » à l'échelle du projet** distinct du
  réglage de cadre de l'onglet Folio ci-dessus — les lignes/colonnes/taille
  du cadre *sont* la mise en page.
- **Aucun bascule mode sombre distinct de « utiliser les couleurs du
  système ».** Le thème suit le système d'exploitation, sauf si vous
  désactivez cette option.

---

Voir aussi : **[Project XML](project_XML)** · **[Lier des éléments](element_linking-FR)** ·
**[Lier des fils d'une page à l'autre](folio_links-FR)** · **[Import et export DXF](dxf-FR)**
