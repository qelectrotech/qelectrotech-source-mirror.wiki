# Construire QElectroTech

Instructions pour construire QElectroTech à partir du code source.

## Prérequis

Avant de construire, assurez-vous d'avoir les bons outils et bibliothèques installés.

### Linux

**Ubuntu/Debian (20.04+) :**
```bash
sudo apt update
sudo apt install build-essential cmake git
sudo apt install qtbase5-dev qt5-qmake libqt5svg5-dev
sudo apt install qt5-image-formats-plugins  # Optionnel, pour support d'images
```

**Fedora/RHEL (25+) :**
```bash
sudo dnf groupinstall "Development Tools"
sudo dnf install cmake git qt5-qtbase-devel qt5-qmake qt5-qtsvg-devel
```

**Arch Linux :**
```bash
sudo pacman -S base-devel cmake git qt5-base qt5-svg qt5-tools
```

**Autres distributions :**
- Installer : `build-essential` (ou équivalent), `cmake`, `git`
- Installer paquets Qt5 dev : `qtbase5-dev`, `qt5-qmake`, `libqt5svg5-dev`
- Ou utiliser équivalents Qt6

### macOS

1. **Installer Xcode Command Line Tools :**
   ```bash
   xcode-select --install
   ```

2. **Installer dépendances via Homebrew :**
   ```bash
   brew install cmake git qt@5
   # ou pour Qt6 :
   brew install cmake git qt
   ```

3. **Définir chemin Qt** (si nécessaire) :
   ```bash
   export Qt5_DIR=$(brew --prefix qt@5)/lib/cmake/Qt5
   # ou pour Qt6 :
   export Qt_DIR=$(brew --prefix qt)/lib/cmake/Qt6
   ```

### Windows

**Option 1 : Visual Studio (Recommandé)**
1. Installer **Visual Studio Community** (gratuit)
   - Sélectionner "Desktop development with C++"
   - Inclut compilateur MSVC
2. Installer **CMake** depuis [cmake.org](https://cmake.org)
3. Installer **Qt5 ou Qt6** depuis [qt.io](https://qt.io)
   - Choisir "MSVC 2019 64-bit" (ou 2022)

**Option 2 : MinGW (Alternative)**
1. Installer **MinGW** avec support C++
2. Installer **CMake**
3. Installer **Qt5** (build MinGW)

**Option 3 : WSL (Windows Subsystem for Linux)**
1. Activer WSL2
2. Installer Ubuntu dans WSL
3. Suivre instructions Linux ci-dessus

### Git et Code Source

Cloner le référentiel avec sous-modules :
```bash
git clone --recursive https://github.com/qelectrotech/qelectrotech-source-mirror.git
cd qelectrotech-source-mirror
```

Le drapeau `--recursive` est important pour obtenir toutes les dépendances.

---

## Construire à Partir de la Source

### Étape 1 : Cloner le Référentiel

```bash
git clone https://github.com/qelectrotech/qelectrotech-source-mirror.git
cd qelectrotech-source-mirror
```

### Étape 2 : Configurer la Construction

```bash
mkdir build && cd build
cmake ..
```

### Étape 3 : Compiler

```bash
cmake --build . --config Release
```

Ou utiliser l'outil de construction de votre plateforme :

**Linux/macOS :**
```bash
make -j$(nproc)
```

**Windows (MSVC) :**
```bash
cmake --build . --config Release --parallel
```

### Étape 4 : Installer (Optionnel)

```bash
cmake --install .
```

Ou exécuter le binaire depuis le répertoire de construction.

---

## Variantes de Construction

### Construction de Débogage

```bash
cmake -DCMAKE_BUILD_TYPE=Debug ..
cmake --build .
```

### Avec AddressSanitizer (ASAN)

```bash
cmake -DCMAKE_CXX_FLAGS="-fsanitize=address" ..
cmake --build .
```

### Avec ThreadSanitizer (TSan)

```bash
cmake -DCMAKE_CXX_FLAGS="-fsanitize=thread" ..
cmake --build .
```

---

## Tests

### Exécuter les Tests

```bash
cd build
ctest
```

Ou exécuter avec verbosité :
```bash
ctest --verbose
```

---

## Dépannage

### Problème : CMake ne trouve pas Qt

**Solution :**
```bash
# Définir Qt5_DIR ou Qt_DIR manuellement
cmake -DQt5_DIR=/chemin/vers/qt5/lib/cmake/Qt5 ..
```

### Problème : Erreur de compilation "qt5/..."

**Solution :**
- Vérifiez que les paquets Qt5 dev sont installés
- Sur Linux : `sudo apt install qt5-qmake libqt5-dev`

### Problème : "Permission denied" sur Linux

**Solution :**
```bash
sudo chown -R $USER:$USER .
```

### Problème : Construisez très lent

**Solutions :**
- Utiliser Ninja à la place de Make : `cmake -GNinja ..`
- Augmenter parallélisation : `cmake --build . -j8`
- Utiliser ccache : `cmake -DCMAKE_CXX_COMPILER_LAUNCHER=ccache ..`

---

## Prochaines Étapes

Après avoir construit QET :

1. **Tester l'application :** `./qelectrotech` (ou exécutable Windows/macOS)
2. **Exécuter les tests :** `ctest`
3. **Lire le code :** Explorez le répertoire `sources/`
4. **Contribuer :** Voir **[Contribuer à QET](contributing-FR)**

---

## Ressources Supplémentaires

- **[Contributing Guide](contributing-FR)** — Comment contribuer du code
- **[Forum](https://forum.qelectrotech.org/)** — Obtenir de l'aide de la communauté
- **[GitHub Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Bugs et demandes de fonctionnalités
- **[CMake Documentation](https://cmake.org/cmake/help/latest/)** — Référence CMake

---

**[🌐 Choisir la Langue](languages)** — English · Français · Deutsch