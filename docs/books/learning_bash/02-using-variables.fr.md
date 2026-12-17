---
title: Bash - Utilisation de variables
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - formation
  - bash scripting
  - bash
---

# Bash - Utilisation de Variables

Le but de ce chapitre est de vous aider à utiliser des variables dans vos scripts en `bash`.

****

**Objectifs** : dans ce chapitre, vous apprendrez à :

:heavy_check_mark: Enregistrer des informations pour une utilisation ultérieure ;  
:heavy_check_mark: Supprimer et verrouiller des variables ;  
:heavy_check_mark: Utiliser des variables d'environnement ;  
:heavy_check_mark: Exécuter des commandes de substitution ;

:checkered_flag: **linux**, **script**, **bash**, **variable**

**Connaissances** : :star: :star:  
**Complexité** : :star:

**Temps de lecture** : 11 minutes

****

## Stockage des informations pour une utilisation ultérieure

Comme dans n'importe quel langage de programmation, le script shell utilise des variables. Elles sont destinées pour stocker des informations en mémoire pour être réutilisées au besoin au cours de l'exécution du script.

Une variable est créée quand son contenu lui est assigné. Elle demeure valide jusqu’à la fin de l’exécution du script ou sur demande explicite de l’auteur du script. Comme le script est exécuté de manière séquentielle, du début à la fin, il est impossible d’appeler une variable avant qu’elle ne soit créée.

Le contenu d'une variable peut être modifié pendant l'exécution du script, car la variable continue d'exister jusqu'à la fin du script. Si le contenu est supprimé, la variable demeure active, mais ne contient plus rien.

La notion de type de variable dans un script shell est possible mais est peu utilisée. Le contenu d'une variable est toujours un caractère ou une chaîne.

```bash
#!/usr/bin/env bash

#
# Author : Rocky Documentation Team
# Date: March 2022
# Version 1.0.0: Save in /root the files passwd, shadow, group, and gshadow
#

# Global variables
FILE1=/etc/passwd
FILE2=/etc/shadow
FILE3=/etc/group
FILE4=/etc/gshadow

# Destination folder
DESTINATION=/root

# Clear the screen
clear

# Launch the backup
echo "Starting the backup of $FILE1, $FILE2, $FILE3, $FILE4 to $DESTINATION:"

cp $FILE1 $FILE2 $FILE3 $FILE4 $DESTINATION

echo "Backup ended!"
```

Ce script illustre l'utilisation de variables. Le nom d’une variable doit commencer par une lettre, mais peut contenir n’importe quelle séquence de lettres non accentuées ou de chiffres. À l’exception du trait de soulignement `_`, les caractères spéciaux ne sont pas autorisés.

Par convention, les variables créées par un utilisateur ont un nom en minuscule. Ce nom doit être choisi avec soin afin de ne pas être trop évasif ou trop compliqué. Cependant, une variable peut être nommée avec des lettres majuscules, comme dans l'exemple, si c'est une variable globale qui ne doit pas être modifiée par le programme.

Le caractère `=` affecte un contenu à une variable :

```bash
variable=value
rep_name="/home"
```

Il n'y a pas d'espace avant ou après le signe `=`.

Une fois la variable créée, elle peut être utilisée en la faisant précéder du symbole du dollar $.

```bash
file=file_name
touch $file
```

Il est fortement recommandé de protéger les variables à l’aide de guillemets droits, comme dans l’exemple ci-dessous :

```bash
file=file name
touch $file
touch "$file"
```

Comme le contenu de la variable contient un espace, le premier `touch` créera 2 fichiers tandis que le second `touch` créera un fichier dont le nom contiendra un espace.

Pour isoler le nom de la variable du reste du texte, vous devez utiliser des guillemets droits ou des accolades :

```bash
file=file_name
touch "$file"1
touch ${file}1
```

**L'utilisation systématique des accolades est recommandée.**

L’utilisation d’apostrophes empêche l’interprétation des caractères spéciaux.

```bash
message="Hello"
echo "This is the content of the variable message: $message"
Here is the content of the variable message: Hello
echo 'Here is the content of the variable message: $message'
Here is the content of the variable message: $message
```

## Suppression et Verrouillage de Variables

La commande `unset` permet de supprimer une variable.

Exemple :

```bash
name="NAME"
firstname="Firstname"
echo "$name $firstname"
NAME Firstname
unset firstname
echo "$name $firstname"
NAME
```

