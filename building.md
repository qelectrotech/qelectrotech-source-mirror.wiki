# Building QElectroTech

Instructions for building QElectroTech from source code.

## Prerequisites

Before building, ensure you have the right tools and libraries installed.

> **Qt6 is the default.** As of `a1c090781` (September 2026) `CMakeLists.txt`
> sets `QT_VERSION_MAJOR` to 6 when nothing is specified, and the Qt5 track has
> been retired. Qt 5.15 reached end of life in 2025. Build with Qt5 only if you
> have a specific reason, by passing `-DQT_VERSION_MAJOR=5`.

### Linux

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install build-essential cmake ninja-build git pkg-config

# Qt6
sudo apt install qt6-base-dev qt6-base-private-dev libqt6svg6-dev \
                 libqt6sql6-sqlite qt6-tools-dev qt6-tools-dev-tools \
                 qt6-l10n-tools libqt6pdf6 qt6-pdf-dev

# SQLite, and CUPS -- see the note below on why CUPS is needed
sudo apt install libsqlite3-dev libcups2-dev
```

On Ubuntu 22.04 you may also need `libgl1-mesa-dev` and `libegl1-mesa-dev`.

**Fedora/RHEL:**
```bash
sudo dnf groupinstall "Development Tools"
sudo dnf install cmake ninja-build git qt6-qtbase-devel qt6-qtsvg-devel \
                 qt6-qttools-devel sqlite-devel cups-devel
```

**Arch Linux:**
```bash
sudo pacman -S base-devel cmake ninja git qt6-base qt6-svg qt6-tools \
               sqlite libcups
```

#### Why CUPS is required

QElectroTech itself does not use CUPS. By default the build also compiles two
KDE Frameworks libraries (`KF6CoreAddons`, `KF6WidgetsAddons`) from source, and
those require CUPS for print-dialog support. Without the development headers,
configuring fails before anything is compiled:

```
-- Could NOT find Cups (missing: CUPS_LIBRARIES CUPS_INCLUDE_DIR)
CMake Error at .../FeatureSummary.cmake:869 (message):
  feature_summary() Error: REQUIRED package(s) are missing, aborting CMake
