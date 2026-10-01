# Development Roadmap

Current development efforts, planned features, and the vision for QElectroTech's future.

**Note:** QET is community-driven. No strict timeline exists; development is driven by contributor availability and prioritization.

---

## Current Focus: QET 2.0 Refactoring

The major initiative for QElectroTech is **QET 2.0**, a comprehensive code modernization addressing technical debt accumulated since the project's 2006 origin.

### What is QET 2.0?

A **substantial architectural redesign** to:
- Decouple code into clean, maintainable modules
- Modernize file formats for better efficiency
- Improve extensibility and scalability
- Remove accumulated "band-aid" solutions
- Support future features more easily

**Timeline:** No explicit date set; deferred until prerequisites complete.

---

## Prerequisites: Before Major Refactoring

QET 2.0 cannot begin until these features are complete:

1. **Terminal Strip Generator** — Programmatic terminal block creation
2. **Cable Generator** — Automated cable/harness documentation
3. **Project Structure Improvements** — Foundation for new architecture

**Status:** In progress; community contributions welcome!

---

## Planned Architectural Changes

### Phase 1: File Format Modernization (Planned)

**Element Files (.elmt → .selmt):**
- Proper SVG namespace for graphics components
- Separate non-graphical data outside SVG:
  - Dynamic text fields
  - Terminal definitions
  - Element metadata
- Enables direct SVG import to element editor
- Better compatibility with external tools

**Project Files (.qet → Structured Zip):**
- **Main .qet file:** Simplified manifest with sheets and element coordinates
- **SQLite database:** Comprehensive project metadata
- **Organized folder structure:**
  ```
  project.qet/
  ├── project.qet      (manifest)
  ├── metadata.db      (SQLite database)
  ├── images/          (embedded diagrams)
  ├── elements/        (custom elements)
  ├── titleblocks/     (custom title blocks)
  └── config/          (settings)
  ```
- **UUID-based cross-referencing** for robust linking
- Benefits: Better performance, easier collaboration, cleaner structure

### Phase 2: Code Architecture Improvements (Planned)

**ActionPool Singleton:**
- Consolidate scattered QActions in QetDiagramEditor
- Reduce class complexity
- Better code localization and maintenance

**Serialization Abstraction Layer:**
- Dedicated classes for XML/database handling
- Separate persistence from domain logic
- Potentially plugin-based for extensibility
- Support multiple serialization backends

**Element Information System:**
- Redesign to interface with SQLite database
- Remove direct in-memory storage
- Better scalability for large projects

**Conductor System Redesign:**
- **Electrical potential** as first-class concept
- Group conductor properties by potential
- Individual overrides per conductor for edge cases
- Better electrical relationship modeling

### Phase 3: Feature Enhancements (Planned)

**Intelligent Auto-Numbering:**
- Formula-based system using variables
- Examples: `%{prefix}`, `%{element_type}`, `%{sequence}`
- Adapts automatically to different element types
- More flexible and powerful numbering schemes

**Element Prefix Standardization:**
- Standardize by element type (S for switches, R for relays, etc.)
- Support for norm specifications (IEC, DIN, EN 61346)
- Automatic prefix assignment

**Cross-Reference (Xref) Expansion:**
- Increased flexibility in display options
- Better positioning and sizing control
- More intuitive multi-sheet linking
- Improved link visualization

**Text Rendering Modernization:**
- Switch from points to pixels for text sizing
- Consistent text handling across the codebase
- Better HDPI support
- Simplified independent text handling

### Phase 4: Code Quality & Maintenance

**Issues Requiring Significant Work:**
- Titleblock code simplification and redesign
- Conductor creation complexity reduction
- Text handling inconsistencies
- Comprehensive data validation
- Better error handling throughout

---

## Current Release Status

### Latest Stable: v0.100 (January 25, 2024)

**Major Features:**
- **Terminal Strip Editor** — Draw, display, and edit terminal strips
- **8,000+ professional symbols** in collection
- **Enhanced export/print** handling
- **Improved conductors** with better properties
- **Multi-arch support** (aarch64/arm64)

**Recent Improvements:**
- CMake build refinements
- Improved internationalization (i18n)
- Dependency upgrades (Catch2, googletest)
- Expanded unit test coverage
- Better QA processes

### Active Development: Nightly Builds

- **Qt6 migration** — Active work on modernizing to Qt6
- **Qt5 frozen** — Legacy, no longer maintained
- **Testing frameworks** — Continuous improvement

---

## Open Issues: 30+ Awaiting Help

Contributors can work on these areas:

### Critical Bugs (High Priority)

- **#781:** NaN coordinates cause application hang during project load
  - Impact: Users cannot load corrupted projects
  - Fix: Proper coordinate validation on load

- **#782:** Non-finite coordinates saved to project files
  - Impact: Corrupted data persists across saves
  - Root cause: Missing validation on coordinate operations

