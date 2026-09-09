# Référence API

Étendez et automatisez QElectroTech grâce au scripting, aux plugins et à la manipulation XML.

---

## Aperçu

QElectroTech fournit plusieurs façons d'étendre les fonctionnalités et d'automatiser les workflows :

1. **Scripting** — Scripts Python pour automatisation
2. **Plugins** — Étendre avec des fonctionnalités personnalisées (Python, etc.)
3. **Manipulation XML** — Édition directe de fichiers pour outils personnalisés
4. **Doxygen API** — API C++ pour développeurs construisant des extensions

---

## Commencer

### Pour Qui Ce Guide

- **Développeurs** voulant étendre QET
- **Utilisateurs avancés** automatisant des workflows
- **Constructeurs d'outils** créant des utilitaires personnalisés
- **Chercheurs** traitant les fichiers QET programmatiquement

### Prérequis

- Connaissances de programmation de base (Python recommandé)
- Compréhension des formats de fichier QET (XML)
- Familiarité avec l'interface et la terminologie de QET

---

## Scripting

### Scripting Python

QElectroTech supporte le **scripting Python** pour les tâches d'automatisation.

#### Cas d'Utilisation Disponibles

- **Génération de blocs terminaux** — Créer automatiquement les bandes terminales
- **Auto-numérotation** — Numéroter programmatiquement les éléments et conducteurs
- **Opérations par lot** — Traiter plusieurs diagrammes
- **Export de données** — Extraire les informations des projets
- **Rapports personnalisés** — Générer une documentation spécialisée

#### Générateur de Bloc Terminal (Exemple)

Le **Générateur de Bloc Terminal** est un plugin Python contribué par la communauté qui automatise la création de bandes terminales.

**Fonctionnalités :**
- Générer des blocs terminaux à partir des listes de conducteurs
- Personnaliser la numérotation des bornes
- Exporter la documentation terminale

**Communauté :**
- 55 sujets, 895 messages au forum
- Développement et support actif
- Disponible sur GitHub

**Débuter :**
- Forum : https://qelectrotech.org/forum/viewforum.php?id=14
- Exemple de plugin Python pour QET

### Écrire Vos Propres Scripts

#### Structure des Scripts

Les scripts QET généralement :

1. **Lisent** les fichiers projet/élément (XML)
2. **Traitent** les données (logique Python)
3. **Écrivent** vers un fichier ou génèrent une sortie

#### Exemple de Workflow

```python
# Pseudo-code exemple
import xml.etree.ElementTree as ET

# Lire projet QET
project = ET.parse('monprojet.qet')
root = project.getroot()

# Trouver tous les éléments
for element in root.findall('.//element'):
    # Traiter l'élément
    ref = element.get('id')
    print(f"Traitement l'élément : {ref}")

# Écrire
project.write('monprojet_modifie.qet')
```

#### Tâches Courantes

**Lecture des Données d'Élément :**
- Analyser les fichiers XML `.elmt`
- Extraire les bornes, graphiques, propriétés
- Accéder aux bibliothèques d'éléments

**Modification des Projets :**
- Ajouter/supprimer des éléments
- Modifier les propriétés des conducteurs
- Mettre à jour la numérotation

**Génération de Rapports :**
- Extraire les listes d'éléments
- Générer la nomenclature
- Créer des diagrammes de câblage

### Bibliothèques Python Nécessaires

```bash
# Traitement XML (Python intégré)
import xml.etree.ElementTree as ET

# Pour les tâches avancées
pip install lxml  # Meilleur support XML
```

### Discussion du Forum

**Forum des Scripts :** https://qelectrotech.org/forum/viewforum.php?id=14

Les sujets incluent :
- Scripts d'auto-numérotation
- Générateurs de mise en page armoire
- Outils d'extraction de données
- Exemples de traitement par lot

---

## Plugins

### Système de Plugins

QElectroTech supporte les **plugins** pour une intégration profonde.

#### Plugins Disponibles