```

Two ways out: install the CUPS development package as above, or install the KDE
Frameworks packages your distribution provides and configure with
`-DBUILD_KF=NO` so the build uses those instead of compiling its own.

### macOS

1. **Install Xcode Command Line Tools:**
   ```bash
   xcode-select --install
   ```

2. **Install dependencies via Homebrew:**
   ```bash
   brew install cmake ninja git qt
   ```
   Homebrew's `qt` formula is Qt6. `qt@5` is only needed for a deliberate
   Qt5 build.

3. **Set Qt path** (if needed):
   ```bash
   export Qt6_DIR=$(brew --prefix qt)/lib/cmake/Qt6
   ```

### Windows

Windows has its own section below, from installing the tools to a folder you
can run: **[Building on Windows](#building-on-windows)**. The short version:
use MSYS2's UCRT64 environment, the same one the official nightly build uses,
because it has every dependency prebuilt.

### Git & Source Code

Clone the repository with submodules:
```bash
git clone --recursive https://github.com/qelectrotech/qelectrotech-source-mirror.git
cd qelectrotech-source-mirror
```

The `--recursive` flag is important to get all dependencies.

---

## Building from Source

### Step 1: Clone the Repository

```bash
git clone https://github.com/qelectrotech/qelectrotech-source-mirror.git
cd qelectrotech-source-mirror
```

### Step 2: Configure the Build

```bash
mkdir build && cd build
cmake ..
```

### Step 3: Compile

```bash
cmake --build . --config Release
```

Or use your platform's build tool:

**Linux/macOS:**
```bash
make -j$(nproc)
```

**Windows (MSVC):**
```bash
cmake --build . --config Release --parallel
```

### Step 4: Install (Optional)

```bash
cmake --install .
```

Or run the binary from the build directory.

On Windows, the plain `cmake --install` leaves out Qt and SQLite; see
[Why not `cmake --install`](#why-not-cmake---install) below for what the
options in the next section change.

### Packaging options

All of these are off unless you name them at the configure step, and with them
off the install rules are the same as before. They are described in
`INSTALL.md`.

| Option | Where | What it does |
|---|---|---|
| `-DCPACK_GENERATOR=ZIP` or `TGZ` (or `"ZIP;TGZ"`) | all | after building, run `cpack` (on MSVC, `cpack -C Release`) in the build folder to pack what `cmake --install` installs into an archive |
| `-DCPACK_GENERATOR=WIX` | Windows | `cpack` makes an MSI installer instead, with shortcuts in the start menu and on the desktop. Needs CMake 3.30 or newer and WiX Toolset 4 or newer with `wix extension add --global WixToolset.UI.wixext`. The official installer is not affected |
| `-DQET_RELATIVE_DATA_PATHS=ON` | Linux and other Unix | the program finds its symbols, title blocks and translations from its own folder, so a TGZ works unpacked anywhere. Off, the paths come from `CMAKE_INSTALL_PREFIX`, so unpack the archive there. Stops the configure step on Windows and macOS, which are relative already |
| `-DQET_DEPLOY_QT=ON` | Windows, macOS | `cmake --install` also copies the Qt libraries and plugins (windeployqt, macdeployqt), so the folder runs without Qt on `PATH`. Needs Qt 6.5 or newer. Stops the configure step on Linux. Untested on macOS |
| `-DSQLite3_DLL=<path>` | Windows | `cmake --install` also installs this SQLite DLL |

The MSI uses the official installer's upgrade code: the higher version
replaces the lower one, and a lower version refuses to install over a higher
one. Uninstall an official nightly before installing a self-built MSI. The MSI
also makes Windows open `.qet`, `.qetz` and `.qetdb` as projects, `.elmt` in the
symbol editor and `.titleblock` in the title block template editor, and gives
the shortcuts the program icon.

```sh
cmake .. -DCMAKE_BUILD_TYPE=Release -DCPACK_GENERATOR=TGZ -DQET_RELATIVE_DATA_PATHS=ON
cmake --build .
cpack
```

On MSYS2, `-DQET_DEPLOY_QT=ON` copies only Qt's DLLs. A ZIP or MSI made there
does not start on another machine yet, because the compiler's, KDE's and ICU's
DLLs are left behind.

Added in #1705, #1720, #1730, #1733, #1736, #1745.

---

## Building on Windows

There are two routes. **MSYS2 (UCRT64)** is the one to pick unless you need
Visual Studio: it is what the official Windows nightly is built with
(`.github/workflows/windows-build.yml`), and every library QET needs,
KDE Frameworks included, comes prebuilt from its package manager. Nothing has
to be compiled except QET itself.

**MSVC** (Visual Studio) works too, but no package source has KDE Frameworks
prebuilt for it. With the default options the build then downloads and
compiles them itself, which is where most of the time goes on a first build.

| | MSYS2 UCRT64 | MSVC |
|---|---|---|
| Compiler | gcc (MinGW-w64) | Visual Studio 2019 / 2022 |
| Qt | `pacman` package | Qt Online Installer |
| SQLite | `pacman` package | vcpkg |
| KDE Frameworks | `pacman` package | none prebuilt: build off (`-DBUILD_WITH_KF=OFF`), or let the build compile them |
| Used for the official nightly | yes | no |

### Route 1: MSYS2 UCRT64 (recommended)

**1. Install MSYS2** from [msys2.org](https://www.msys2.org) (default folder
`C:\msys64`). Then open the **MSYS2 UCRT64** shell from the Start menu. Every
command below runs in that shell, not in the plain "MSYS2 MSYS" one, which uses
a different set of packages.

**2. Install the tools and libraries:**

```bash
pacman -Syu   # if it closes the shell, open UCRT64 again and repeat
pacman -S --needed \
    git \
    mingw-w64-ucrt-x86_64-gcc \
    mingw-w64-ucrt-x86_64-cmake \
    mingw-w64-ucrt-x86_64-ninja \
    mingw-w64-ucrt-x86_64-pkg-config \
    mingw-w64-ucrt-x86_64-qt6-base \
    mingw-w64-ucrt-x86_64-qt6-svg \
    mingw-w64-ucrt-x86_64-qt6-tools \
    mingw-w64-ucrt-x86_64-qt6-translations \
    mingw-w64-ucrt-x86_64-sqlite3 \
    mingw-w64-ucrt-x86_64-kcoreaddons \
    mingw-w64-ucrt-x86_64-kwidgetsaddons \
    mingw-w64-ucrt-x86_64-extra-cmake-modules
