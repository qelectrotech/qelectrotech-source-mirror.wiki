# Building QElectroTech

Instructions for building QElectroTech from source code.

## Prerequisites

### Linux

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install build-essential cmake qt5-qmake qtbase5-dev
```

**Fedora/RHEL:**
```bash
sudo dnf groupinstall "Development Tools"
sudo dnf install cmake qt5-qtbase-devel qt5-qmake
```

**Arch Linux:**
```bash
sudo pacman -S base-devel cmake qt5-base
```

### macOS

1. Install Xcode Command Line Tools:
   ```bash
   xcode-select --install
   ```
2. Install Qt5 (via Homebrew):
   ```bash
   brew install qt5 cmake
   ```

### Windows

1. Install Visual Studio Build Tools or MinGW
2. Install Qt5 from [qt.io](https://qt.io)
3. Install CMake from [cmake.org](https://cmake.org)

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
