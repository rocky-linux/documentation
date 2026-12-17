---
title: Bash - le premier script
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - formation
  - bash scripting
  - bash
---

# Bash - Premier script

Le but de ce chapitre est de vous aider à réaliser votre premier script en `bash`.

****

**Objectifs** : Dans ce chapitre, vous apprendrez à :

:heavy_check_mark: Écrire votre premier script en `bash` ;  
:heavy_check_mark: Exécuter votre premier script ;  
:heavy_check_mark: Spécifier quel `shell` utiliser avec le dénommé `shebang`.

:checkered_flag: **linux**, **script**, **bash**

**Connaissances** : :star:  
**Complexité** : :star:

**Temps de lecture** : 11 minutes

****

## Mon premier script

Pour commencer à écrire un script shell, il est commode d'utiliser un éditeur de texte qui supporte la coloration syntaxique.

`vim`, par exemple, est un outil adéquat pour ce faire.

Le nom du script doit respecter certaines règles importantes :

* aucun nom de commandes existantes ;
* uniquement des caractères alphanumériques, des traits d’union ou des traits de soulignement (aucun espace, caractère spécial ou accentué) ;
* extension .sh pour indiquer qu'il s'agit d'un script shell.

!!! note "Remarque"

    L'auteur utilise le "$" tout au long de ce tutoriel pour indiquer l'invite de commande de l'utilisateur.

```bash
#!/usr/bin/env bash
#
# Author: Rocky Documentation Team
# Date: March 2022
# Version 1.0.0: Displays the text "Hello world!"
#

# Displays a text on the screen:
echo "Hello world!"
```

Pour pouvoir exécuter ce script, comme argument de bash :

```bash
$ bash hello-world.sh
Hello world!
```

Ou, plus simplement, après lui avoir accordé les permissions d’exécution :

```bash
$ chmod u+x ./hello-world.sh
$ ./hello-world.sh
Hello world!
```

!!! note "Remarque"

    Pour exécuter le script, il doit être lancé avec `./` devant son nom lorsque vous êtes dans le répertoire où se trouve le script. S’il ne se trouve pas dans ce répertoire, vous devrez l’appeler en indiquant le chemin d’accès complet au script, OU le placer dans un répertoire inclus dans votre variable d’environnement PATH (exemples : `/usr/local/sbin`, `/usr/local/bin`, etc.)
    L'interpréteur refusera d'exécuter un script présent dans le répertoire courant sans indiquer un chemin (ici avec `./` devant lui).
    
    La commande `chmod` ne doit être appliquée qu'une seule fois sur un script nouvellement créé.

La première ligne à écrire dans n'importe quel script est d'indiquer le nom du binaire du shell à utiliser pour le lancer. Si vous voulez utiliser le shell `ksh` ou le langage interprété `python`, vous devrez remplacer la ligne :

```bash
#!/usr/bin/env bash
```

par :

```bash
#!/usr/bin/env ksh
```

ou :

```bash
#!/usr/bin/env python
```

Cette première ligne est appelée `shebang`. Elle commence par les caractères `#!` suivis du chemin vers le binaire de l'interpréteur de commande à utiliser.

!!! hint "À propos du shebang"

    Vous avez peut-être rencontré le « shebang » dans un script que vous avez consulté qui ne contient pas la section « env » et contient simplement l'interpréteur à utiliser. (Exemple : `#!/bin/bash`). La méthode de l'auteur est considérée comme la méthode recommandée et appropriée pour formater le "shebang".
    
    Pourquoi la méthode de l'auteur est-elle recommandée ? Afin d'assurer la portabilité du script. Si, pour une raison quelconque, l'interpréteur devait exister dans un répertoire complètement différent, l'interpréteur serait **encore** trouvé si vous utilisiez la méthode de l'auteur.

Tout au long du processus d'écriture, vous devriez penser à la relecture du script, en utilisant les commentaires en particulier :

* une présentation générale, au début, pour indiquer le but du script, son auteur, sa version, son utilisation, etc.
* le long du code pour aider à comprendre les actions.

Les commentaires peuvent être placés soit sur une ligne séparée, soit à la fin d'une ligne contenant une commande.

Exemple :

```bash
# This program displays the date
#
date # This line is the line that displays the date!
```