```

Optional packages, each turning on one feature:

| Package | Adds | Without it |
|---|---|---|
| `mingw-w64-ucrt-x86_64-qt6-pdf` | PDF page import | the feature is left out, with no error |
| `mingw-w64-ucrt-x86_64-qt6-declarative` | `--run` scripting | scripting is left out, with no error |
| `mingw-w64-ucrt-x86_64-hidapi` | 3D mouse support (also needs `-DQET_ENABLE_SPACEMOUSE=ON -DQET_SPACEMOUSE_BACKEND=hid`) | see **[3D mouse](3d_mouse)** |

**3. Get the source:**

```bash
cd ~
git clone --recursive https://github.com/qelectrotech/qelectrotech-source-mirror.git
cd qelectrotech-source-mirror
```

**4. Configure and build.** These are the options the nightly uses, minus
the packaging-only ones. `-DBUILD_KF=OFF` is the important one: it tells the
build to use the KDE Frameworks you just installed instead of downloading and
compiling its own.

```bash
cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_PREFIX_PATH=/ucrt64 \
    -DBUILD_WITH_KF=ON \
    -DBUILD_KF=OFF \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DSQLite3_INCLUDE_DIR=/ucrt64/include \
    -DSQLite3_LIBRARY=/ucrt64/lib/libsqlite3.dll.a
cmake --build build
```

Add `-DPACKAGE_TESTS=OFF` to skip building the unit tests, which shortens
the first build. Leave them on if you are going to change code, and run them
with `ctest --test-dir build`.

**5. Run it from the build folder:**

```bash
./build/qelectrotech.exe
```

This works without copying anything:

- the Qt and other DLLs are found because the UCRT64 shell has
  `C:\msys64\ucrt64\bin` on its `PATH`;
- the symbol collection and title blocks are found in the source tree. QET
  looks for `elements/` and `titleblocks/` in the current folder, then next to
  the executable, then one folder up from it, and `build/..` is the source
  folder;
- the translations are built into `build/lang/`, next to the executable.

Started from Explorer instead, `qelectrotech.exe` fails with missing DLL
errors, because Explorer does not have that `PATH`. For a copy that runs from
anywhere, make a portable folder (below).

### Route 2: MSVC (Visual Studio)

1. Install **Visual Studio 2019 or 2022** with the *Desktop development with
   C++* workload.
2. Install **Qt 6** for MSVC (the `msvc2022_64` or `msvc2019_64` kit) with the
   [Qt Online Installer](https://www.qt.io/download-qt-installer). Tick
   **Qt PDF** if you want PDF page import: under **Extensions** for Qt 6.8
   and newer, under the Qt version's **Additional Libraries** for Qt 6.4 to
   6.7.
3. Install SQLite with [vcpkg](https://vcpkg.io):
   ```bat
   vcpkg install sqlite3:x64-windows
   ```
4. From an **x64 Native Tools Command Prompt for VS**, in the source folder:
   ```bat
   cmake -S . -B build -G "Visual Studio 17 2022" -A x64 ^
       -DCMAKE_PREFIX_PATH="C:\Qt\6.x.x\msvc2022_64" ^
       -DCMAKE_TOOLCHAIN_FILE="C:\vcpkg\scripts\buildsystems\vcpkg.cmake" ^
       -DBUILD_WITH_KF=OFF
   cmake --build build --config Release --parallel
   ```
   Replace `6.x.x` and the vcpkg path with your own.

`-DBUILD_WITH_KF=OFF` builds without KDE Frameworks, using a small built-in
replacement. Everything works the same except autosave, which is less robust
without KCoreAddons. Leave the option out and the build downloads and compiles
KDE Frameworks and Extra CMake Modules itself; that works but is slow, and is
the usual reason a first MSVC build takes so long.

With the Visual Studio generator the executable lands in
`build\Release\qelectrotech.exe`. Start it from the source folder, so that
`elements\` and `titleblocks\` are in the current folder (the translations in
`build\lang\` are one folder up from the executable and are found anyway):

```bat
set PATH=C:\Qt\6.x.x\msvc2022_64\bin;C:\vcpkg\installed\x64-windows\bin;%PATH%
build\Release\qelectrotech.exe
```

Or make a portable folder.

### Making a portable folder

This is the layout of the official "readytouse" zip, and what you get if you
want to run your build from Explorer or give it to someone else:

```
QElectroTech\
├── Lancer QET_qt6.bat      starts QET in portable mode (see below)
├── bin\
│   ├── QElectroTech.exe
│   └── Qt and other DLLs, plus platforms\, sqldrivers\, imageformats\, ...
├── elements\               the symbol collection
├── titleblocks\
├── lang\                   QET's .qm files, and Qt's own as qt_XX.qm
├── examples\
└── fonts\
```

QET finds `elements\`, `titleblocks\` and `lang\` by itself when they sit
next to `bin\`, so `bin\QElectroTech.exe` can also be started directly.

From the MSYS2 UCRT64 shell, in the source folder, after building:

```bash
OUT=~/QElectroTech
BIN=$OUT/bin
mkdir -p "$BIN" "$OUT/lang"
cp build/qelectrotech.exe "$BIN/QElectroTech.exe"

