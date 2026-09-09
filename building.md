# Building QElectroTech

Instructions for building QElectroTech from source code.

## Prerequisites

Before building, ensure you have the right tools and libraries installed.

### Linux

**Ubuntu/Debian (20.04+):**
```bash
sudo apt update
sudo apt install build-essential cmake git
sudo apt install qtbase5-dev qt5-qmake libqt5svg5-dev
sudo apt install qt5-image-formats-plugins  # Optional, for image support
```

**Fedora/RHEL (25+):**
```bash
sudo dnf groupinstall "Development Tools"
sudo dnf install cmake git qt5-qtbase-devel qt5-qmake qt5-qtsvg-devel
```

**Arch Linux:**
```bash
sudo pacman -S base-devel cmake git qt5-base qt5-svg qt5-tools
```

**Other distributions:**
- Install: `build-essential` (or equivalent), `cmake`, `git`
- Install Qt5 development packages: `qtbase5-dev`, `qt5-qmake`, `libqt5svg5-dev`
- Or use Qt6 equivalents

### macOS

1. **Install Xcode Command Line Tools:**
   ```bash
   xcode-select --install
   ```

2. **Install dependencies via Homebrew:**
   ```bash
   brew install cmake git qt@5
   # or for Qt6:
   brew install cmake git qt
   ```

3. **Set Qt path** (if needed):
   ```bash
   export Qt5_DIR=$(brew --prefix qt@5)/lib/cmake/Qt5
   # or for Qt6:
   export Qt_DIR=$(brew --prefix qt)/lib/cmake/Qt6
   ```

### Windows

**Option 1: Visual Studio (Recommended)**
1. Install **Visual Studio Community** (free)
   - Select "Desktop development with C++"
   - Includes MSVC compiler
2. Install **CMake** from [cmake.org](https://cmake.org)
3. Install **Qt5 or Qt6** from [qt.io](https://qt.io)
   - Choose "MSVC 2019 64-bit" (or 2022)

**Option 2: MinGW (Alternative)**
1. Install **MinGW** with C++ support
2. Install **CMake**
3. Install **Qt5** (MinGW build)

**Option 3: WSL (Windows Subsystem for Linux)**
1. Enable WSL2
2. Install Ubuntu in WSL
3. Follow Linux instructions above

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

---

## Troubleshooting Build Issues

### CMake Can't Find Qt5

*Solutions for Qt5 discovery issues*

### Compilation Errors

*Common compilation errors and fixes*

### Linker Errors

*Common linking issues*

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
