# API Reference

Extend and automate QElectroTech through scripting, plugins, and XML manipulation.

---

## Overview

QElectroTech provides multiple ways to extend functionality and automate workflows:

1. **Scripting** — Python scripts for automation
2. **Plugins** — Extend with custom functionality (Python, etc.)
3. **XML Manipulation** — Direct file editing for custom tools
4. **Doxygen API** — C++ API for developers building extensions

---

## Getting Started

### Who This Guide Is For

- **Developers** wanting to extend QET
- **Power users** automating workflows
- **Tool builders** creating custom utilities
- **Researchers** processing QET files programmatically

### Prerequisites

- Basic programming knowledge (Python recommended)
- Understanding of QET file formats (XML)
- Familiarity with QET's UI and terminology

---

## Scripting

### Python Scripting

QElectroTech supports **Python scripting** for automation tasks.

#### Available Use Cases

- **Terminal block generation** — Automatically create terminal strips
- **Auto-numbering** — Programmatically number elements and conductors
- **Batch operations** — Process multiple diagrams
- **Data export** — Extract information from projects
- **Custom reports** — Generate specialized documentation

#### Terminal Block Generator (Example)

The **Terminal Block Generator** is a community-contributed Python plugin that automates terminal strip creation.

**Features:**
- Generate terminal blocks from conductor lists
- Customize terminal numbering
- Export terminal documentation

**Community:**
- 55 topics, 895 posts in forum
- Active development and support
- Available on GitHub

**Getting Started:**
- Forum: https://qelectrotech.org/forum/viewforum.php?id=14
- Python plugin example for QET

### Writing Your Own Scripts

#### Script Structure

QET scripts typically:

1. **Read** project/element files (XML)
2. **Process** the data (Python logic)
3. **Write** back to file or generate output

#### Example Workflow

```python
# Pseudo-code example
import xml.etree.ElementTree as ET

# Read QET project
project = ET.parse('myproject.qet')
root = project.getroot()

# Find all elements
for element in root.findall('.//element'):
    # Process element
    ref = element.get('id')
    print(f"Processing element: {ref}")

# Write back
project.write('myproject_modified.qet')
```

#### Common Tasks

**Reading Element Data:**
- Parse `.elmt` XML files
- Extract terminals, graphics, properties
- Access element libraries

**Modifying Projects:**
- Add/remove elements
- Change conductor properties
- Update numbering

**Generating Reports:**
- Extract element lists
- Generate nomenclature
- Create wiring diagrams

### Python Libraries Needed

```bash
# XML processing (built-in Python)
import xml.etree.ElementTree as ET

# For advanced tasks
pip install lxml  # Better XML support
```

### Forum Discussion

**Scripts Forum:** https://qelectrotech.org/forum/viewforum.php?id=14

Topics include:
- Auto-numbering scripts
- Cabinet layout generators
- Data extraction tools
- Batch processing examples

---

## Plugins

### Plugin System

QElectroTech supports **plugins** for deep integration.

#### Available Plugins

**Terminal Block Generator**
- Type: Python plugin
- Purpose: Automate terminal strip creation
- Community support: Yes
- Forum: Terminal block generator forum (55 topics)

#### Plugin Development

**Creating a Plugin:**

1. **Understand the plugin interface** — How QET calls your code
2. **Write plugin code** — Python or C++ depending on integration
3. **Package the plugin** — Place in QET plugins directory
4. **Test thoroughly** — Ensure stability
5. **Share with community** — Contribute to forum

**Plugin Directories:**

**Linux:**
```
~/.local/share/QElectroTech/plugins/
```

**Windows:**
```
%APPDATA%\QElectroTech\plugins\
```

**macOS:**
```
~/Library/Application Support/QElectroTech/plugins/
```

#### Plugin Examples

**Terminal Block Generator:**
- Generates terminal strips programmatically
- Processes conductor lists
- Creates nomenclature

**Potential Plugin Ideas:**
- Custom element library managers
- Report generators
- Import/export translators
- Design rule checkers
- Bill of materials tools

### Forum Discussions

**Code/Programming Forum:** https://qelectrotech.org/forum/viewforum.php?id=17 (91 topics, 1,231 posts)

**Scripts Forum:** https://qelectrotech.org/forum/viewforum.php?id=14 (33 topics, 374 posts)

---

## XML Manipulation

### File Formats

QElectroTech uses **XML-based formats** for extensibility:

#### Project Files (.qet)

