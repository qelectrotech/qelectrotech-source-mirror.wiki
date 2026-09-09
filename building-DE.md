# QElectroTech Erstellen

Anweisungen zum Erstellen von QElectroTech aus Quellcode.

## Voraussetzungen

Stellen Sie vor dem Erstellen sicher, dass Sie die richtigen Tools und Bibliotheken installiert haben.

### Linux

**Ubuntu/Debian (20.04+) :**
```bash
sudo apt update
sudo apt install build-essential cmake git
sudo apt install qtbase5-dev qt5-qmake libqt5svg5-dev
sudo apt install qt5-image-formats-plugins  # Optional, für Bildunterstützung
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

**Andere Distributionen :**
- Installieren : `build-essential` (oder Äquivalent), `cmake`, `git`
- Qt5 Dev-Pakete installieren : `qtbase5-dev`, `qt5-qmake`, `libqt5svg5-dev`
- Oder Qt6-Äquivalente verwenden

### macOS

1. **Installieren Sie Xcode Command Line Tools :**
   ```bash
   xcode-select --install
   ```

2. **Installieren Sie Abhängigkeiten via Homebrew :**
   ```bash
   brew install cmake git qt@5
   # oder für Qt6 :
   brew install cmake git qt
   ```

3. **Setzen Sie Qt-Pfad** (wenn nötig) :
   ```bash
   export Qt5_DIR=$(brew --prefix qt@5)/lib/cmake/Qt5
   # oder für Qt6 :
   export Qt_DIR=$(brew --prefix qt)/lib/cmake/Qt6
   ```

### Windows

**Option 1 : Visual Studio (Empfohlen)**
1. Installieren Sie **Visual Studio Community** (kostenlos)
   - Wählen Sie "Desktop development with C++"
   - Enthält MSVC-Compiler
2. Installieren Sie **CMake** von [cmake.org](https://cmake.org)
3. Installieren Sie **Qt5 oder Qt6** von [qt.io](https://qt.io)
   - Wählen Sie "MSVC 2019 64-bit" (oder 2022)

**Option 2 : MinGW (Alternative)**
1. Installieren Sie **MinGW** mit C++-Unterstützung
2. Installieren Sie **CMake**
3. Installieren Sie **Qt5** (MinGW-Build)

**Option 3 : WSL (Windows Subsystem for Linux)**
1. Aktivieren Sie WSL2
2. Installieren Sie Ubuntu in WSL
3. Folgen Sie Linux-Anweisungen oben

### Git und Quellcode

Klonen Sie das Repository mit Submodulen :
```bash
git clone --recursive https://github.com/qelectrotech/qelectrotech-source-mirror.git
cd qelectrotech-source-mirror
```

Die `--recursive`-Flagge ist wichtig um alle Abhängigkeiten zu erhalten.

---

## Aus Quelle Erstellen

### Schritt 1 : Repository Klonen

```bash
git clone https://github.com/qelectrotech/qelectrotech-source-mirror.git
cd qelectrotech-source-mirror
```

### Schritt 2 : Build Konfigurieren

```bash
mkdir build && cd build
cmake ..
```

### Schritt 3 : Kompilieren

```bash
cmake --build . --config Release
```

Oder verwenden Sie das Build-Tool Ihrer Plattform :

**Linux/macOS :**
```bash
make -j$(nproc)
```

**Windows (MSVC) :**
```bash
cmake --build . --config Release --parallel
```

### Schritt 4 : Installieren (Optional)

```bash
cmake --install .
```

Oder führen Sie die Binärdatei aus dem Build-Verzeichnis aus.

---

## Build-Varianten

### Debug-Build

```bash
cmake -DCMAKE_BUILD_TYPE=Debug ..
cmake --build .
```

### Mit AddressSanitizer (ASAN)

```bash
cmake -DCMAKE_CXX_FLAGS="-fsanitize=address" ..
cmake --build .
```

### Mit ThreadSanitizer (TSan)

```bash
cmake -DCMAKE_CXX_FLAGS="-fsanitize=thread" ..
cmake --build .
```

---

## Tests

### Tests Ausführen

```bash
cd build
ctest
```

Oder mit Ausführlichkeit ausführen :
```bash
ctest --verbose
```

---

## Fehlerbehebung

### Problem : CMake findet Qt nicht

**Lösung :**
```bash
# Qt5_DIR oder Qt_DIR manuell setzen
cmake -DQt5_DIR=/pfad/zu/qt5/lib/cmake/Qt5 ..
```

### Problem : Kompilierungsfehler "qt5/..."

**Lösung :**
- Überprüfen Sie, ob Qt5 Dev-Pakete installiert sind
- Auf Linux : `sudo apt install qt5-qmake libqt5-dev`

### Problem : "Permission denied" auf Linux

**Lösung :**
```bash
sudo chown -R $USER:$USER .
```

### Problem : Build sehr langsam

**Lösungen :**
- Ninja statt Make verwenden : `cmake -GNinja ..`
- Parallelisierung erhöhen : `cmake --build . -j8`
- ccache verwenden : `cmake -DCMAKE_CXX_COMPILER_LAUNCHER=ccache ..`

---

## Nächste Schritte

Nach dem Erstellen von QET :

1. **App testen :** `./qelectrotech` (oder Windows/macOS-Executable)
2. **Tests ausführen :** `ctest`
3. **Code lesen :** Erkunden Sie das Verzeichnis `sources/`
4. **Beitragen :** Siehe **[Zu QET Beitragen](contributing-DE)**

---

## Zusätzliche Ressourcen

- **[Contributing Guide](contributing-DE)** — Wie Sie Code beitragen
- **[Forum](https://forum.qelectrotech.org/)** — Hilfe von der Gemeinschaft erhalten
- **[GitHub Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Bugs und Feature-Anfragen
- **[CMake Documentation](https://cmake.org/cmake/help/latest/)** — CMake-Referenz

---

**[🌐 Sprache wählen](languages)** — English · Français · Deutsch