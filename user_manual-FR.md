# Manuel Utilisateur

Guide de référence complet pour utiliser QElectroTech afin de créer des schémas électriques, des plans d'exécution et des dessins d'automatisation.

## Table des Matières

1. [Principes de Base](#principes-de-base)
2. [Aperçu de l'Interface](#aperçu-de-linterface)
3. [Projets et Folios](#projets-et-folios)
4. [Travailler avec les Éléments](#travailler-avec-les-éléments)
5. [Dessiner les Fils et les Conducteurs](#dessiner-les-fils-et-les-conducteurs)
6. [Texte, Étiquettes et Annotations](#texte-étiquettes-et-annotations)
7. [Édition et Formatage du Schéma](#édition-et-formatage-du-schéma)
8. [Rapports et Documentation](#rapports-et-documentation)
9. [Exportation et Impression](#exportation-et-impression)
10. [Préférences et Paramètres](#préférences-et-paramètres)
11. [Sujets Avancés](#sujets-avancés)
12. [Dépannage](#dépannage)

---

## Principes de Base

### Lancer QElectroTech

**Linux/macOS/Windows :**
- Double-cliquez sur l'application QElectroTech
- Ou lancez depuis le terminal : `qelectrotech`

**Spécifique à la Plateforme :**
- **Linux :** Également disponible via gestionnaire de paquets (`apt install qelectrotech`)
- **macOS :** Faites glisser depuis Applications vers Dock pour un accès facile
- **Windows :** Épinglez au Menu Démarrer ou au Bureau pour un lancement rapide

### Quitter l'Application

- **Fichier → Quitter** (ou Fichier → Fermer)
- Fermez la fenêtre principale
- Enregistrez vos projets avant de quitter

### Obtenir de l'Aide dans QET

- **Aide → Manuel** — Ouvre le manuel PDF officiel
- **Aide → À propos** — Affiche la version et les crédits
- Clic droit sur les éléments pour l'aide contextuelle

---

## Aperçu de l'Interface

### Espace de Travail Principal

```
┌─────────────────────────────────────────────────────────┐
│ Barre de Menu (Fichier, Édition, Affichage, Insertion, Outils, Aide)      │
├─────────────────────────────────────────────────────────┤
│  Barre d'Outils (Sélection, Fil, Texte, Formes, etc.)           │
├─────────┬─────────────────────────────┬─────────────────┤
│ Projet  │                             │  Panneau        │
│ Panel   │   CANEVAS DE DIAGRAMME      │  Éléments       │
│         │   (Votre zone de dessin)    │  (Recherche &   │
│ (Folios)│                             │  Parcourir)     │
│         │                             │  Propriétés     │
│         │                             │  (Élément       │
│         │                             │   sélectionné)  │
├─────────┴─────────────────────────────┴─────────────────┤
│ Barre de Statut (Coordonnées, Zoom, Mode Actuel)          │
└─────────────────────────────────────────────────────────┘
```

### Panneaux Clés

**Panneau Éléments (Côté Droit)**
- Boîte de recherche pour trouver des composants
- Catégories pour parcourir
- Faites glisser les éléments sur le canevas
- Affiche les informations sur les éléments « Master » et les connexions

**Panneau Projet (Côté Gauche)**
- Liste tous les folios (pages) dans votre projet
- Ajouter de nouveaux folios (diagrammes)
- Organiser et renommer les folios
- Clic droit pour les propriétés du folio

**Barre d'Outils**
- **Outil Sélection** — Sélectionner et déplacer les objets
- **Outil Fil** — Dessiner les connexions électriques
- **Outil Texte** — Ajouter des étiquettes et des annotations
- **Outils de Formes** — Ajouter des rectangles, cercles, polygones
- **Contrôles de Zoom** — Agrandir/réduire la vue

**Panneau Préférences (Menu Fenêtres)**
- Afficher/masquer les panneaux latéraux selon les besoins
- Personnaliser la disposition de l'espace de travail
- Enregistrer les espaces de travail personnalisés

### Personnaliser Votre Espace de Travail

- **Affichage → Panneaux** — Afficher/masquer les panneaux latéraux
- **Affichage → Barres d'Outils** — Afficher/masquer les barres d'outils
- Faites glisser les panneaux pour les repositionner
- Double-cliquez sur les onglets du panneau pour flotter/ancrer

---

## Projets et Folios

### Créer un Nouveau Projet

1. **Fichier → Nouveau Projet**
2. **Paramètres du Projet :**
   - **Taille de Page :** Choisissez A4, A3, Lettre, Légal ou Personnalisé
   - **Orientation :** Portrait ou Paysage
   - **Paramètres de Marge** (si nécessaire)
3. Cliquez sur **OK**
4. Votre projet vierge est prêt

### Comprendre les Folios

Un **folio** est une seule page/un seul diagramme dans votre projet.

**Types de Folios :**

- **Diagramme unifilaire** — Représentation simplifiée (plus courant)
- **Diagramme multifilaire** — Détails de connexion détaillés
- **Diagramme de Contrôle** — Circuits logiques et de contrôle

Pour créer un nouveau folio :
- Clic droit dans le Panneau Projet → **Nouveau Folio**
- Choisissez le type de folio
- Définissez le titre et les propriétés

### Organiser Votre Projet

- **Renommer les folios :** Clic droit sur folio → **Renommer**
- **Réorganiser les folios :** Faites glisser et déposez dans le Panneau Projet
- **Supprimer les folios :** Clic droit → **Supprimer** (confirmer)
- **Propriétés du folio :** Clic droit → **Propriétés**
  - Informations sur les blocs de titre
  - Paramètres d'échelle et d'impression
  - Auteur et date

### Ouvrir et Enregistrer les Projets

**Ouverture :**
- **Fichier → Récent** — Accès rapide aux projets récents
- **Fichier → Ouvrir** — Parcourir les fichiers .qet
- **Ctrl+O** (ou Cmd+O) — Raccourci clavier

**Enregistrement :**
- **Fichier → Enregistrer** — Enregistrer le projet actuel (Ctrl+S)
- **Fichier → Enregistrer Sous** — Enregistrer avec un nouveau nom
- **Auto-sauvegarde** — Configurer dans Préférences

**Format de Fichier :**
- Les projets QElectroTech sont enregistrés en tant que fichiers `.qet`
- Format basé sur XML, lisible par l'homme
- Peut être ouvert dans un éditeur de texte si nécessaire

---

## Travailler avec les Éléments

### Trouver des Éléments

**Méthode de Recherche :**
1. Tapez dans la **boîte de recherche** en haut du Panneau Éléments
2. Les résultats apparaissent instantanément au fur et à mesure que vous tapez
3. Cliquez sur l'élément pour le sélectionner pour le placement

**Parcourir par Catégorie :**
1. Développez les catégories dans le Panneau Éléments
2. Catégories organisées par type électrique (interrupteurs, relais, etc.)
3. Sous-catégories pour les familles de composants spécifiques

**Catégories Courantes :**
- 01_Misc — Symboles divers
- 03_Control — Dispositifs de contrôle et logique
- 04_Energy — Génération et distribution d'énergie
- 10_Electrical — Composants électriques standard

### Placer les Éléments

**Glisser-Déposer :**
1. Cliquez et maintenez un élément dans le Panneau Éléments
2. Faites-le glisser sur votre canevas
3. Relâchez pour placer
4. L'élément apparaît à la position du curseur

**Placements Multiples :**
- Ne relâchez pas dans le Panneau Éléments, cliquez simplement plusieurs fois sur le canevas
- Pratique pour ajouter de nombreux éléments identiques

**Rotation Intelligente :**
- Placer l'élément à un angle approximatif
- Clic droit → **Rotation 90°** pour ajuster
- Ou sélectionnez l'élément et appuyez sur **R**

### Sélectionner les Éléments

**Sélection Unique :**
- Cliquez sur l'élément avec l'outil Sélection

**Multi-Sélection :**
- Maintenez **Ctrl** (ou Cmd sur Mac) et cliquez sur les éléments
- Ou faites glisser une boîte de sélection autour de plusieurs éléments

**Sélectionner Tout :**
- **Édition → Tout Sélectionner** (Ctrl+A)
- Ou utilisez **Ctrl+A**

### Déplacer et Positionner les Éléments

**Déplacer :**
1. Cliquez sur l'élément pour le sélectionner (les poignées apparaissent)
2. Faites-le glisser vers la nouvelle position
3. Maintenez **Maj** pour être limité à horizontal/vertical

**Positionnement Précis :**
- Utilisez les **touches fléchées** pour décaler les éléments sélectionnés
- Maintenez **Maj** pour des sauts plus importants

**Accrochage à la Grille :**
- Les éléments s'accrochent à la grille par défaut
- Basculer l'accrochage à la grille : **Affichage → Accrochage à la Grille**
- Ajuster la taille de la grille : **Préférences → Grille**

### Dupliquer les Éléments

**Copier et Coller :**
1. Sélectionnez l'élément (les éléments)
2. **Ctrl+C** pour copier
3. **Ctrl+V** pour coller (apparaît décalé de l'original)
4. Faites-le glisser à la position finale

**Duplication Rapide :**
1. Sélectionnez l'élément
2. **Édition → Dupliquer**
3. La nouvelle copie apparaît à proximité

### Rotation et Retournement

**Rotation :**
- Sélectionnez l'élément
- Clic droit → **Rotation 90°**
- Ou appuyez sur **R** et cliquez pour tourner

**Retournement :**
- Clic droit → **Retournement Horizontal** ou **Retournement Vertical**
- Ou utilisez les raccourcis **H** ou **V**

### Grouper et Verrouiller

**Verrouiller Position :**
- Sélectionnez l'élément
- Clic droit → **Verrouiller la position** (empêche les mouvements accidentels)
- Déverrouillez de la même manière pour permettre le mouvement

**Verrouiller l'Apparence :**
- Verrouiller le texte, le style ou les connexions
- Clic droit → **Propriétés** pour les options de verrouillage

### Supprimer les Éléments

- Sélectionnez l'élément (les éléments)
- Appuyez sur la touche **Supprimer**
- Ou clic droit → **Supprimer**
- Utilisez **Ctrl+Z** pour annuler la suppression

---

## Dessiner les Fils et les Conducteurs

### Comprendre les Conducteurs

Un **conducteur** est une connexion électrique entre les éléments (les fils/lignes).

**Types :**
- **Unifilaire** — Représentation simplifiée
- **Multifilaire** — Les lignes de conducteurs individuels sont affichées

### Dessiner les Fils

**Dessin Basique du Fil :**
1. Cliquez sur l'**Outil Fil** (icône d'éclair)
2. Cliquez sur une **borne** (point de connexion sur l'élément)
3. Déplacez la souris vers la borne de destination
4. Cliquez pour compléter le fil
5. Le fil est tracé, automatiquement acheminé

**Fils Multi-Segments :**
1. Cliquez sur la première borne (point de départ)
2. Cliquez sur les points intermédiaires pour l'acheminement
3. Cliquez sur la borne finale (point de fin)
4. Appuyez sur **Échap** pour terminer

**Acheminement du Fil :**
- L'acheminement automatique crée généralement des chemins orthogonaux (angles droits)
- Cliquez sur les points de passage pour contrôler le chemin
- Appuyez sur **Échap** pour abandonner le fil

### Éditer les Fils

**Modifier le Chemin du Fil :**
1. Sélectionnez le fil (cliquez dessus)
2. Faites glisser les points de passage pour ajuster l'acheminement
3. Clic droit sur le point de passage pour le supprimer

**Supprimer le Fil :**
- Sélectionnez le fil
- Appuyez sur **Supprimer**

**Diviser le Fil :**
- Cliquez sur le fil avec l'outil Fil pour ajouter un point de connexion
- Placez l'élément sur le fil pour le diviser automatiquement

**Rejoindre les Fils :**
- Les fils se rejoignant à la borne se connectent automatiquement
- Aucune jonction manuelle nécessaire

### Propriétés du Fil

**Changer l'Apparence du Fil :**
1. Clic droit sur le fil
2. Sélectionnez **Propriétés**
3. **Modifiez :**
   - Couleur (à partir de la palette de couleurs)
   - Style (solide, en tirets, pointillé)
   - Épaisseur (largeur de ligne)

**Propriétés du Conducteur :**
1. Clic droit sur le fil
2. Sélectionnez **Propriétés du Conducteur**
3. **Définissez :**
   - Type de conducteur (phase, neutre, terre, etc.)
   - Propriétés électriques
   - Schéma de numérotation

---

## Texte, Étiquettes et Annotations

### Ajouter des Étiquettes de Texte

**Méthode de l'Outil Texte :**
1. Cliquez sur l'**Outil Texte** (icône A) dans la barre d'outils
2. Cliquez sur le canevas où vous voulez du texte
3. Tapez votre texte
4. Cliquez ailleurs pour terminer

**Étiquettes Rapides sur les Éléments/Fils :**
1. Double-cliquez sur l'élément ou le fil
2. Tapez le texte (par exemple, "S1" pour commutateur 1)
3. Appuyez sur **Entrée**
4. L'étiquette apparaît sur l'objet

### Étiquetage des Fils

Étiquettes de fil courantes :
- **Noms de signal :** "L1", "L2", "N", "PE" (terre)
- **Tension :** "24V AC", "12V DC"
- **Fonction :** "Activé", "Réinitialiser", "Alarme"

Pour ajouter une étiquette de fil :
1. Double-cliquez sur le fil
2. Tapez le texte d'étiquette
3. Appuyez sur **Entrée**

### Étiquetage des Éléments

Étiquettes d'élément courantes :
- **Désignateur de référence :** "S1" (interrupteur 1), "R1" (relais 1), "M1" (moteur 1)
- **Valeur du composant :** "100kΩ", "10µF"
- **Description :** "Commutateur Alimentation", "Bouton Démarrage"

Pour ajouter une étiquette d'élément :
1. Double-cliquez sur l'élément
2. Tapez la référence (par exemple, "Q1")
3. Appuyez sur **Entrée**

### Champs de Texte Dynamiques

Utilisez des variables qui se remplissent automatiquement :

- **%id** — ID d'élément/numéro de référence
- **%label** — Étiquette d'élément
- **%comment** — Texte de commentaire
- **%author** — Auteur du projet
- **%date** — Date actuelle
- **%filename** — Nom du fichier projet

Exemple : Ajoutez le texte "%date" et il affiche automatiquement la date d'aujourd'hui.

### Formatage du Texte

**Police et Style :**
1. Sélectionnez l'élément de texte
2. Clic droit → **Propriétés**
3. **Configurez :**
   - Famille de police (Arial, Times, etc.)
   - Taille (points)
   - Couleur
   - Orientation (horizontal, vertical, 45°, etc.)

---

## Édition et Formatage du Schéma

### Sélection et Organisation

**Sélectionner Tous les Objets :**
- **Édition → Tout Sélectionner** (Ctrl+A)

**Sélectionner par Type :**
- **Édition → Sélectionner** (sous-menu pour sélectionner des types spécifiques)

**Conseils Multi-Sélection :**
- Maintenez **Ctrl** et cliquez pour ajouter à la sélection
- Maj+clic pour sélectionner la plage
- Faites glisser la boîte pour sélectionner tout dedans

### Alignement et Distribution

**Aligner les Objets :**
1. Sélectionnez plusieurs objets
2. Clic droit → **Aligner**
3. Choisissez : Gauche, Droite, Haut, Bas, Centre

**Distribuer l'Espacement :**
1. Sélectionnez les objets (3 ou plus)
2. Clic droit → **Distribuer**
3. Espacer uniformément horizontalement ou verticalement

### Fonctionnalités Grille et Accrochage

**Paramètres de la Grille :**
- **Affichage → Accrochage à la Grille** — Basculer l'accrochage on/off
- **Préférences → Grille** — Ajuster la taille de la grille
- Grille plus petite = positionnement plus fin ; plus grande = placement plus rapide

**Conseils d'Alignement :**
- Activez l'accrochage pour des diagrammes nets et alignés
- Désactivez pour un placement libre
- Basculer avec le raccourci clavier

### Annuler et Refaire

**Annuler :**
- **Ctrl+Z** (ou Cmd+Z sur Mac)
- **Édition → Annuler** dans le menu
- Annuler plusieurs étapes répétées

**Refaire :**
- **Ctrl+Y** (ou Cmd+Maj+Z sur Mac)
- **Édition → Refaire** dans le menu
- Refaire plusieurs étapes répétées

### Zoom et Panoramique

**Méthodes de Zoom :**
- **Molette de Défilement :** Vers le haut pour agrandir, vers le bas pour réduire
- **Touches +/- :** Agrandir ou réduire
- **Ctrl+Scroll :** Contrôle de zoom fin
- **Affichage → Zoom → Ajuster à la Page :** Diagramme d'ajustement automatique

**Panoramique (Déplacer la Vue) :**
- **Bouton de souris central :** Cliquez et faites glisser pour faire un panoramique
- **Espace + Faites glisser :** Maintenez l'espace et faites glisser pour faire un panoramique
- **Touches fléchées :** Décaler la vue (lorsque rien n'est sélectionné)

---

## Rapports et Documentation

### Générer des Rapports

Les rapports créent automatiquement une documentation à partir de votre schéma :

**Rapports Disponibles :**
1. **Nomenclature** — Liste de tous les éléments avec des numéros de référence
2. **Liste de Conducteurs** — Tous les fils avec les connexions et les propriétés
3. **Documentation E/S** — Résumé des entrées et sorties

**Créer un Rapport :**
1. **Projet → Rapports**
2. Sélectionnez le type de rapport
3. **Configurer les options** (ce qu'il faut inclure)
4. Générer (exporte vers le fichier)

---

## Exportation et Impression

### Imprimer les Diagrammes

**Aperçu Avant Impression :**
1. **Fichier → Aperçu Avant Impression**
2. Voir comment le diagramme s'imprimera
3. Ajuster les paramètres si nécessaire

**Paramètres d'Impression :**
1. **Fichier → Imprimer**
2. **Configurez :**
   - Taille et orientation de la page
   - Couleur ou noir et blanc
   - Mise à l'échelle (ajuster à la page, taille réelle, etc.)
3. Imprimer sur une imprimante ou un PDF

### Exporter les Diagrammes

**Formats d'Exportation :**
- **PDF** — Documents professionnels, meilleur pour le partage
- **PNG** — Image raster, bonne pour le web
- **SVG** — Format vectoriel, éditable dans d'autres logiciels
- **[DXF](dxf-FR)** — Format CAO pour la collaboration (contours et texte uniquement, voir les limites)

**Processus d'Exportation :**
1. Sélectionnez le ou les folios à exporter
2. **Fichier → Exporter**
3. Choisissez le format et l'emplacement
4. Configurer les options d'exportation
5. Cliquez sur **Exporter**

---

## Préférences et Paramètres

### Affichage et Apparence

**Préférences → Affichage :**
- Sélection de langue
- Thème (clair/sombre)
- Taille de police et rendu
- Schéma de couleurs

### Paramètres du Projet

**Préférences → Projets :**
- Taille de page par défaut
- Paramètres de marge
- Conducteurs par défaut
- Règles de numérotation automatique

### Grille et Accrochage

**Préférences → Grille :**
- Taille de la grille
- Afficher/masquer la grille
- Distance d'accrochage
- Style de ligne de grille

---

## Sujets Avancés

### Créer des Éléments Personnalisés

**[Utiliser l'éditeur d'élément](element_editor-FR)** couvre le dessin d'un
élément dans l'éditeur intégré de QET — outils, placement des bornes et
vérifications à l'enregistrement. **[Lier des éléments](element_linking-FR)**
couvre la manière d'en faire un maître, un esclave ou une borne.
**[Elements XML](elements_XML)** documente directement le format de fichier
résultant, pour qui génère des `.elmt` sans passer par l'éditeur.

### Collections d'Éléments et Bibliothèques

- Organiser les éléments personnalisés
- Créer des bibliothèques privées
- Partager avec l'équipe ou la communauté
- Accéder au référentiel d'éléments communautaires

### Workflows Multi-Utilisateurs

- Enregistrer les fichiers .qet sur un stockage partagé (lecteur réseau)
- Utiliser le contrôle de version (Git) pour les diagrammes
- Collaborer avec les membres de l'équipe
- Fusionner les modifications lors du travail en parallèle

### Scripting et Automatisation

QET n'a **aucun langage de script embarqué**. L'automatisation se fait depuis
l'extérieur :

- la **ligne de commande sans interface** — `--export-pdf`, `--export-bom`,
  `--export-wiring` et d'autres, avec de vrais codes de retour
- l'**édition directe du XML** — `.qet` et `.elmt` sont du XML ordinaire

Voir **[Automatiser QElectroTech](api_reference-FR)** et la
**[Référence ligne de commande](cli_reference-FR)**.

---

## Dépannage

### Problèmes Courants

**"L'élément ne se connecte pas au fil"**
- Cliquez directement sur la borne (petit point)
- Tous les points sur l'élément ne sont pas connectables
- Vérifiez les propriétés de l'élément pour les définitions de borne

**"Les fils se croisent sans connexion"**
- Les fils ne se connectent qu'aux bornes
- Les lignes de croisement ne se connectent pas automatiquement
- Utilisez une connexion explicite aux points de borne

**"Le diagramme est lent/flou"**
- Les grands projets avec de nombreux éléments ralentissent la réactivité
- Réduisez le niveau de zoom pour améliorer les performances
- Désactiver l'affichage de la grille si non nécessaire
- Fermer les panneaux inutiles

**"Le fichier ne s'ouvre pas"**
- Fichier corrompu ou problème de compatibilité
- Essayez d'ouvrir dans un éditeur de texte pour vérifier la validité du XML
- Restaurer à partir de la sauvegarde si disponible

---

## Raccourcis Clavier

| Action | Windows/Linux | macOS |
|--------|---|---|
| Nouveau | Ctrl+N | Cmd+N |
| Ouvrir | Ctrl+O | Cmd+O |
| Enregistrer | Ctrl+S | Cmd+S |
| Imprimer | Ctrl+P | Cmd+P |
| Annuler | Ctrl+Z | Cmd+Z |
| Refaire | Ctrl+Y | Cmd+Maj+Z |
| Sélectionner Tout | Ctrl+A | Cmd+A |
| Copier | Ctrl+C | Cmd+C |
| Coller | Ctrl+V | Cmd+V |
| Supprimer | Suppr | Suppr |
| Rotation | R | R |
| Zoom Avant | + | + |
| Zoom Arrière | - | - |
| Ajuster à la Page | Ctrl+0 | Cmd+0 |

---

## Plus de Ressources

- **[Guide de Démarrage Rapide](quick_start_guide-FR)** — Commencer
- **[Conseils et Astuces](tips_and_tricks)** — Workflows avancés
- **[Questions Fréquentes](faq-FR)** — Questions courantes
- **[Manuel Officiel](https://qelectrotech.github.io/qelectrotech-doc/)** — Documentation complète
- **[Forum](https://forum.qelectrotech.org/)** — Aide communautaire

---

## Obtenir de l'Aide

- **[Questions Fréquentes](faq-FR)** — Réponses rapides
- **[Forum](https://forum.qelectrotech.org/)** — Posez des questions à la communauté (très actif !)
- **[Problèmes](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Signaler les bugs
- **[Créer des Éléments](elements_XML)** — Construire des composants personnalisés

---

**[🌐 Choisir la Langue](languages)** — English · Français · Deutsch