Structure:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<project>
  <properties>
    <!-- Project metadata -->
  </properties>
  <diagrams>
    <diagram>
      <elements>
        <element id="..." type="..." x="..." y="...">
          <!-- Element properties -->
        </element>
      </elements>
      <conductors>
        <!-- Wire/conductor definitions -->
      </conductors>
    </diagram>
  </diagrams>
</project>
```

See: **[Project XML Structure](project_XML)**

#### Element Files (.elmt)

Structure:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<definition>
  <uuid>...</uuid>
  <names>
    <name>...</name>
  </names>
  <description>
    <!-- Graphics -->
  </description>
  <!-- Terminals, information -->
</definition>
```

See: **[Elements XML Structure](elements_XML)**

### Direct XML Processing

You can manipulate `.qet` and `.elmt` files directly:

**Reading:** Parse XML, extract data
**Modifying:** Change XML elements, save
**Creating:** Build XML from scratch

**Python Example:**

```python
import xml.etree.ElementTree as ET

# Read element file
tree = ET.parse('my_element.elmt')
root = tree.getroot()

# Find terminals
for terminal in root.findall('.//terminal'):
    x = terminal.get('x')
    y = terminal.get('y')
    print(f"Terminal at ({x}, {y})")

# Save modified file
tree.write('my_element_modified.elmt')
```

### Advantages

✅ Direct control over file contents  
✅ No API limitations  
✅ Work offline  
✅ Version control friendly  
✅ Tool-agnostic

### Limitations

⚠️ Must understand XML schema  
⚠️ No validation (can create invalid files)  
⚠️ Must close QET before modifying  
⚠️ Manual property handling

---

## C++ API

### Doxygen Documentation

For C++ developers building QET extensions or forks:

**[QElectroTech Doxygen API Docs](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)**

Includes:
- Class definitions and hierarchies
- Method signatures
- Property documentation
- Architecture overview
- Internal data structures

### Architecture Overview

**[QET Architecture Guide](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)**

Key components:
- **QetDiagramEditor** — Main diagram editing class
- **Element** — Represents diagram elements
- **Conductor** — Electrical connections
- **Project** — Manages diagrams
- **ElementsLocation** — Element collection management

### Building Extensions

**For C++ developers:**

1. **[Build QET from source](building)** — Get development environment
2. **Study architecture** — Understand class hierarchy
3. **Write extension** — Subclass or integrate
4. **Test thoroughly** — Verify functionality
5. **[Contribute](contributing)** — Consider merging upstream

### Development Resources

- **Source code:** https://github.com/qelectrotech/qelectrotech-source-mirror
- **Build guide:** **[Building QET](building)**
- **Contributing:** **[How to Contribute](contributing)**
- **API docs:** Doxygen (above)

---

## Common API Tasks

### Task: Extract All Element Data

**Goal:** List all elements in a project with properties

**Approach:** Parse `.qet` XML

```python
import xml.etree.ElementTree as ET

def extract_elements(qet_file):
    tree = ET.parse(qet_file)
    root = tree.getroot()
    
    elements = []
    for elem in root.findall('.//element'):
        elements.append({
            'id': elem.get('id'),
            'type': elem.get('type'),
            'x': elem.get('x'),
            'y': elem.get('y'),
        })
    return elements

# Usage
all_elements = extract_elements('myproject.qet')
for elem in all_elements:
    print(f"{elem['id']}: {elem['type']}")
```

### Task: Generate Bill of Materials

**Goal:** Create parts list from project

**Approach:**
1. Extract all elements
2. Count by type
3. Export to CSV

### Task: Auto-Number Elements

**Goal:** Automatically assign reference designators (S1, R1, etc.)

**Approach:**
1. Parse project
2. Identify element types
3. Assign sequential numbers
4. Write back to file

### Task: Batch Convert Projects

**Goal:** Process multiple `.qet` files

**Approach:**
1. Find all `.qet` files
2. Process each
3. Write output (PDF, CSV, etc.)

### Task: Create Custom Elements Programmatically

**Goal:** Generate element files from data

**Approach:**
1. Build XML structure
2. Define graphics/terminals
3. Write `.elmt` file
4. Import into QET

---

## Best Practices

### Script Development

✅ **Do:**
- Start with small test projects
- Test thoroughly before production use
- Version control your scripts
- Document what your script does
- Handle errors gracefully
- Back up project files before modifications

⚠️ **Don't:**
- Modify projects while QET is open
- Assume file format stability
- Skip error handling
- Distribute without testing
- Ignore XML schema
- Forget to commit/backup

