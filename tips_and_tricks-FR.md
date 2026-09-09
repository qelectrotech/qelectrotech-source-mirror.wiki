# Conseils et Astuces

Workflows avancés, techniques et meilleures pratiques pour maîtriser QElectroTech et créer des diagrammes professionnels efficacement.

---

## Dessiner Plus Vite

### Coups de Génie pour le Dessin des Fils

**Fils Multi-Segments Rapides :**
1. Cliquez sur l'outil Fil
2. Cliquez sur la borne de départ
3. Cliquez sur les waypoints pour l'acheminement
4. Cliquez sur la borne d'arrivée
5. Appuyez sur **Échap** pour terminer
6. Répétez sans resélectionner l'outil — il reste actif

**Raccourci :** Les fils restent sélectionnés pendant le dessin ; créez plusieurs fils sans cliquer sur l'outil à nouveau.

**Routage Intelligent :**
- Laissez QET acheminer automatiquement lorsque les éléments sont alignés
- Cliquez sur les waypoints pour remplacer l'acheminement automatique
- Supprimer les waypoints en cliquant avec le bouton droit
- Appuyez sur **Échap** pendant le dessin pour annuler sans créer

**Fils Parallèles :**
- Dessinez le premier fil
- Sélectionnez-le, copiez (Ctrl+C), collez (Ctrl+V)
- Faites glisser le fil collé vers un nouvel emplacement
- Économise le temps d'acheminement manuel pour les diagrammes complexes

### Placement Rapide d'Éléments

**Placement Continu :**
1. Cliquez sur l'élément dans le Panneau Éléments (ne relâchez pas)
2. Continuez à tenir, cliquez plusieurs fois sur le canevas
3. Place l'élément à plusieurs reprises — efficace pour de nombreux composants identiques

**Raccourcis d'Alignement :**
- Faites glisser un élément près d'un autre → s'aligne automatiquement
- Maintenez **Maj** en faisant glisser → limité à horizontal/vertical
- L'accrochage à la grille rend les dispositions soignées automatique

**Rotation Rapide :**
- Placer l'élément
- Appuyez sur **R** pour basculer le mode rotation
- Cliquez pour faire pivoter de 90°
- Ou clic droit → Rotation 90°

### Techniques de Sélection

**Astuces Multi-Sélection :**
- **Ctrl+clic** sur les éléments un par un pour ajouter à la sélection
- Faites glisser la boîte de sélection pour sélectionner tout dedans
- **Édition → Tout Sélectionner** (Ctrl+A) pour le diagramme entier
- **Édition → Sélectionner** → par type (sélectionner tous les commutateurs, tous les moteurs, etc.)

**Copie Intelligente :**
1. Sélectionnez l'élément (les éléments)
2. **Ctrl+C** pour copier
3. **Ctrl+V** pour coller (apparaît décalé)
4. **Faites glisser à la position** (décalé aide à éviter le chevauchement)
5. Répétez Ctrl+V pour plusieurs copies

**Astuce de Duplication :**
- Sélectionnez l'élément
- **Édition → Dupliquer** (ou utilisez le menu)
- La nouvelle copie est placée à proximité
- Moyen rapide d'éviter le positionnement manuel

---

## Organisation et Navigation

### Maîtriser les Grands Projets

**Stratégie Folio :**
- **Un folio par section majeure :** Distribution d'Énergie, Contrôle du Moteur, Sorties, Sécurité, etc.
- **Nommage clair :** "01-Distribution d'Énergie", "02-Contrôle du Moteur", "03-Sécurité"
- **Références croisées :** Utilisez xref automatique pour les connexions inter-folios

**Conventions de Nommage** (Meilleures Pratiques) :

Pour les **Éléments :**
- Utilisez des **désignateurs de référence :** S1, S2, R1, M1, U1 (commutateur, relais, moteur, IC)
- Aide à identifier les composants dans les listes de matériaux
- Facilite le dépannage

