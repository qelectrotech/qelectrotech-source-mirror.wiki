# Téléchargements et Installation

Obtenez QElectroTech sur votre système. Choisissez votre plateforme ci-dessous pour des instructions spécifiques.

---

## Liens Rapides

- **Windows:** [Télécharger le Programme d'Installation](#windows)
- **macOS:** [Télécharger le Package](#macos)
- **Linux:** [Gestionnaire de Paquets ou AppImage](#linux)
- **Tous les Téléchargements:** [qelectrotech.org/downloads](https://qelectrotech.org/downloads/)

---

## Configuration Système Requise

### Exigences Minimales

- **RAM:** 512 Mo (1 Go recommandé)
- **Espace Disque:** 100 Mo gratuit
- **Internet:** Requis pour le premier téléchargement, facultatif pour l'utilisation hors ligne

### Systèmes d'Exploitation Pris en Charge

- **Windows:** Windows 7 ou version ultérieure (32 bits ou 64 bits)
- **macOS:** macOS 10.12 ou version ultérieure
- **Linux:** Ubuntu 18.04+, Fedora 25+, Debian, Arch, et autres distributions

---

## Windows

### Option 1 : Programme d'Installation (Recommandé)

**Le moyen le plus simple de commencer.**

1. **Téléchargez** le programme d'installation Windows depuis [qelectrotech.org/downloads](https://qelectrotech.org/downloads/)
   - Cherchez : `qelectrotech-0.100-setup.exe` ou similaire

2. **Exécutez le programme d'installation :**
   - Double-cliquez sur le fichier `.exe`
   - Cliquez sur "Suivant" dans l'assistant de configuration
   - Choisissez l'emplacement d'installation (par défaut c'est bien)
   - Cliquez sur "Installer"

3. **Lancez QElectroTech :**
   - Après l'installation, la case à cocher "Lancer QET" s'affiche → cliquez dessus
   - Ou trouvez dans **Menu Démarrer** → cherchez "QElectroTech"
   - Ou double-cliquez sur le raccourci bureau (s'il est créé)

**Premier Lancement :**
- L'application lance avec un écran de bienvenue
- Fichier → Nouveau Projet pour commencer
- Voir **[Guide de Démarrage Rapide](quick_start_guide-FR)** pour le premier diagramme

### Option 2 : Version Portable

**Aucune installation requise ; exécutez à partir d'un dossier ou clé USB.**

1. **Téléchargez** la version portable ZIP depuis la page de téléchargements
2. **Extrayez** le fichier ZIP dans un dossier
3. **Exécutez** `QElectroTech.exe` directement depuis le dossier
4. Aucune modification du registre ; sûr à exécuter à partir d'une clé USB

### Option 3 : Microsoft Store

**Si disponible dans votre région.**

1. Ouvrez **Microsoft Store**
2. Cherchez "QElectroTech"
3. Cliquez sur "Installer"
4. Lancez depuis le Menu Démarrer ou la grille d'applications

---

## macOS

### Option 1 : Package DMG (Recommandé)

**Méthode d'installation standard macOS.**

1. **Téléchargez** le package macOS depuis [qelectrotech.org/downloads](https://qelectrotech.org/downloads/)
   - Cherchez : `qelectrotech-0.100.dmg` ou similaire

2. **Montez le DMG :**
   - Double-cliquez sur le fichier `.dmg`
   - Une fenêtre s'ouvre montrant l'application

3. **Installez :**
   - Faites glisser l'icône **QElectroTech** vers le dossier **Applications**
   - (Ou double-cliquez pour exécuter directement à partir du DMG)

4. **Lancez :**
   - Ouvrez le dossier **Applications**
   - Double-cliquez sur **QElectroTech**
   - (Peut demander de confirmer le premier lancement ; cliquez sur "Ouvrir")

5. **Accès Facile :**
   - Faites glisser QElectroTech depuis Applications vers le **Dock** pour un accès rapide
   - Ou utilisez **Launchpad** pour lancer

**Premier Lancement :**
- L'application lance avec un écran de bienvenue
- Fichier → Nouveau Projet pour commencer

### Option 2 : Homebrew

**Si vous avez Homebrew installé.**

```bash
brew install qelectrotech
qelectrotech
```

### Option 3 : AppImage

**Version portable ; aucune installation requise.**

1. Téléchargez le fichier `.AppImage` depuis la page de téléchargements
2. Rendez exécutable :
   ```bash
   chmod +x QElectroTech-*.AppImage
   ```
3. Exécutez :
   ```bash
   ./QElectroTech-*.AppImage
   ```

---

## Linux

### Option 1 : Gestionnaire de Paquets (Le Plus Facile)

**Ubuntu/Debian :**
```bash
sudo apt update
sudo apt install qelectrotech
qelectrotech
```

**Fedora/RHEL :**
```bash
sudo dnf install qelectrotech
qelectrotech
```

**Arch Linux :**
```bash
sudo pacman -S qelectrotech
qelectrotech
```

**Autres distributions :**
- Cherchez "qelectrotech" dans votre gestionnaire de paquets
- Ou utilisez Flatpak/Snap (ci-dessous)

### Option 2 : Flatpak

**Paquet Linux universel ; fonctionne sur la plupart des distributions.**

1. **Installez Flatpak** (s'il n'est pas déjà installé) :
   ```bash
   # Ubuntu/Debian
   sudo apt install flatpak
   
   # Fedora
   sudo dnf install flatpak
   ```

2. **Installez QElectroTech :**
   ```bash
   flatpak install org.qelectrotech.QElectroTech
   ```

3. **Exécutez :**
   ```bash
   flatpak run org.qelectrotech.QElectroTech
   ```

   Ou lancez à partir de votre menu d'applications

### Option 3 : Snap

**Si vous avez Snap installé :**

```bash
sudo snap install qelectrotech
qelectrotech
```

### Option 4 : AppImage

**Aucune installation requise ; exécutable portable.**

1. **Téléchargez** `.AppImage` depuis [qelectrotech.org/downloads](https://qelectrotech.org/downloads/)

2. **Rendez exécutable :**
   ```bash
   chmod +x QElectroTech-*.AppImage
   ```

3. **Exécutez :**
   ```bash
   ./QElectroTech-*.AppImage
   ```

   Ou double-cliquez dans le gestionnaire de fichiers

### Option 5 : Compiler à Partir de la Source

**Pour les développeurs ou si aucun paquet n'est disponible :**

Voir **[Construire QET](building)** pour les instructions de compilation détaillées.

---

## Premier Lancement : Prise en Main

### Après Installation

1. **Lancez QElectroTech**
   - Windows : Menu Démarrer → QElectroTech
   - macOS : Applications → QElectroTech
   - Linux : Menu Applications ou commande `qelectrotech`

2. **L'écran initial s'affiche :**
   - Dialogue de bienvenue ou fenêtre vierge
   - Prêt à créer votre premier projet

3. **Créez votre premier projet :**
   - **Fichier → Nouveau Projet**
   - Choisissez la taille de page (A4 c'est bien)
   - Cliquez sur **OK**
   - Un diagramme vierge s'affiche

4. **Commencez à dessiner :**
   - Panneau Éléments sur la droite : cherchez "interrupteur"
   - Faites glisser l'élément sur le canevas
   - Ajoutez d'autres éléments
   - Dessinez les fils pour les connecter
   - Double-cliquez pour ajouter des étiquettes

5. **Enregistrez votre travail :**
   - **Fichier → Enregistrer** (Ctrl+S)
   - Choisissez l'emplacement et le nom de fichier
   - Enregistré en format `.qet`

### Prochaines Étapes

- **[Guide de Démarrage Rapide](quick_start_guide-FR)** — Tutoriel de 10 minutes
- **[Manuel Utilisateur](user_manual)** — Référence complète des fonctionnalités
- **[FAQ](faq)** — Questions courantes
- **[Forum](https://forum.qelectrotech.org/)** — Demandez à la communauté

---

## Dépannage

### "L'application ne démarre pas"

**Windows :**
- Essayez de l'exécuter en tant qu'administrateur
- Assurez-vous que .NET Framework est installé
- Vérifiez les mises à jour Windows

**macOS :**
- Confirmez "Ouvrir" au premier lancement
- Vérifiez que l'application s'est téléchargée entièrement
- Essayez de vider la Corbeille et de réinstaller

**Linux :**
- Assurez-vous que toutes les dépendances sont installées : `sudo apt install libqt5gui5 libqt5svg5`
- Essayez : `qelectrotech --version` pour vérifier l'installation
- Vérifiez les permissions de fichier

### "Dépendances manquantes"

**Ubuntu/Debian :**
```bash
sudo apt install libqt5gui5 libqt5svg5 qt5-image-formats-plugins
```

**Fedora :**
```bash
sudo dnf install qt5-qtbase qt5-qtsvg
```

### "Lenteur ou décalage"

- Assurez-vous que 1 Go de RAM est disponible
- Fermez les autres applications
- Désactivez les effets visuels si nécessaire
- Mettez à jour les pilotes graphiques

### "Impossible d'enregistrer les fichiers"

- Assurez-vous d'avoir les permissions d'écriture sur le dossier
- Essayez d'enregistrer dans le dossier Documents
- Vérifiez l'espace disque disponible

### Vous avez toujours des problèmes ?

- **[FAQ](faq)** — Consultez les questions courantes
- **[Forum](https://forum.qelectrotech.org/)** — Demandez à la communauté
- **[Problèmes GitHub](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Signalez les bugs

---

## Maintenir QElectroTech à Jour

### Vérifier les Mises à Jour

**Windows/macOS :**
- **Aide → Vérifier les mises à jour** (si disponible)
- Ou téléchargez la dernière version depuis le site web

**Linux :**
- Le gestionnaire de paquets gère les mises à jour automatiquement
- Ou : `sudo apt upgrade qelectrotech`

### Mettre à Jour vers la Dernière Version

**Windows :**
- Téléchargez le dernier programme d'installation et exécutez-le

**macOS :**
- Téléchargez le dernier DMG et remplacez l'application

**Linux (apt) :**
```bash
sudo apt update
sudo apt upgrade qelectrotech
```

**Flatpak :**
```bash
flatpak update org.qelectrotech.QElectroTech
```

**Snap :**
```bash
sudo snap refresh qelectrotech
```

---

## Portable vs Installé

### Quand Utiliser Portable

- ✅ Exécution à partir d'une clé USB
- ✅ Aucun droit administrateur sur l'ordinateur
- ✅ Installation temporaire
- ✅ Essai avant installation complète
- ✅ Versions multiples

### Quand Utiliser L'Installation

- ✅ Installation permanente
- ✅ Raccourcis du Menu Démarrer souhaités
- ✅ Intégration système
- ✅ Mises à jour plus faciles
- ✅ Utilisation normale

---

## Désinstaller QElectroTech

### Windows

- **Panneau de Contrôle** → **Programmes** → **Désinstaller un Programme**
- Trouvez QElectroTech → Cliquez sur **Désinstaller**
- Suivez les invites

### macOS

- Ouvrez le dossier **Applications**
- Faites glisser **QElectroTech** vers la **Corbeille**
- Videz la Corbeille
- Facultatif : Supprimez les préférences :
  ```bash
  rm -rf ~/.config/qelectrotech
  ```

### Linux (apt)

```bash
sudo apt remove qelectrotech
sudo apt autoremove  # Facultatif : supprimer les dépendances
```

### Flatpak

```bash
flatpak uninstall org.qelectrotech.QElectroTech
```

### Snap

```bash
sudo snap remove qelectrotech
```

---

## Besoin d'Aide ?

- **[Guide de Démarrage Rapide](quick_start_guide-FR)** — Commencez rapidement
- **[FAQ](faq)** — Questions courantes d'installation
- **[Forum](https://forum.qelectrotech.org/)** — Demandez à la communauté
- **[Communauté](community)** — Trouver les canaux de support

---

## Télécharger Maintenant

**Prêt à commencer ?**

→ **[Télécharger QElectroTech](https://qelectrotech.org/downloads/)**

Ou choisissez votre plateforme ci-dessus pour les instructions détaillées !

---

**[🌐 Choisir la Langue](languages)** — English · Français · Deutsch