### Performance

**For large projects:**
- Use streaming XML parsing if available
- Process incrementally
- Monitor memory usage
- Test with realistic data sizes

### Compatibility

**File format changes:**
- QET evolves; XML schema may change
- Test scripts with multiple QET versions
- Document version requirements
- Plan for migrations

---

## Community Resources

### Forums

**[Scripts Forum](https://qelectrotech.org/forum/viewforum.php?id=14)**
- 33 topics, 374 posts
- Share scripts and examples
- Get help with automation

**[Code/Programming Forum](https://qelectrotech.org/forum/viewforum.php?id=17)**
- 91 topics, 1,231 posts
- Discuss implementation
- Ask technical questions

**[Terminal Block Generator](https://qelectrotech.org/forum/viewforum.php?id=?)** (if available)
- Python plugin discussions
- Terminal automation examples

### Documentation

- **[Project XML Structure](project_XML)** — `.qet` file format
- **[Elements XML Structure](elements_XML)** — `.elmt` file format
- **[Doxygen API Docs](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)** — C++ reference
- **[Building QET](building)** — Development setup
- **[Contributing](contributing)** — Upstream contribution

### Repositories

- **[Main Repository](https://github.com/qelectrotech/qelectrotech-source-mirror)** — Source code
- **[Elements Repository](https://github.com/qelectrotech/qelectrotech-elements)** — Element libraries

---

## Getting Help

### Troubleshooting Scripts

1. **Check XML validity** — Use XML validator
2. **Test with sample file** — Start small
3. **Read error messages** — They're usually helpful
4. **Print debug info** — Add logging
5. **Ask on forum** — Share code and error

### Asking for Help

When posting on forums:
1. Describe what you're trying to do
2. Share relevant code (in code blocks)
3. Show error messages/output
4. Mention QET version
5. Attach small test file (if relevant)

### Example Forum Post

> **Title:** "Script to extract conductor properties"
>
> **Body:** I'm writing a Python script to extract all conductor information from my QET project and export to CSV. I'm getting an XML parsing error. Here's my code: [code block]
>
> **Error message:** [error output]
>
> QET version: 0.100
>
> Any help appreciated!

---

## Future API Development

### Planned Improvements

QET 2.0 refactoring will include:
- Better scripting support
- Plugin system improvements
- Database-backed access (SQLite)
- Programmatic file generation

See: **[Development Roadmap](development_roadmap)**

### Contributing to API

Have API requests or ideas?
- **[GitHub Discussions](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)** — Suggest features
- **[Forum](https://qelectrotech.org/forum/)** — Discuss ideas
- **[Contribute code](contributing)** — Implement improvements

---

## Quick Start

### 1. Simple Python Script

```python
# Extract elements from project
import xml.etree.ElementTree as ET

project = ET.parse('myproject.qet')
for elem in project.findall('.//element'):
    print(elem.get('id'))
```

### 2. Explore XML Files

```bash
# Extract and view project structure
unzip -c myproject.qet | head -50
```

### 3. Use Existing Plugin

- Browse forum for scripts
- Download Terminal Block Generator
- Follow plugin installation instructions
- Test with sample project

### 4. Join Community

- Visit **[Scripts Forum](https://qelectrotech.org/forum/viewforum.php?id=14)**
- Ask questions
- Share what you build

---

## Resources Summary

| Resource | Type | Purpose |
|----------|------|---------|
| **Doxygen Docs** | API Reference | C++ classes and methods |
| **XML Structure** | Format Docs | Project/element file format |
| **Scripts Forum** | Community | Share and discuss scripts |
| **Code Forum** | Community | Programming questions |
| **Source Code** | GitHub | Study implementation |
| **Building Guide** | Tutorial | Setup dev environment |
| **Contributing** | Guide | Submit code upstream |

---

## Next Steps

1. **Understand QET files** → Read **[Project XML](project_XML)** and **[Elements XML](elements_XML)**
2. **Write a test script** → Parse a sample `.qet` file
3. **Join the community** → **[Scripts Forum](https://qelectrotech.org/forum/viewforum.php?id=14)**
4. **Build something useful** → Create your first automation
5. **Share it** → Contribute to community

---

## Need Help?

- **[FAQ](faq)** — Common questions
- **[Forum](https://qelectrotech.org/forum/)** — Ask community
- **[GitHub Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Report bugs
- **[Contributing](contributing)** — Get involved