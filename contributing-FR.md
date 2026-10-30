# Contribuer à QElectroTech

Merci de votre intérêt pour contribuer à QElectroTech ! Ce guide explique comment s'impliquer, de la signalisation des bugs à l'écriture de code.

**Liens rapides :**
- **[Problèmes à traiter](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — 30+ problèmes ont besoin d'aide
- **[Référentiel source](https://github.com/qelectrotech/qelectrotech-source-mirror)** — Accueil GitHub
- **[Forum](https://forum.qelectrotech.org/)** — Discussion communautaire
- **[CONTRIBUTING.md](https://github.com/qelectrotech/qelectrotech-source-mirror/blob/master/CONTRIBUTING.md)** — Directives officielles (dans le référentiel)

## Façons de Contribuer

### Signaler les Bugs

Vous avez trouvé un problème ? Aidez-nous à le corriger :

1. **Recherchez** les [problèmes existants](https://github.com/qelectrotech/qelectrotech-source-mirror/issues) pour éviter les doublons
2. **Créez un problème** avec :
   - Description claire du problème
   - Étapes pour reproduire
   - Comportement attendu vs réel
   - Votre version QET et OS
   - Captures d'écran si utile

### Suggérer des Fonctionnalités

Vous avez une idée ? Partagez-la :

1. **Recherchez** les [discussions](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions) pour voir si elle a été discutée
2. **Ouvrez une discussion** expliquant :
   - Ce que vous voulez faire
   - Pourquoi ce serait utile
   - Toute approche alternative

### Écrire de la Documentation

Aidez à améliorer ce wiki et d'autres documentations :

1. Voir **[Contribution au Wiki](contributor_to_wiki_guidelines)**
2. Aider à traduire la documentation
3. Créer des tutoriels ou des guides pour les workflows courants

### Créer des Éléments Personnalisés

Partager vos bibliothèques d'éléments avec la communauté :

1. **[Apprenez à créer des éléments](elements_XML)**
2. Publier sur le **[Référentiel d'Éléments](https://github.com/qelectrotech/qelectrotech-elements)**
3. Rejoindre l'équipe de maintenance des éléments

### Contribuer au Code

Prêt à coder ? Suivez ces étapes :

---

## Commencer avec les Contributions de Code

### Prérequis

Vous aurez besoin de :

**Compétences en Programmation :**
- **C++** — QET est écrit en C++17
- **Framework Qt** — Qt 6 (Qt 5 n'est plus pris en charge)
- **Git** — Contrôle de version ; essentiel pour la collaboration

**Outils et Connaissances :**
- **[Construire QET à partir de la source](building-FR)** — Capable de compiler le projet
- **CMake** — Système de construction utilisé par QET
- **Compréhension de :**
  - Fondamentaux du Framework Qt (signaux/slots, widgets, modèles)
  - Traitement XML (QET utilise XML pour les fichiers)
  - La **[structure du codebase](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)**

**Recommandé :**
- Une certaine familiarité avec les schémas électriques (aide à comprendre le domaine)
- Expérience avec le workflow de contribution open-source

### Technologies Clés

| Composant | Technologie | Utilisation |
|-----------|-----------|-----|
| **Framework GUI** | Qt 6 | Interface utilisateur, multi-plateforme |
| **Langage** | C++ | Logique d'application principale |
| **Système de Construction** | CMake | Configuration et compilation |
| **Tests** | Qt Test, Catch2 | Framework de test unitaire |
| **Documentation** | Doxygen | Génération de documentation API |
| **Traductions** | Qt Linguist | Internationalisation (i18n) |
| **Formats de Fichier** | XML | Projets (.qet), éléments (.elmt), blocs de titre |
| **VCS** | Git | Contrôle de version (GitHub) |

### Configuration de Votre Environnement de Développement

1. **Forkez** le référentiel sur GitHub :
   - Visitez [https://github.com/qelectrotech/qelectrotech-source-mirror](https://github.com/qelectrotech/qelectrotech-source-mirror)
   - Cliquez sur le bouton "Fork"
   - Crée votre propre copie

2. **Clonez** votre fork localement (avec sous-modules) :
   ```bash
   git clone --recursive https://github.com/YOUR_USERNAME/qelectrotech-source-mirror.git
   cd qelectrotech-source-mirror
   ```

3. **Ajoutez le contrôle à distance upstream** pour suivre le référentiel principal :
   ```bash
   git remote add upstream https://github.com/qelectrotech/qelectrotech-source-mirror.git
   ```

4. **Créez une branche de fonctionnalité** pour votre travail :
   ```bash
   git checkout -b fix/issue-123
   # ou
   git checkout -b feature/ma-fonctionnalite
   # Nommage de branche : fix/*, feature/*, docs/*, refactor/*, etc.
   ```

5. **Configurez l'utilisateur Git** (s'il n'est pas déjà fait) :
   ```bash
   git config user.name "Votre Nom"
   git config user.email "votre.email@exemple.com"
   ```

6. **[Construire à partir de la source](building-FR)** pour assurer que l'environnement fonctionne :
   ```bash
   mkdir build && cd build
   cmake ..
   cmake --build . --config Release
   ```

### Apporter des Modifications

1. **Comprendre le problème/la fonctionnalité :**
   - Lire le [problème GitHub](https://github.com/qelectrotech/qelectrotech-source-mirror/issues) attentivement
   - Poster un commentaire si flou ("Je voudrais travailler sur ceci")
   - Discuter de l'approche avec les responsables pour les changements majeurs

2. **Écrire du code propre et maintenable :**
   - Suivre le **[style de code](code_style)** (en anglais), et ne formater que les lignes que vous modifiez
   - **Un changement logique par commit** — ne pas mélanger les correctifs non liés
   - **Messages de commit significatifs** — expliquer POURQUOI, pas juste QUOI
   - **Commenter légèrement :** Seule la logique complexe nécessite des commentaires
   - Garder les fonctions concentrées et petites

3. **Directives de style de code :** voir **[Code style](code_style)** (en
   anglais) — tabulations, 80 colonnes, `Type *nom`, membres `m_`, textes
   `tr()` en anglais, et comment ne formater que les lignes modifiées.

4. **Ajouter des tests pour les nouvelles fonctionnalités :**
   - Framework de test : **Qt Test** (`tests/qttest`) ou **Catch2** (`tests/catch`)
   - Écrire des tests unitaires qui vérifient vos modifications
   - S'assurer que les tests existants passent toujours : `ctest`
   - Exécuter : `cmake --build . && ctest`

5. **Créer localement et tester :**
   ```bash
   cd build
   cmake --build . --config Release
   ctest  # Exécuter les tests
   ./qelectrotech  # Tester l'application manuellement
   ```

6. **Gardez votre branche à jour avec upstream :**
   ```bash
   git fetch upstream
   git rebase upstream/master
   # ou fusionner si vous préférez : git merge upstream/master
   ```

### Soumettre Votre Contribution

1. **Poussez** votre branche vers votre fork :
   ```bash
   git push origin fix/issue-123
   ```

2. **Créez une Pull Request (PR)** sur GitHub :
   - Allez à votre fork → Bouton "Create Pull Request"
   - **Titre :** Court, descriptif (p. ex., "Corriger la gestion de coordonnées NaN lors du chargement d'éléments")
   - **Description :** Inclure :
     - Quel problème cela résout ?
     - Comment votre solution fonctionne-t-elle ?
     - Captures d'écran pour les modifications de l'interface
     - Tests ajoutés
     - Problèmes associés : "Fixes #781" ou "Closes #782"
   - **Base :** Définir sur la branche `master`
   - **Draft PR :** Marquer comme Draft si toujours en cours

3. **Répondre aux commentaires :**
   - Les responsables examineront votre code
   - Traiter les commentaires et les suggestions
   - Pousser des commits supplémentaires à la même branche (met à jour automatiquement la PR)
   - Soyez patient et collaboratif

4. **Gardez la PR à jour** si la branche principale change :
   ```bash
   git fetch upstream
   git rebase upstream/master
   git push --force-with-lease origin fix/issue-123
   ```

5. **Célébrez !** 🎉 Une fois approuvée et fusionnée, votre contribution fait partie de QET

---

## Qualité du Code et Normes

### Formatage du Code

Ne formatez que les lignes que vous avez modifiées, jamais des fichiers
entiers : le fichier `.clang-format` du dépôt ne correspond pas au code et
réécrirait un tiers ou plus de chaque fichier. La page
**[Code style](code_style)** (en anglais) donne une configuration conforme au
code et la commande pour ne l'appliquer qu'à vos lignes :

```bash
git clang-format --style=file:$HOME/qet-house.clang-format --diff upstream/master
```

### Documentation

- **Commentaires en ligne :** Uniquement pour la logique non évidente
- **Documentation des fonctions :** Utiliser le style Doxygen pour les API publiques
- **Messages de commit :** Clairs, descriptifs, expliquent pourquoi pas juste quoi

### Tests

- **Tests unitaires :** Écrire des tests pour les nouvelles fonctionnalités
- **Exécuter les tests existants :** S'assurer que vous ne cassez rien
- **Couverture des tests :** Plus de tests = meilleure confiance

### Directives de Message de Commit

Bonne structure de message de commit :

```
Bref résumé en une ligne (50 caractères ou moins)

Explication plus longue du changement. Expliquez le problème,
votre solution, et tous les compromis ou considérations.
Garder à une largeur de ligne de 72 caractères.

Fixes #123
```

Exemples :
- ✅ "Corriger la validation de coordonnées NaN lors du chargement d'élément"
- ✅ "Ajouter la fonctionnalité de générateur de bande terminale avec tests"
- ❌ "Correction du bug"
- ❌ "Mise à jour du code"

### Révision du Code

- Les responsables examineront votre code
- Les commentaires visent à l'amélioration, pas à la critique personnelle
- Soyez ouvert aux suggestions
- Demandez des clarifications si quelque chose n'est pas clair

---

## Ressources et Aide

### Où Chercher de l'Aide

- **[Documentation du Développeur](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)** — Architecture et référence d'API
- **[Forum](https://forum.qelectrotech.org/)** — Posez des questions à la communauté
- **[GitHub Discussions](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)** — Demandes de conception et idées
- **[Building QET](building-FR)** — Instructions de compilation
- **[Code Examples](https://github.com/qelectrotech/qelectrotech-source-mirror/tree/master/sources)** — Voir comment c'est implémenté

### Communication

- **Soyez respectueux** — Nous sommes tous ici pour améliorer QET
- **Soyez clair** — Expliquez ce que vous essayez d'accomplir
- **Demandez de l'aide** — Ne pas avoir peur de poser des questions
- **Célébrez les contributions** — Reconnaître le travail des autres

---

## Merci de Contribuer ! 🎉

Vos contributions aident QElectroTech à devenir un meilleur outil pour tous. Que ce soit un correctif de bug, une nouvelle fonctionnalité, une documentation ou une traduction, votre travail est apprécié !

**Questions ?** Rejoignez le **[Forum](https://forum.qelectrotech.org/)** ou posez une question sur **[GitHub Discussions](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)**.

---

**[🌐 Choisir la Langue](languages)** — English · Français · Deutsch