Pour les **Fils :**
- Utilisez les **noms de signal :** "Activé", "Feedback_Vitesse", "Alarme"
- Propriétés électriques : "24V", "GND", "Signal"
- Améliore la lisibilité et la documentation

**Organisation Hiérarchique :**
- Niveau 1 : Folio unique (projets simples)
- Niveau 2 : 3-5 folios (projets moyens)
- Niveau 3 : 10+ folios (diviser en plusieurs fichiers)

### Naviguer Comme un Pro

**Raccourcis de Zoom :**
- **Touche + :** Agrandir
- **Touche - :** Réduire
- **Ctrl+0** (Cmd+0 Mac) : Adapter à la page
- **Molette de souris :** Contrôle de zoom fin
- **Ctrl+Scroll :** Zoom précis

**Astuces de Panoramique :**
- Maintenez **Espace + Faites glisser** pour faire un panoramique sans sélectionner
- **Bouton de souris central** faire glisser pour faire un panoramique
- **Touches fléchées** décaler la vue (quand rien n'est sélectionné)

**Navigation Rapide :**
- **Panneau Projet** (gauche) : Cliquez sur folio pour y sauter
- **Touche Tab :** Cycler les folios (si disponible)
- **Affichage → Aller À** (si disponible) : Sauter à un folio spécifique

### Codage Couleur pour la Clarté

**Utilisez les Couleurs de Fil Intelligemment :**
- **Rouge** → Alimentation/Phase
- **Bleu/Vert** → Neutre/Terre
- **Jaune** → Sécurité/Panne
- **Gris** → Signaux/Contrôle
- Améliore la lisibilité en un coup d'œil

**Coloration des Éléments :**
- Clic droit sur l'élément → Propriétés
- Assigner les couleurs de fond/contour
- Grouper par fonction ou type
- Aide à distinguer les sections visuellement

---

## Créer de la Documentation Professionnelle

### Normes pour Schémas de Qualité

**Conformité des Normes IEC :**
- Utilisez les symboles IEC (inclus dans QET)
- Suivez la classification IEC 81346
- Taille de symbole et espacement cohérents
- Direction du flux de signal claire

**Bonnes Habitudes de Diagramme :**
1. **Une fonction par folio** — Plus facile à comprendre
2. **Flux logique** — De gauche à droite, de haut en bas
3. **Espacement cohérent** — Utiliser l'alignement de la grille
4. **Croisement minimal** — Réduire la complexité
5. **Étiquettes claires** — Chaque fil et élément

**Meilleures Pratiques d'Étiquetage :**

| Élément | Étiquette | Étiquette de Fil |
|---------|--------|-----------|
| Interrupteurs | S1, S2, S3 | "Activé", "Réinitialiser" |
| Relais | R1, R2 | "Alarme", "Déclenchement" |
| Moteurs | M1, M2 | "Exécution", "Arrêt" |
| Capteurs | B1, B2 (proximité) | "Capteur 1" |
| Alimentation | U1 (alimentation) | "24V", "GND", "Phase" |

### Générer Automatiquement de la Documentation

**Rapports Numérotés Automatiquement :**
1. **Projet → Rapports** → Nomenclature
2. Crée une liste d'éléments avec des comptes
3. Utile pour les listes de matériaux
4. Exporter vers le fichier ou imprimer

**Documentation du Conducteur :**
1. **Projet → Rapports** → Liste de Conducteurs
2. Liste toutes les connexions
3. Exporter pour la fabrication
4. Utile pour les techniciens de câblage

**Schémas de Numérotation :**
- **Éléments :** Numérotation automatique en S1, S2, R1, R2, etc.
- **Conducteurs :** Numérotation automatique L1, L2, L3, N, PE, etc.
- **Folios :** Utilisez un nommage cohérent : "Feuille 1 sur 10"

---

## Gestion Avancée des Éléments

### Créer une Bibliothèque d'Éléments Réutilisable

**Concevoir des Éléments Personnalisés :**
1. Identifier les motifs répétés dans votre travail
2. Créer en tant qu'éléments personnalisés (fichiers .elmt)
3. Définir les bornes pour les connexions
4. Ajouter des métadonnées (propriétés, informations)

**Exemples à Créer :**
- Blocs de sous-système complexes (unités de contrôleur)
- Composants standard de votre entreprise
- Symboles spécifiques à l'industrie non dans la bibliothèque
- Blocs de logique personnalisés ou de contrôle

**Partager Entre les Projets :**
- Enregistrer les fichiers .elmt dans un dossier partagé
- Les membres de l'équipe importent via le Panneau Éléments
- Maintient la cohérence
- Économise le temps sur les designs répétés

**Maintenir Votre Bibliothèque :**
- Version des éléments personnalisés
- Documenter ce que chacun fait
- Mettre à jour quand les normes changent
- Gardez des copies de sauvegarde

### Organiser les Collections

**Stratégie de Collection :**
- Grouper par fonction : Alimentation, Contrôle, Capteurs, etc.
- Grouper par fabricant pour les produits spécifiques
- Créer une bibliothèque standard de l'entreprise
- Ajouter "Favoris" pour les utilisation fréquente

**Accéder aux Éléments Communautaires :**
- Parcourir [Référentiel d'Éléments](https://github.com/qelectrotech/qelectrotech-elements)
- Télécharger et importer de nouveaux symboles
- Contribuer les vôtres
- Partager avec la communauté

---

## Performance et Optimisation

### Gérer les Diagrammes Grands et Complexes

**Pour 100+ Éléments :**
- **Désactiver l'affichage de la grille** (Affichage → Grille) si non nécessaire
- **Fermer les panneaux inutiles** (Affichage → Panneaux) pour libérer la mémoire
- **Zoomer dans la zone de travail** plutôt que la page entière
- **Diviser en folios multiples** si très grand

**Pour 500+ Éléments :**
- **Diviser en fichiers .qet séparés** au lieu d'un seul fichier massif
- **Utiliser des symboles simplifiés** (contour uniquement) dans les diagrammes de vue d'ensemble
- **Détail des sections complexes** dans des diagrammes séparés
- Améliore à la fois la performance et la lisibilité

**Conseils de Réactivité :**
- Enregistrer fréquemment (Ctrl+S) pour réduire la perte de données potentielle
- Ne pas annuler extrêmement loin ; peut ralentir la performance
- Fermer les fichiers que vous ne modifiez pas activement
- Redémarrer QET occasionnellement pour une mémoire fraîche

### Réduire la Taille du Fichier

**Techniques de Nettoyage :**
- **Supprimer les éléments inutilisés** (sélectionner, appuyer sur Supprimer)
- **Supprimer les fils supplémentaires** (nettoyer les anciens brouillons)
- **Consolider les symboles** (utiliser un symbole de bibliothèque au lieu de beaucoup)

**Économiser de l'Espace :**
- **Fichier → Enregistrer** (pas Enregistrer Sous) remplace le courant, efficace
- **Export PNG** pour archivage (plus petit que .qet si la taille compte)
- Compresser les fichiers .qet si stockage limité

---

## Workflows de Collaboration

### Gestion de Projets d'Équipe

**Partage Basique :**
1. Chaque membre de l'équipe travaille sur des **folios différents**
2. Enregistrer le fichier .qet sur un **lecteur réseau partagé**
3. Travailler en séquence (un à la fois) ou en parallèle (folios différents)
4. Fusionner manuellement les modifications si édition du même folio

**Intégration Git :**
1. **Initialiser Git** dans le répertoire du projet
2. Engager les fichiers .qet au référentiel
3. Chaque membre de l'équipe branche pour son travail
4. Fusionner via demande de tirage
5. Résoudre les conflits dans XML si nécessaire

**Meilleures Pratiques :**
- **Communiquer** qui travaille sur quoi
- **Enregistrer fréquemment** pour éviter les conflits
- **Utilisez les noms significatifs** pour les fichiers et les folios
- **Documenter les modifications** dans les messages de commit ou les notes

### Combiner le Travail de Plusieurs Contributeurs

**Fusion Manuelle :**
1. Ouvrir **Version A** du diagramme
2. Exporter des sections en tant que PNG/SVG
3. Ouvrir **Version B** (base)
4. Copier les éléments de Version A dans Version B
5. Résoudre les conflits (éléments chevauchants)

**Fusion Git :**
1. Les deux contributeurs poussent les branches
2. Créer une **demande de tirage** avec les modifications
3. Examiner les différences (diffs XML)
4. **Fusionner** quand prêt
5. Ajuster manuellement les conflits dans le fichier .qet résultant

---

## Workflows d'Export et de Sortie

### Génération Professionnelle de Documents

**Workflow PDF (Meilleur pour le Partage) :**
1. Assurez-vous que tous les folios sont terminés et étiquetés
2. **Fichier → Imprimer** ou **Export → PDF**
3. Configurer : échelle, couleur/N&B, marges
4. Générer PDF
5. Partager avec les clients, collaborateurs, installateurs

**Export SVG (Pour Édition) :**
1. **Fichier → Export → SVG**
2. Exporter au format vectoriel
3. Éditable dans Inkscape, Adobe Illustrator
4. Bon pour le raffinement ultérieur dans d'autres outils

**PNG/JPG (Pour Web/Documents) :**
1. **Fichier → Export → PNG** (ou JPG)
2. Choisir la résolution (PPP)
3. Bon pour intégré dans les documents, pages Web
4. Pas éditable mais partageable

**Export Multi-Format :**
1. Générer de la documentation en plusieurs formats
2. Utiliser PDF pour les documents officiels
3. Utiliser PNG pour l'intégration Web
4. Utiliser SVG pour édition future
5. Stratégie d'archivage

### Listes de Matériaux et Listes de Pièces

**Générer Automatiquement :**
1. **Projet → Rapports → Nomenclature**
2. Crée le compte et la liste de référence
3. Exporter vers **CSV** pour feuille de calcul
4. Utiliser pour l'achat, l'inventaire

**Workflow CSV :**
1. Exporter la nomenclature en tant que CSV
2. Ouvrir dans Excel/Google Sheets
3. Ajouter les informations du fournisseur, les coûts
4. Maintenir la liste des pièces dans la feuille de calcul
5. Référence pendant l'assemblage

---

## Techniques Avancées

### Utiliser les Champs de Texte Dynamiques

**Variables Disponibles :**
- **%id** — ID d'élément/référence
- **%label** — Étiquette d'élément
- **%comment** — Commentaire personnalisé
- **%author** — Auteur du projet
- **%date** — Date actuelle
- **%filename** — Nom du fichier

**Exemple :** Ajouter le texte "%date" au diagramme → affiche "2026-09-09"

### Maîtrise des Raccourcis Clavier

**Raccourcis Essentiels :**
| Action | Raccourci |
|--------|----------|
| Nouveau | Ctrl+N |
| Ouvrir | Ctrl+O |
| Enregistrer | Ctrl+S |
| Imprimer | Ctrl+P |
| Annuler | Ctrl+Z |
| Rétablir | Ctrl+Y |
| Sélectionner Tout | Ctrl+A |
| Copier | Ctrl+C |
| Coller | Ctrl+V |
| Supprimer | Suppr |
| Rotation | R |
| Zoom Avant | + |
| Zoom Arrière | - |
| Adapter à la Page | Ctrl+0 |

**Série Utilisateur Avancé :**
- Apprenez 5 raccourcis à la fois
- Pratiquez jusqu'à la mémoire musculaire
- Construire progressivement la vitesse
- Augmente considérablement la productivité

---

## Conseils de Dépannage

### Problèmes Courants et Solutions

**"Les fils ne se connecteront pas"**
- Assurez-vous que vous cliquez directement sur les bornes (petits points)
- Tous les points sur les symboles ne sont pas connectables
- Vérifiez la définition de l'élément pour l'emplacement des bornes

**"Les éléments ont l'air mauvais après la rotation"**
- Certains symboles ne sont pas symétriques
- Rotation avant de finaliser le placement si possible
- Ou utiliser un symbole plus simple et faire pivoter après

**"Le diagramme est lent"**
- Les grands projets (500+ éléments) peuvent traîner
- Diviser en plusieurs fichiers
- Fermer les panneaux inutiles
- Enregistrer et redémarrer QET

**"Travail perdu/fichier corrompu"**
- Auto-sauvegarde activée par défaut (vérifier Préférences)
- Récupérer de la sauvegarde auto-sauvegardée
- Garder les fichiers .qet sous contrôle de version
- Sauvegardes manuelles régulières recommandées

### Stratégies de Récupération

**Corruption de Fichier :**
1. Vérifier les fichiers de sauvegarde/auto-sauvegardés
2. Ouvrir .qet dans l'éditeur de texte (c'est XML)
3. Chercher la corruption évidente
4. Essayer d'ouvrir dans une version différente de QET

**Suppression Accidentelle :**
- Utiliser **Ctrl+Z** immédiatement après l'erreur
- L'historique d'annulation très profond (beaucoup de pas en arrière possible)
- Contrôle de version (.git) a l'historique complet

---

## Workflows Spécifiques à l'Industrie

### Systèmes de Contrôle Industriel

**Motif :**
1. Créer folio de distribution d'énergie
2. Créer folio du contrôleur/PLC
3. Créer folio des bornes E/S
4. Créer folio des capteurs/actionneurs
5. Utiliser des références croisées entre les folios
6. Générer une liste de câblage pour les techniciens

### Câblage Automobile

**Motif :**
1. Un folio par système majeur (moteur, feux, climatisation)
2. Étiqueter avec la jauge de fil (AWG)
3. Code couleur par normes
4. Exporter pour les instructions de fabrication/assemblage

### Automatisation Résidentielle

**Motif :**
1. Diagramme de distribution d'énergie
2. Diagramme de disposition des commutateurs/prises
3. Diagramme réseau/contrôle
4. Diagramme de connectivité des appareils
5. Générer pour l'électricien et le propriétaire

### Énergie Solaire/Renouvelable

**Motif :**
1. Génération d'énergie (panneaux, onduleurs)
2. Stockage par batterie (si applicable)
3. Distribution AC
4. Mise à la terre et sécurité
5. Comptage et surveillance

---

## Parcours d'Apprentissage

**Commencer Ici :**
1. **[Guide de Démarrage Rapide](quick_start_guide-FR)** — Compétences de base
2. **[Manuel Utilisateur](user_manual-FR)** — Toutes les fonctionnalités

**Développer les Compétences :**
3. Créer des projets simples (5-10 éléments)
4. Essayez les projets multi-folios
5. Apprendre l'export et les rapports
6. Créer des éléments personnalisés

**Master Advanced :**
7. Collaborer avec l'équipe
8. Créer des bibliothèques d'éléments
9. Automatiser la création de rapports
10. Développer des workflows pour votre industrie

---

## Ressources

- **[Manuel Utilisateur](user_manual-FR)** — Référence complète
- **[FAQ](faq-FR)** — Questions courantes
- **[Forum](https://forum.qelectrotech.org/)** — Posez à la communauté
- **[Tutoriels YouTube](https://www.youtube.com/user/scorpio8101/videos)** — Guides vidéo
- **[Exemples de Projets](https://download.qelectrotech.org/qet/schemas_pdf)** — Exemples réels

---

## Partagez Vos Conseils !

Trouvé un grand workflow ? Avez une technique à partager ?

→ **[Publier sur le Forum](https://forum.qelectrotech.org/)** pour partager vos conseils avec la communauté !

---

**[🌐 Choisir la Langue](languages)** — English · Français · Deutsch