Les commandes `readonly` ou `typeset -r` verrouillent une variable.

Exemple :

```bash
name="NAME"
readonly name
name="OTHER NAME"
bash: name: read-only variable
unset name
bash: name: read-only variable
```

!!! note "Remarque "

    Un `set -u` au début du script arrêtera l'exécution du script si des variables non déclarées sont utilisées.

## Utilisation de Variables d'Environnement

Les **variables d’environnement** et les **variables système** sont des variables utilisées par le système pour son fonctionnement. Par convention elles sont nommées avec des lettres majuscules.

Comme toutes les variables, elles peuvent être affichées lors de l’exécution d’un script. Même si cela est fortement déconseillé, ils peuvent également être modifiés.

La commande `env` affiche toutes les variables d’environnement utilisées.

La commande `set` affiche toutes les variables système utilisées.

Parmi les dizaines de variables d’environnement, plusieurs présentent un intérêt particulier pour une utilisation dans un script shell :

| Variables                       | Description                                                                 |
| ------------------------------- | --------------------------------------------------------------------------- |
| `HOSTNAME`                      | Nom d'hôte de la machine.                                                   |
| `USER`, `USERNAME` et `LOGNAME` | Nom de l'utilisateur connecté à la session.                                 |
| `PATH`                          | Chemin de recherche des commandes.                                          |
| `PWD`                           | Répertoire courant, mis à jour chaque fois que la commande cd est exécutée. |
| `HOME`                          | Répertoire de connexion.                                                    |
| `$$`                            | ID du processus d'exécution du script.                                      |
| `$?`                            | Renvoie le code de la dernière commande exécutée.                           |

La commande `export` permet d’exporter une variable.

Une variable locale ou globale dans le contexte du script n’est valide que dans l’environnement du processus du script shell. Pour que les **processus enfants** du script connaissent les variables et leur contenu, celles-ci doivent être exportées.

La modification d’une variable exportée dans un processus enfant ne peut pas être répercutée sur le processus parent.

!!! note "Remarque"

    Sans option, la commande `export` affiche le nom et les valeurs des variables exportées dans l’environnement.

## Commandes de Remplacement

Il est possible de stocker le résultat d’une commande dans une variable.

!!! note "Remarque"

    Cette opération n’est valide que pour les commandes qui renvoient un message à la fin de leur exécution.

La syntaxe pour sous-exécuter une commande est la suivante :

```bash
variable=`command`
variable=$(command) # Syntaxe recommandée
```

Exemple :

```bash
day=`date +%d`
homedir=$(pwd)
```

Compte tenu de tout ce que nous venons de voir, notre script de sauvegarde pourrait ressembler à ceci :

```bash
#!/usr/bin/env bash

#
# Author : Rocky Documentation Team
# Date: March 2022
# Version 1.0.0: Save in /root the files passwd, shadow, group, and gshadow
# Version 1.0.1: Adding what we learned about variables
#

# Global variables
FILE1=/etc/passwd
FILE2=/etc/shadow
FILE3=/etc/group
FILE4=/etc/gshadow

# Destination folder
DESTINATION=/root

## Readonly variables
readonly FILE1 FILE2 FILE3 FILE4 DESTINATION

# A folder name with the day's number
dir="backup-$(date +%j)"

# Clear the screen
clear

# Launch the backup
echo "****************************************************************"
echo "     Backup Script - Backup on ${HOSTNAME}                      "
echo "****************************************************************"
echo "The backup will be made in the folder ${dir}."
echo "Creating the directory..."
mkdir -p ${DESTINATION}/${dir}

echo "Starting the backup of ${FILE1}, ${FILE2}, ${FILE3}, ${FILE4} to ${DESTINATION}/${dir}:"

cp ${FILE1} ${FILE2} ${FILE3} ${FILE4} ${DESTINATION}/${dir}

echo "Backup ended!"

# The backup is noted in the system event log:
logger "Backup of system files by ${USER} on ${HOSTNAME} in the folder ${DESTINATION}/${dir}."
```

Exécution du script de sauvegarde :

```bash
sudo ./backup.sh
```

ce qui nous donnera :

```bash
****************************************************************
     Backup Script - Backup on desktop                      
****************************************************************
The backup will be made in the folder backup-088.
Creating the directory...
Starting the backup of /etc/passwd, /etc/shadow, /etc/group, /etc/gshadow to /root/backup-088:
Backup ended!
```
