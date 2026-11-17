# Contributing to QElectroTech

Thank you for your interest in contributing to QElectroTech! This guide explains how to get involved, from reporting bugs to writing code.

**Quick links:**
- **[Issues to work on](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — 30+ issues need help
- **[Source repository](https://github.com/qelectrotech/qelectrotech-source-mirror)** — GitHub home
- **[Forum](https://forum.qelectrotech.org/)** — Community discussion
- **[Fix or add with an AI assistant](contribute_with_ai_assistant)** — never built QET before? Start here
- **[Check your change with qet-verify](qet_verify)** — run it before every pull request; about 15 seconds
- **[CONTRIBUTING.md](https://github.com/qelectrotech/qelectrotech-source-mirror/blob/master/CONTRIBUTING.md)** — Official guidelines (in repository)

## Ways to Contribute

### Report Bugs

Found a problem? Help us fix it:

1. **Search** [existing issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues) to avoid duplicates
2. **Create an issue** with:
   - Clear description of the problem
   - Steps to reproduce
   - Expected vs. actual behavior
   - Your QET version and OS
   - Screenshots if helpful

### Suggest Features

Have an idea? Share it:

1. **Search** [discussions](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions) to see if it's been discussed
2. **Open a discussion** explaining:
   - What you want to do
   - Why it would be useful
   - Any alternative approaches

### Write Documentation

Help improve this wiki and other documentation:

1. See **[Contributing to the Wiki](contributor_to_wiki_guidelines)**
2. Help translate documentation
3. Create tutorials or guides for common workflows

### Create Custom Elements

Share your element libraries with the community:

1. **[Learn to create elements](elements_XML)**
2. Publish on the **[Elements Repository](https://github.com/qelectrotech/qelectrotech-elements)**
3. Join the elements maintenance team

### Contribute Code

Ready to code? Follow these steps:

---

## Getting Started with Code Contributions

### Prerequisites

You'll need:

**Programming Skills:**
- **C++** — QET is written in C++17
- **Qt Framework** — Qt 6 (Qt 5 is no longer supported)
- **Git** — Version control; essential for collaboration

**Tools & Knowledge:**
- **[Build QET from source](building)** — Able to compile the project
- **CMake** — Build system used by QET
- **Understanding of:**
  - Qt Framework fundamentals (signals/slots, widgets, models)
  - XML processing (QET uses XML for files)
  - The **[codebase structure](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)**

**Recommended:**
- Some familiarity with electrical schematics (helps understand the domain)
- Experience with open-source contribution workflow

### Key Technologies

| Component | Technology | Use |
|-----------|-----------|-----|
| **GUI Framework** | Qt 6 | User interface, cross-platform |
| **Language** | C++ | Core application logic |
| **Build System** | CMake | Build configuration and compilation |
| **Testing** | Qt Test, Catch2 | Unit testing framework |
| **Documentation** | Doxygen | API documentation generation |
| **Translations** | Qt Linguist | Internationalization (i18n) |
| **File Formats** | XML | Projects (.qet), elements (.elmt), titleblocks |
| **VCS** | Git | Version control (GitHub) |

### Setup Your Development Environment

1. **Fork** the repository on GitHub:
   - Visit [https://github.com/qelectrotech/qelectrotech-source-mirror](https://github.com/qelectrotech/qelectrotech-source-mirror)
   - Click "Fork" button
   - Creates your own copy

2. **Clone** your fork locally (with submodules):
   ```bash
   git clone --recursive https://github.com/YOUR_USERNAME/qelectrotech-source-mirror.git
   cd qelectrotech-source-mirror
   ```

3. **Add upstream remote** to track main repository:
   ```bash
   git remote add upstream https://github.com/qelectrotech/qelectrotech-source-mirror.git
   ```

4. **Create a feature branch** for your work:
   ```bash
   git checkout -b fix/issue-123
   # or
   git checkout -b feature/my-feature
   # Branch naming: fix/*, feature/*, docs/*, refactor/*, etc.
   ```

5. **Configure Git user** (if not done already):
   ```bash
   git config user.name "Your Name"
   git config user.email "your.email@example.com"
   ```

6. **[Build from source](building)** to ensure environment works:
   ```bash
   mkdir build && cd build
   cmake ..
   cmake --build . --config Release
   ```

### Making Changes

1. **Understand the issue/feature:**
   - Read the [GitHub issue](https://github.com/qelectrotech/qelectrotech-source-mirror/issues) thoroughly
   - Post a comment if unclear ("I'd like to work on this")
   - Discuss approach with maintainers for major changes

2. **Write clean, maintainable code:**
   - Follow the **[code style](code_style)**, and format only the lines you change
   - **One logical change per commit** — don't mix unrelated fixes
   - **Meaningful commit messages** — explain WHY, not just WHAT
   - **Comment sparingly:** Only complex logic needs comments
   - Keep functions focused and small

3. **Code style guidelines:** see **[Code style](code_style)** — tabs,
   80 columns, `Type *name`, `m_` members, English `tr()` strings, and how
   to format only the lines you change.

4. **Add tests for new functionality:**
   - Test framework: **Qt Test** (`tests/qttest`) or **Catch2** (`tests/catch`)
   - Write unit tests that verify your changes
   - Ensure existing tests still pass: `ctest`
   - Run: `cmake --build . && ctest`
   - On Linux, `ctest -j4` runs four tests at a time and is about three times faster

5. **Build locally & test:**
   ```bash
   cd build
   cmake --build . --config Release
   ctest  # Run tests
   ./qelectrotech  # Test the app manually
   ```

6. **Keep your branch updated with upstream:**
   ```bash
   git fetch upstream
   git rebase upstream/master
   # or merge if you prefer: git merge upstream/master
   ```

### Submitting Your Contribution

1. **Push** your branch to your fork:
   ```bash
   git push origin fix/issue-123
   ```

2. **Create a Pull Request (PR)** on GitHub:
   - Go to your fork → "Create Pull Request" button
   - **Title:** Short, descriptive (e.g., "Fix NaN coordinate handling in element loading")
   - **Description:** Include:
     - What problem does this solve?
     - How does your solution work?
     - Screenshots for UI changes
     - Tests added
     - Related issues: "Fixes #781" or "Closes #782"
   - **Base:** Set to the `master` branch
   - **Draft PR:** Mark as Draft if still work-in-progress

3. **Respond to feedback:**
   - Maintainers will review your code
   - Address comments and suggestions
   - Push additional commits to same branch (updates PR automatically)
   - Be patient and collaborative

4. **Keep PR updated** if main branch changes:
   ```bash
   git fetch upstream
   git rebase upstream/master
   git push --force-with-lease origin fix/issue-123
   ```

5. **Celebrate!** 🎉 Once approved and merged, your contribution is part of QET

---

## Code Quality & Standards

### Code Formatting

Format only the lines you changed, never whole files: the repository's
`.clang-format` does not match the code and would rewrite a third or more of
any file it touches. **[Code style](code_style)** has a configuration that
matches the code and the command to apply it to your lines only:

```bash
git clang-format --style=file:$HOME/qet-house.clang-format --diff upstream/master
```

### Documentation

- **Inline comments:** Only for non-obvious logic
- **Function documentation:** Use Doxygen style for public APIs
- **Commit messages:** Clear, descriptive, explain why not just what

### Testing

- **Unit tests:** Write tests for new functionality
- **Run existing tests:** Ensure you don't break anything
- **Test coverage:** More tests = better confidence

### Commit Message Guidelines

Good commit message structure:

```
Brief one-line summary (50 chars or less)

Longer explanation of the change. Explain the problem,
your solution, and any trade-offs or considerations.
Keep to 72 character line width.

Fixes #123
```

Examples:
- ✅ "Fix NaN coordinate validation on element load"
- ✅ "Add terminal strip generator feature with tests"
- ✅ "Refactor QAction management into ActionPool"
- ❌ "Fixed stuff"
- ❌ "Work in progress"

---

## Review Process

1. **Automatic checks** run (tests, linting)
2. **Maintainers review** your code for:
   - Correctness
   - Code quality
   - Compatibility
   - Performance
3. **Address feedback** by pushing new commits
4. **Merge** once approved ✅

---

## Code of Conduct

We're committed to providing a welcoming community. Please:

- Be respectful and constructive
- Welcome different viewpoints
- Report inappropriate behavior to maintainers
- Focus on the code, not the person

---

## Questions?

- **[Forum](https://forum.qelectrotech.org/)** — Ask the community
- **[Discussions](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)** — Open-ended questions
- **Maintainers** — Direct questions about contributions

Thank you for helping make QElectroTech better! 🎉
