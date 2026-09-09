# Contributing to QElectroTech

Thank you for your interest in contributing to QElectroTech! This guide explains how to get involved.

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

- Familiarity with C++ and Qt5
- Basic Git knowledge
- Ability to **[build QET from source](building)**
- Understanding of the **[codebase structure](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)**

### Setup Your Development Environment

1. **Fork** the repository on GitHub
2. **Clone** your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/qelectrotech-source-mirror.git
   cd qelectrotech-source-mirror
   ```
3. **Create a feature branch**:
   ```bash
   git checkout -b fix/issue-123
   # or
   git checkout -b feature/my-feature
   ```
4. **Set up your Git user** (if not done already):
   ```bash
   git config user.name "Your Name"
   git config user.email "your.email@example.com"
   ```

### Making Changes

1. **Write clean, well-commented code**
   - Follow the project's coding style
   - One logical change per commit
   - Write meaningful commit messages

2. **Test your changes**
   - Build the project: `cmake --build .`
   - Run existing tests: `ctest`
   - Add tests for new functionality

3. **Keep your branch updated**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

### Submitting Your Contribution

1. **Push** your changes to your fork
2. **Create a Pull Request** on GitHub with:
   - Clear title describing the change
   - Detailed description of what you changed and why
   - Reference to any related issues (`Fixes #123`)
   - Screenshots for UI changes
3. **Respond to feedback** from reviewers
4. **Keep the PR updated** if the main branch changes

---

## Code Guidelines

### Coding Standards

*C++ coding style and conventions used in QET*

### Commit Messages

*Guidelines for clear, descriptive commit messages*

### Comments & Documentation

*When and how to add comments; docstring conventions*

### Testing

*How to write tests for your changes*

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