- **#783:** Duplicated UUIDs in elements/links
  - Impact: Non-deterministic resave behavior
  - Fix: UUID uniqueness validation

### UI/UX Issues

- **#735:** Sheet report link picker displays valid candidates as blank rows
  - Impact: Users cannot see available links
  - Fix: Fix link picker rendering logic

- **#734:** Conductor rendering includes unwanted spurs at terminals
  - Impact: Diagram quality reduced
  - Fix: Improve terminal connection rendering

- **#757:** Shortcuts configuration incorrectly reports 60/95 bindings as conflicts
  - Impact: Confusing shortcut management
  - Fix: Correct conflict detection logic

### Feature Requests

- **#730:** Support IEC/EN 61355 folder structure organization
- **#663:** Enable terminal block information menu in element editor
- **#802:** Auto-refresh diagrams after element modification

### Maintenance

- **#816:** 20+ dead sidebar wiki links need cleanup
  - Impact: Users encounter broken documentation links
  - Quick fix: Update or remove broken links

---

## Roadmap by Component

### User Interface

**Planned:**
- Better sheet navigation
- Improved element picker
- Terminal strip visual improvements
- Conductor rendering enhancements

### File Formats & Data Management

**Planned:** (QET 2.0 Phase 1)
- .elmt → .selmt conversion with SVG support
- .qet → Structured zip with SQLite
- UUID-based cross-referencing
- Better data persistence

### Electrical Features

**Planned:** (QET 2.0 Phase 3)
- Electrical potential as first-class concept
- Enhanced auto-numbering
- Better cross-reference management
- Improved conductor property management

### Documentation & Help

**Active:**
- Improving wiki (this site!)
- Creating tutorials
- Cleaning up broken links
- Expanding examples

**Needed:**
- Video tutorials for common workflows
- Architectural documentation for developers
- API reference improvements

### Performance & Scalability

**Planned:**
- Better handling of very large projects (1000+ elements)
- Faster rendering
- Reduced memory usage
- Improved database performance (SQLite)

### Framework Modernization

**In Progress:**
- **Qt6 migration** — Primary focus of nightly builds
- **CMake improvements** — Build system enhancements
- **C++ modernization** — Using newer language features
- **Testing infrastructure** — Better test coverage

---

## How to Contribute to the Roadmap

### Report Issues You Find

1. **Search** [existing issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues) first
2. **Report clearly:** Steps to reproduce, version, OS, attachments
3. **Follow up:** Help developers understand and fix the issue

### Suggest Features

1. **Start a [discussion](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)**
2. **Describe:** What you want, why it's useful, use cases
3. **Engage:** Discuss with interested users and maintainers

### Implement Solutions

1. **Pick an issue** from the [issues list](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)
2. **Comment:** "I'd like to work on this"
3. **[Build locally](building)** and start coding
4. **[Submit a PR](contributing)** when ready
5. **Engage with reviewers** for feedback and approval

### Participate in Design

1. Join **[GitHub Discussions](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)**
2. Propose architectural ideas for QET 2.0
3. Vote on community priorities
4. Help shape the future direction

---

## Communication Channels

**Technical Discussions:**
- **[GitHub Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Bug reports, feature requests
- **[GitHub Discussions](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)** — Ideas, design, architecture

**Community:**
- **[Forum](https://forum.qelectrotech.org/)** — General discussion, user support
- **[Mailing List](https://listengine.tuxfamily.org/lists.tuxfamily.org/qet/)** — Archive of discussions

**Development:**
- **[CONTRIBUTING.md](https://github.com/qelectrotech/qelectrotech-source-mirror/blob/main/CONTRIBUTING.md)** — Official guidelines (in repository)
- **[Doxygen API Docs](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)** — Architecture reference

---

## Important Notes

### No Fixed Timeline

- QET is **community-driven**, not corporate-backed
- Development depends on volunteer contributor time
- Major refactoring (QET 2.0) will take years
- Release when ready, not on schedule

### How Priorities Are Set

1. **Community voting** — What do users need most?
2. **Critical bugs** — Stability and correctness first
3. **Contributor availability** — Who has time to work on it?
4. **Technical roadmap** — Architectural prerequisites
5. **Low-hanging fruit** — Quick wins build momentum

### Contributing Helps!

Every contribution:
- Advances the roadmap
- Reduces backlog
- Helps other users
- Strengthens the project

---

## Learning More

- **[Contributing](contributing)** — How to get started developing
- **[Building QET](building)** — Compile from source
- **[History](history)** — How we got here
- **[Community](community)** — Meet other developers
- **[GitHub Repository](https://github.com/qelectrotech/qelectrotech-source-mirror)** — The code itself

---

## Next Steps

**If you want to help:**

1. **[Build QET](building)** locally
2. **[Pick an issue](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** to work on
3. **[See Contributing guide](contributing)** for process
4. **Submit a PR** with your fix or feature
5. **Celebrate!** 🎉 You're now a contributor

Thank you for helping shape QElectroTech's future!