**Générateur de Bloc Terminal**
- Type : Plugin Python
- Objectif : Automatiser la création de bandes terminales
- Support communautaire : Oui
- Forum : Forum du générateur de bloc terminal (55 sujets)

#### Développement de Plugin

**Créer un Plugin :**

1. **Comprendre l'interface du plugin** — Comment QET appelle votre code
2. **Écrire le code du plugin** — Python ou C++ en fonction de l'intégration
3. **Empaqueter le plugin** — Placer dans le répertoire des plugins QET
4. **Tester complètement** — Assurer la stabilité
5. **Partager avec la communauté** — Contribuer au forum

**Répertoires de Plugin :**

**Linux :**
```
~/.local/share/QElectroTech/plugins/
```

**Windows :**
```
%APPDATA%\QElectroTech\plugins\
```

**macOS :**
```
~/Library/Application Support/QElectroTech/plugins/
```

#### Exemples de Plugin

**Générateur de Bloc Terminal :**
- Génère les bandes terminales programmatiquement
- Traite les listes de conducteurs
- Crée la nomenclature

**Idées de Plugin Potentielles :**
- Gestionnaires de bibliothèque d'éléments personnalisés
- Générateurs de rapports
- Traducteurs import/export
- Vérificateurs de règles de conception
- Outils de nomenclature

### Discussions du Forum

**Forum Code/Programmation :** https://qelectrotech.org/forum/viewforum.php?id=17 (91 sujets, 1.231 messages)

**Forum Scripts :** https://qelectrotech.org/forum/viewforum.php?id=14 (33 sujets, 374 messages)

---

## Manipulation XML

### Format de Fichier Projet (.qet)

Les projets QET sont stockés au format XML. Structure de base :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project>
  <properties>
    <author>Nom</author>
    <date>2026-01-01</date>
    <title>Mon Projet</title>
  </properties>
  <diagrams>
    <diagram name="Schema 1">
      <elements>
        <element name="S1" type="..." x="10" y="20">
          <!-- données d'élément -->
        </element>
      </elements>
      <conductors>
        <conductor num="1">
          <!-- données de conducteur -->
        </conductor>
      </conductors>
    </diagram>
  </diagrams>
</project>
```

### Format de Fichier Élément (.elmt)

Les éléments personnalisés utilisent le format XML :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<definition version="0.100">
  <uuid uuid="..."/>
  <names>
    <name lang="en">Mon Élément</name>
    <name lang="fr">Mon Élément</name>
  </names>
  <informations>...</informations>
  <description>Description de l'élément</description>
  <kindInformations>
    <kindInformation name="type">switch</kindInformation>
  </kindInformations>
  <graphic>
    <!-- Éléments graphiques -->
  </graphic>
  <terminals>
    <!-- Définitions de bornes -->
  </terminals>
</definition>
```

### Édition de Fichiers

Vous pouvez directement modifier les fichiers XML :

1. **Extraire** le fichier `.qet` (renommer en `.zip`)
2. **Éditer** les fichiers XML à l'intérieur
3. **Compresser** et renommer en `.qet`
4. **Ouvrir** dans QET

### Parsing XML en Python

```python
import xml.etree.ElementTree as ET

# Charger projet
tree = ET.parse('myproject.qet')
root = tree.getroot()

# Parcourir les éléments
for elem in root.findall('.//element'):
    name = elem.get('name')
    elem_type = elem.get('type')
    print(f"Élément : {name}, Type : {elem_type}")

# Sauvegarder les modifications
tree.write('myproject_modified.qet', encoding='UTF-8')
```

---

## Ressources Supplémentaires

- **[Construire QET](building-FR)** — Compiler à partir de la source
- **[Contribuer à QET](contributing-FR)** — Guide de contribution de code
- **[API Doxygen](https://download.qelectrotech.org/qet/doxygen/html/)** — Référence API C++
- **[Forum Scripts](https://qelectrotech.org/forum/viewforum.php?id=14)** — Discuter et partager
- **[Forum Code](https://qelectrotech.org/forum/viewforum.php?id=17)** — Questions de développement

---

**[🌐 Choisir la Langue](languages)** — English · Français · Deutsch