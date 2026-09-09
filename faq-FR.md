# Questions Fréquemment Posées

Réponses rapides aux questions courantes sur QElectroTech.

## Installation et Configuration

### Q : Où puis-je télécharger QElectroTech ?

**R :** Visitez **[qelectrotech.org/downloads](https://qelectrotech.org/downloads/)** pour :
- Programme d'installation Windows (.exe, .msi)
- Package macOS (.dmg)
- Paquets Linux AppImage, Flatpak, Snap
- Code source pour compilation

**Ou installez via gestionnaire de paquets :**
- **Ubuntu/Debian :** `sudo apt install qelectrotech`
- **Fedora :** `sudo dnf install qelectrotech`
- **Arch :** `sudo pacman -S qelectrotech`

### Q : Quelles sont la configuration système requise ?

**R :** Configuration minimale :
- **Windows :** Windows 7 ou version ultérieure (32 bits ou 64 bits)
- **macOS :** macOS 10.12 ou version ultérieure
- **Linux :** Distribution compatible Qt5 (Ubuntu 18.04+, Fedora 25+, etc.)
- **RAM :** 512 Mo (1 Go recommandé)
- **Disque :** 100 Mo pour l'installation

### Q : Comment désinstaller QElectroTech ?

**R :**
- **Windows :** Panneau de Contrôle → Programmes → Désinstaller
- **macOS :** Faites glisser Applications vers Corbeille, videz
- **Linux (apt) :** `sudo apt remove qelectrotech`
- **Flatpak :** `flatpak uninstall org.qelectrotech.QElectroTech`

### Q : QElectroTech est-il gratuit ?

**R :** Oui ! Complètement gratuit et open-source :
- **Licence :** GNU GPL v2 (logiciel libre)
- **Code source :** Publiquement disponible sur GitHub
- **Pas de coût :** Aucun frais de licence, abonnement ou restrictions
- **Légal :** Peut être utilisé pour des projets personnels, éducatifs et commerciaux

Voir **[Licence](license)** pour plus de détails.

---

## Prise en Main

### Q : Je viens d'installer QET. Comment créer mon premier diagramme ?

**R :** Suivez le **[Guide de Démarrage Rapide](quick_start_guide-FR)** pour un tutoriel étape par étape. Vous allez :
1. Créer un nouveau projet
2. Ajouter des éléments de la bibliothèque
3. Les connecter avec des fils
4. Ajouter des étiquettes
5. Enregistrer votre travail

Prend environ 10 minutes !

### Q : Comment ajouter des éléments à mon diagramme ?

**R :**
1. Trouvez le **Panneau des Éléments** sur la droite
2. **Cherchez :** Tapez dans la case de recherche (ex : "interrupteur")
3. **Parcourez :** Développez les catégories (Contrôle, Électrique, etc.)
4. **Faites glisser :** Cliquez et faites glisser l'élément sur le canevas
5. **Placez :** Relâchez pour placer ; faites glisser à nouveau pour une autre copie

**Conseils :**
- Parcourez par catégorie si vous ne connaissez pas le nom
- Double-cliquez sur le nom de la catégorie pour la développer
- Cliquez droit sur l'élément pour rotation/retournement

### Q : Comment connecter des éléments avec des fils ?

**R :**
1. Cliquez sur l'**Outil Fil** dans la barre d'outils (icône éclair)
2. **Cliquez sur une borne** (petit point/cercle sur le bord de l'élément)
3. Bougez la souris vers la borne du prochain élément
4. **Cliquez à nouveau** pour terminer la connexion
5. Le fil est tracé automatiquement

**Important :** Cliquez uniquement sur les bornes (points de connexion). Les fils ne se connectent qu'à ces points.

### Q : Comment ajouter des étiquettes aux fils et aux éléments ?

**R :**
1. **Double-cliquez** sur le fil ou l'élément
2. **Tapez votre étiquette :**
   - Fil : "L1", "Signal_A", "24V"
   - Élément : "S1", "R1", "M1"
3. Appuyez sur **Entrée**

L'étiquette apparaît maintenant sur l'objet.

### Q : Puis-je annuler les erreurs ?

**R :** Oui !
- **Ctrl+Z** (Windows/Linux) ou **Cmd+Z** (macOS) — annuler
- **Ctrl+Y** ou **Ctrl+Shift+Z** (macOS) — refaire
- Vous pouvez annuler plusieurs étapes en appuyant plusieurs fois

---

## Création et Enregistrement des Diagrammes

### Q : Quel format de fichier QElectroTech utilise-t-il ?

**R :**
- **Projets :** fichiers `.qet` (basés sur XML, lisibles)
- **Éléments :** fichiers `.elmt` (format XML pour les symboles personnalisés)
- Les deux sont des fichiers texte, consultables dans n'importe quel éditeur de texte

Voir **[Structure XML du Projet](project_XML)** et **[Structure XML des Éléments](elements_XML)** pour les détails techniques.

### Q : Puis-je ouvrir des fichiers QET dans d'autres logiciels ?

**R :** Partiellement :
- `.qet` et `.elmt` sont en XML, donc les éditeurs de texte peuvent les afficher/éditer
- Pour les logiciels de CAO : exportez en DXF ou SVG pour compatibilité
- Pour la documentation : exportez en PDF ou PNG

Voir **[Manuel Utilisateur → Export et Impression](user_manual)** pour les options.

### Q : Comment exporter mon diagramme ?

**R :**
1. **Fichier → Exporter** (ou cliquez droit sur projet/folio)
2. Choisissez le format :
   - **PDF** — Meilleur pour partager/imprimer
   - **PNG** — Format image pour web/documents
   - **SVG** — Format vectoriel, éditable
   - **DXF** — Format CAO
3. Choisissez l'emplacement et le nom de fichier
4. Cliquez sur Exporter

### Q : Comment imprimer mon diagramme ?

**R :**
1. **Fichier → Imprimer** (Ctrl+P)
2. **Configurez :**
   - Couleur ou noir et blanc
   - Taille de page et orientation
   - Mise à l'échelle (adapter à la page, taille réelle, etc.)
3. Imprimez vers imprimante ou PDF
4. Pour multi-page : définissez d'abord la mise en page du folio

### Q : Comment enregistrer mon projet ?

**R :**
- **Fichier → Enregistrer** (Ctrl+S) — Enregistrer les modifications actuelles
- **Fichier → Enregistrer Sous** — Enregistrer avec un nouveau nom
- **Auto-sauvegarde :** Activée par défaut (toutes les quelques minutes)
- Les projets s'enregistrent au format `.qet`

---

## Projets et Organisation

### Q : Comment créer plusieurs diagrammes dans un projet ?

**R :**
1. **Cliquez droit dans le Panneau Projet** (côté gauche)
2. **Nouveau Folio** (un folio = une page/diagramme)
3. Choisissez le type de folio (Monofilaire, Multifilaire, etc.)
4. Entrez le titre
5. Nouveau diagramme prêt à éditer

**Organisez :**
- Faites glisser les folios pour les réorganiser
- Cliquez droit pour renommer/propriétés

### Q : Comment organiser un grand projet ?

**R :** Bonnes pratiques :
- **Groupez par fonction :** Alimentation, Contrôle, Sécurité, etc.
- **Nommez clairement :** "Alimentation Principale", "Logique Contrôle", "Sorties", etc.
- **Utilisez plusieurs folios :** Un par section majeure
- **Étiquetage cohérent :** Utilisez des désignateurs de référence (S1, R1, etc.)

Voir **[Conseils et Astuces](tips_and_tricks)** pour les stratégies d'organisation avancées.

### Q : Puis-je partager les projets avec d'autres utilisateurs QET ?

**R :** Oui !
- **Email des fichiers .qet** — Portable, autonome
- **Stockage cloud :** Dropbox, Google Drive, etc.
- **Contrôle de version :** Poussez vers le repo Git, collaborez
- **Lecteur réseau :** Partagez sur le réseau d'entreprise

**Remarque :** Les deux utilisateurs ont besoin de QET installé pour éditer. D'autres peuvent afficher via l'export PDF.

---

## Éléments et Bibliothèques

### Q : Où sont tous les éléments disponibles ?

**R :** Dans le **Panneau des Éléments** (côté droit) :
- **Bibliothèque intégrée :** 8 000+ symboles inclus
- **Cherchez :** Tapez le nom ou le numéro du composant
- **Parcourez :** Développez les catégories pour différents types
- **Communauté :** Éléments supplémentaires sur [qelectrotech.org/elements](https://qelectrotech.org/)

### Q : Puis-je créer des éléments personnalisés ?

**R :** Oui ! Voir **[Créer des Éléments](elements_XML)** pour les instructions détaillées pour :
- Concevoir les graphiques de l'élément
- Définir les bornes de connexion
- Créer les métadonnées
- Empaqueter pour partager

---

## Besoin d'Aide ?

**Ressources :**
- **[Guide de Démarrage Rapide](quick_start_guide-FR)** — Démarrer rapidement
- **[Manuel Utilisateur](user_manual)** — Documentation complète
- **[Conseils et Astuces](tips_and_tricks)** — Workflows avancés
- **[Forum](https://forum.qelectrotech.org/)** — Demandez à la communauté (très réactif !)
- **[Problèmes GitHub](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Signalez les bugs

---

**[🌐 Choisir la Langue](languages)** — English · Français · Deutsch