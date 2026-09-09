# Référence Interface de Ligne de Commande

Guide complet des options et fonctionnalités de l'interface CLI de QElectroTech.

## Options de Base

### Affichage de l'Aide

```bash
qelectrotech --help
qelectrotech -h
```

Affiche toutes les options disponibles.

### Version

```bash
qelectrotech --version
qelectrotech -v
```

Affiche la version de QElectroTech.

## Ouvrir des Fichiers

### Ouvrir un Projet

```bash
qelectrotech myproject.qet
qelectrotech /chemin/vers/project.qet
```

Ouvre le fichier de projet spécifié.

### Ouvrir Plusieurs Projets

```bash
qelectrotech project1.qet project2.qet project3.qet
```

Ouvre plusieurs fichiers.

## Export Headless

### Exporter en PDF

```bash
qelectrotech project.qet --export-pdf output.pdf
```

Exporte le projet en PDF.

### Exporter en PNG

```bash
qelectrotech project.qet --export-png output.png --dpi 300
```

Exporte en PNG avec résolution spécifiée.

### Exporter en SVG

```bash
qelectrotech project.qet --export-svg output.svg
```

Exporte en format vectoriel SVG.

## Options de Contrôle

### Mode Headless

```bash
qelectrotech --headless project.qet --export-pdf output.pdf
```

Exécute sans interface graphique.

### Répertoire de Travail

```bash
qelectrotech --wd /chemin/vers/workdir project.qet
```

Définit le répertoire de travail.

### Fichier de Log

```bash
qelectrotech --log-file output.log project.qet
```

Écrit les logs dans un fichier.

## Automatisation et Scripting

### Scripting Batch

```bash
# Convertir 100 fichiers
for f in *.qet; do
  qelectrotech "$f" --export-pdf "${f%.qet}.pdf"
done
```

### Résultats d'Export

Les exports créent des fichiers dans le répertoire spécifié. Exemple :

```bash
qelectrotech schematic.qet --export-pdf output/ --dpi 150
```

Crée `output/schematic.pdf` avec résolution 150 DPI.

## Variables d'Environnement

```bash
# Définir le répertoire des plugins
export QET_PLUGIN_PATH=/chemin/vers/plugins

# Définir le répertoire des éléments
export QET_ELEMENT_PATH=/chemin/vers/elements

# Lancer QET
qelectrotech project.qet
```

## Exemples Courants

### Conversion par Lot

```bash
#!/bin/bash
for qet in *.qet; do
  qelectrotech "$qet" --headless --export-pdf "${qet%.qet}.pdf"
  echo "Converti: $qet"
done
```

### Exporter avec Dossier

```bash
qelectrotech project.qet \
  --headless \
  --export-pdf ./exports/diagram.pdf \
  --dpi 300
```

### Traitement Automatisé

```bash
# Traiter, exporter et archiver
qelectrotech data/circuit.qet \
  --headless \
  --export-svg output/circuit.svg
```

## Ressources

- **[Contribuer](contributing-FR)** — Guide de contribution
- **[Référence API](api_reference-FR)** — Scripting et plugins Python
- **[Forum](https://forum.qelectrotech.org/)** — Support communautaire

---

**[🌐 Choisir la Langue](languages)** — English · Français · Deutsch