# Qt libraries and plugins
windeployqt6 --release --no-translations "$BIN/QElectroTech.exe"

# windeployqt only handles Qt; copy every other DLL the program needs
# (KDE Frameworks, SQLite, ICU, ...). Three passes catch DLLs that need DLLs.
for pass in 1 2 3; do
  for f in "$BIN"/*.exe "$BIN"/*.dll "$BIN"/*/*.dll; do
    ldd "$f" 2>/dev/null | awk '/\/ucrt64\/bin\// {print $3}' \
      | while read -r dll; do cp -n "$dll" "$BIN/"; done
  done
done

# data
cp -r elements titleblocks examples fonts "$OUT/"
cp build/lang/*.qm "$OUT/lang/"
cp "misc/Lancer QET_qt6.bat" "$OUT/"
```

For the MSVC build, run `windeployqt.exe` from `C:\Qt\6.x.x\msvc2022_64\bin`
on the copied executable, and copy `sqlite3.dll` from vcpkg's
`installed\x64-windows\bin` into `bin\` by hand.

**The launcher is not generated by the build.** It is a file in the
repository, `misc/Lancer QET_qt6.bat`, copied as it is. It starts
`bin\qelectrotech.exe` with the collection, title blocks and languages from
the folder, and with `--config-dir=conf/ --data-dir=conf/`, so the settings
and the user's own symbols are kept in a `conf\` folder beside it instead of
in the user's AppData. It also marks `elements\` read-only. Started without
it, `bin\QElectroTech.exe` keeps its settings in AppData like an installed
copy.

The official package also copies Qt's own translations (the OK/Cancel
buttons of standard dialogs) into `lang\` as `qt_XX.qm`; see the *Deploy*
step of `.github/workflows/windows-build.yml`. Without them those buttons stay
in English.

### Why not `cmake --install`

The install rules are written for Linux, and on Windows they do not produce a
folder QET can run from:

- **MinGW / MSYS2**: only the executable is installed. The collection, title
  blocks and translations are left out entirely.
- **MSVC**: the data goes into `share\qelectrotech\elements` and similar, the
  Linux layout. The Windows build looks for `elements\` next to the
  executable or one folder up, so it does not find them there.

Make the portable folder by hand as above instead. Moving the packaging steps
from the CI scripts into CMake itself is being discussed, so this may change.

Since #1705 and #1720 there are options that fill in some of the gaps
(`QET_DEPLOY_QT`, `SQLite3_DLL`, `CPACK_GENERATOR`); see
[Packaging options](#packaging-options) above.

### Windows problems

| Symptom | Cause | Fix |
|---|---|---|
| `qelectrotech.exe` started from Explorer: "The code execution cannot proceed because Qt6Core.dll was not found" (or another DLL) | the DLLs are only on the MSYS2 shell's `PATH` | run it from the UCRT64 shell, or make a portable folder |
| QET starts with an empty symbol collection | `elements\` is not in the current folder, beside the executable, or one folder up | put it there, or pass `--common-elements-dir=<path>/` |
| The interface is in English whatever language is chosen | no `.qm` files in `lang\` | copy `build/lang/*.qm` into `lang\`, or pass `--lang-dir=<path>/` |
| Configure cannot find Qt6, cmake or the compiler although they are installed | the commands were run in the "MSYS2 MSYS" or "MINGW64" shell, which do not see the UCRT64 packages | use the **MSYS2 UCRT64** shell and `mingw-w64-ucrt-x86_64-*` packages throughout |
| First build takes hours, compiling KDE Frameworks | `BUILD_KF` defaults to on, which compiles them from source | MSYS2: install the `kcoreaddons`/`kwidgetsaddons` packages and pass `-DBUILD_KF=OFF`; MSVC: pass `-DBUILD_WITH_KF=OFF` |

### Other ways to get a working setup

- **Only want to try the latest code?** The Windows nightly installer and
  portable zip are on the
  [nightly-qt6 release](https://github.com/qelectrotech/qelectrotech-source-mirror/releases/tag/nightly-qt6),
  built from `master` by the same workflow these instructions follow.
- **WSL 2**: install Ubuntu in WSL and follow the Linux instructions. Windows
  11 shows Linux GUI programs directly (WSLg), so QET runs from there too.
  This builds a Linux QET, not a Windows one, which is fine for working on
  most of the code but not for Windows-only problems.

---

## Building Variants

### Debug Build

```bash
cmake -DCMAKE_BUILD_TYPE=Debug ..
cmake --build .
```

### With AddressSanitizer (ASAN)

```bash
cmake -DCMAKE_CXX_FLAGS="-fsanitize=address" ..
cmake --build .
```

### With ThreadSanitizer (TSan)

```bash
cmake -DCMAKE_CXX_FLAGS="-fsanitize=thread" ..
cmake --build .
```

### With 3D mouse support

Off by default. Turn it on with `-DQET_ENABLE_SPACEMOUSE=ON`; it needs
libspnav or hidapi, and builds without the feature (with a warning) if neither
is found:

```bash
cmake -DQET_ENABLE_SPACEMOUSE=ON -DQET_SPACEMOUSE_BACKEND=hid ..
```

Backends, packages and what each needs at run time:
**[3D mouse](3d_mouse)**, §7.

With MSVC, hidapi comes from vcpkg (`vcpkg install hidapi:x64-windows`) and
`cmake --install` installs `hidapi.dll` beside QElectroTech. pkg-config is
still tried first, so other platforms are unchanged. Added in #1749.

---

## Troubleshooting Build Issues

### `Could NOT find Cups`

```
-- Could NOT find Cups (missing: CUPS_LIBRARIES CUPS_INCLUDE_DIR)
CMake Error at .../FeatureSummary.cmake:869 (message):
  feature_summary() Error: REQUIRED package(s) are missing, aborting CMake
```

The build compiles two KDE Frameworks libraries from source by default, and
they need CUPS. Install the development package (`libcups2-dev`,
`cups-devel`, or `libcups` depending on distribution), or configure with
`-DBUILD_KF=NO` to use your distribution's KDE Frameworks packages instead.

### `The following REQUIRED packages have not been found: Qt6`

Usually a stale dependency cache rather than a missing package — most often
seen after the Qt6 default landed, on a tree that had previously been
configured for Qt5.

The fetched dependencies are cached outside the build directory, in
`~/.cache/qet-deps`. Deleting the build directory alone does not clear it, so
the cached Extra CMake Modules stay configured for the old Qt version and
fail demanding the new one. Remove the cache and configure again:

```bash
rm -rf ~/.cache/qet-deps build/
cmake -S . -B build -G Ninja
```

### CMake can't find Qt

Point CMake at the Qt installation explicitly:

```bash
cmake -S . -B build -DCMAKE_PREFIX_PATH=/path/to/Qt/6.x.x/gcc_64
```

On macOS with Homebrew, `export Qt6_DIR=$(brew --prefix qt)/lib/cmake/Qt6`.

### Mixing Qt versions

`INTERFACE_QT_MAJOR_VERSION of "Qt5::Core" does not agree with
QT_MAJOR_VERSION` means parts of the build found Qt5 and parts found Qt6.
Configure from a clean build directory and pass `-DQT_VERSION_MAJOR` so the
choice is explicit rather than inferred.

---

## Building in Docker

See the project's `Dockerfile` for containerized builds:

```bash
docker build -t qelectrotech:release .
docker run -it -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix qelectrotech:release
```

---

## Build Optimization

### Faster Builds

*Tips for speeding up compilation*

### Parallel Builds

*Using multiple cores for faster compilation*

### Incremental Builds

*Only rebuilding changed files*

---

## Running Tests

After building, run the test suite:

```bash
ctest
```

On Linux, `ctest -j4` runs four tests at a time. On a 24-thread machine the suite took 20 minutes with `ctest` and 6 minutes 30 with `ctest -j4`.

Or:
```bash
make test
```

---

## Contributing Changes

See **[Contributing](contributing)** for guidelines on submitting code changes.

---

## Getting Help

- **[Forum](https://forum.qelectrotech.org/)** — Build problems discussion
- **[Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Report build-related bugs
- **[Developer Docs](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)** — Architecture reference

> Checked against build `b49ce16c4` on 2026-11-27 (read from source: the labels, menus and defaults in the sections added on 2026-11-27, checked against that build's source; not run).
