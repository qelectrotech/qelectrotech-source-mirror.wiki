# Guide de Démarrage Rapide

Commencez avec QElectroTech et créez votre premier diagramme électrique en 10 minutes.

## Étape 1 : Télécharger et Installer

### Windows

1. Visitez **[qelectrotech.org/downloads](https://qelectrotech.org/downloads/)**
2. Téléchargez l'installateur Windows
3. Exécutez l'installateur et suivez les invites
4. Lancez QElectroTech depuis le menu Démarrer

### macOS

1. Visitez **[qelectrotech.org/downloads](https://qelectrotech.org/downloads/)**
2. Téléchargez le package macOS
3. Ouvrez le fichier .dmg
4. Faites glisser QElectroTech vers Applications
5. Lancez depuis Applications

### Linux

**Ubuntu/Debian :**
```bash
sudo apt update
sudo apt install qelectrotech
```

**Fedora :**
```bash
sudo dnf install qelectrotech
```

**Arch Linux :**
```bash
sudo pacman -S qelectrotech
```

---

## Étape 2 : Lancer et Créer Votre Projet

1. **Ouvrez QElectroTech** — L'application démarre avec un écran de bienvenue
2. Cliquez sur **Fichier → Nouveau Projet**
3. **Choisissez vos paramètres :**
   - **Taille de Page :** A4 (ou A3 pour les plus grands diagrammes)
   - **Orientation :** Portrait ou Paysage
   - Cliquez sur **OK**
4. QElectroTech s'ouvre avec un diagramme vierge prêt à travailler

---

## Étape 3 : Familiarisez-vous avec l'Interface

Votre espace de travail a plusieurs zones clés :

- **Côté gauche :** Panneau de projet (pages/folios)
- **Centre :** Canevas de dessin (où vous créez)
- **Côté droit :** Panneau des éléments (symboles et composants)
- **Haut :** Barre d'outils avec les outils de dessin
- **Bas :** Barre d'état affichant les informations

### Boutons Clés de la Barre d'Outils

- **Outil de Sélection** (flèche) — Sélectionner et déplacer les éléments
- **Outil Fil** (éclair) — Dessiner les connexions
- **Outil Texte** (A) — Ajouter des étiquettes et du texte
- **Contrôles de Zoom** — Agrandir/réduire la vue

---

## Étape 4 : Ajouter Votre Premier Élément

1. Regardez le **Panneau des Éléments** sur la droite
2. **Cherchez un élément :**
   - Tapez "interrupteur" dans la case de recherche, ou
   - Parcourez les catégories comme "03_Contrôle" ou "10_Électrique"
3. **Faites glisser l'élément** sur votre canevas
4. **Ajoutez plus d'éléments** pour construire votre circuit :
   - Ajoutez une source d'alimentation (batterie ou symbole AC)
   - Ajoutez un interrupteur
   - Ajoutez une lampe ou une charge
   - Arrangez-les en ligne

**Conseil :** Cliquez avec le bouton droit sur un élément pour le faire tourner de 90°, le retourner ou accéder aux propriétés.

---

## Étape 5 : Dessiner les Fils pour Connecter les Éléments

1. Cliquez sur l'**Outil Fil** dans la barre d'outils (ressemble à un éclair)
2. **Cliquez sur une borne** (le petit cercle/point sur les points de connexion des éléments)
3. **Bougez la souris** vers la borne du prochain élément
4. **Cliquez à nouveau** pour terminer la connexion du fil
5. Le fil est dessiné automatiquement entre les deux points

**Conseils de Connexion :**
- Les fils ne se connectent qu'aux bornes (petits points sur les éléments)
- Vous pouvez créer des fils multi-segments en cliquant plusieurs fois
- Appuyez sur **Échap** pour annuler le dessin du fil

---

## Étape 6 : Ajouter des Étiquettes et du Texte

### Étiqueter un Fil (par exemple, nom du signal, tension)

1. **Double-cliquez sur le fil**
2. Tapez votre étiquette (par exemple, "L1", "GND", "Signal_A")
3. Appuyez sur **Entrée**

### Étiqueter un Élément (par exemple, numéro de référence)

1. **Double-cliquez sur un élément**
2. Tapez un numéro de référence (par exemple, "S1", "R1", "U1")
3. Appuyez sur **Entrée**

### Ajouter du Texte Libre

1. Cliquez sur l'**Outil Texte** dans la barre d'outils
2. Cliquez sur le canevas où vous voulez le texte
3. Tapez votre texte
4. Cliquez ailleurs pour terminer

---

## Étape 7 : Enregistrer Votre Travail

1. Cliquez sur **Fichier → Enregistrer** (ou appuyez sur Ctrl+S)
2. **Choisissez un emplacement** sur votre ordinateur
3. **Entrez un nom de fichier** (par exemple, "mon_premier_circuit")
4. QElectroTech enregistre votre projet en tant que fichier `.qet`
5. Votre fichier est enregistré et peut être réouvert à tout moment

---

## Votre Premier Circuit Terminé ! 🎉

Vous avez maintenant un diagramme électrique de base montrant :
- ✅ Éléments (composants)
- ✅ Fils (connexions)
- ✅ Étiquettes (identification)

### Prochaines Étapes

**En Savoir Plus :**
- Explorez le **[Manuel Utilisateur](user_manual)** pour toutes les fonctionnalités
- Consultez **[Conseils et Astuces](tips_and_tricks)** pour les techniques avancées
- Parcourez **[Fonctionnalités](features)** pour voir ce que QET peut faire

**Créer Plus :**
- Ajoutez plus de folios (pages) à votre projet via **Projet → Nouveau Folio**
- Créez des schémas électriques multi-pages
- Exportez en PDF, PNG ou SVG

**Personnaliser :**
- Changez les couleurs et les styles des fils (clic droit sur le fil → propriétés)
- Ajustez les propriétés des éléments
- Utilisez les fonctionnalités de grille et d'accrochage pour l'alignement

**Partager et Collaborer :**
- Exportez les diagrammes en PDF ou PNG pour partager
- Enregistrez les fichiers .qet pour partager avec des collègues
- Utilisez le contrôle de version (Git) pour les projets d'équipe

---

## Tâches Courantes Pour la Première Fois

### "Comment puis-je annuler une erreur ?"
Appuyez sur **Ctrl+Z** (ou Cmd+Z sur Mac) pour annuler. Répétez pour annuler plusieurs étapes.

### "Comment zoomer entrée/sortie ?"
- **Zoom avant :** Molette vers le haut, ou appuyez sur **+**
- **Zoom arrière :** Molette vers le bas, ou appuyez sur **-**
- **Adapter à la page :** Appuyez sur **Ctrl+0** (ou Cmd+0 sur Mac)

### "Comment faire tourner un élément ?"
Cliquez avec le bouton droit sur l'élément et choisissez **Tourner de 90°**, ou sélectionnez-le et appuyez sur **R**.

### "Comment supprimer quelque chose ?"
Sélectionnez-le et appuyez sur **Suppr**, ou cliquez avec le bouton droit et choisissez **Supprimer**.

### "Comment trouver un composant spécifique ?"
Utilisez la **case de recherche** dans le panneau des éléments sur la droite. Tapez le nom ou le numéro du composant.

---

## Obtenir de l'Aide

- **[FAQ](faq)** — Réponses rapides aux questions courantes
- **[Manuel Utilisateur](user_manual)** — Documentation complète des fonctionnalités
- **[Forum](https://forum.qelectrotech.org/)** — Posez des questions à la communauté (très réactif !)
- **[Problèmes GitHub](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Signalez les bugs

---

## Prêt à En Savoir Plus ?

Vous avez appris les bases ! Maintenant explorez :
- **[Manuel Utilisateur](user_manual)** — Plongée profonde dans les fonctionnalités
- **[Conseils et Astuces](tips_and_tricks)** — Flux de travail avancés
- **[Créer des Éléments Personnalisés](elements_XML)** — Construire vos propres symboles

---

**[🌐 Sélectionner la Langue](languages)** — English · Français · Deutsch