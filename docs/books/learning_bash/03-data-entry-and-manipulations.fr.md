---
title: Bash - Saisie de données et traitement
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - formation
  - bash scripting
  - bash
---

# Bash - Saisie de données et traitement

Dans ce chapitre, vous apprendrez comment faire interagir vos scripts avec les utilisateurs et traiter les données.

****

**Objectifs**: Dans ce chapitre, vous apprendrez à :

:heavy_check_mark: lire l'entrée d'un utilisateur ;  
:heavy_check_mark: manipuler les entrées de données ;  
:heavy_check_mark: utiliser des arguments à l'intérieur d'un script ;  
:heavy_check_mark: gérer les variables positionnelles ;

:checkered_flag: **linux**, **script**, **bash**, **variables**

**Connaissances **: :star: :star:  
**Complexité **: :star: :star:

**Temps de lecture** : 11 minutes

****

Selon sa finalité, le script pourrait avoir besoin d'informations soit au lancement, soit pendant son exécution. Ces renseignements, qui ne sont pas prédéterminés lors de la rédaction du script, peuvent provenir de fichiers, être fournis par l’utilisateur ou être transmis sous forme d’arguments au moment de l’exécution de la commande du script, à l’instar de nombreuses commandes Linux.

## La commande `read`

La commande `read` permet de saisir une chaîne de caractères et de la stocker dans une variable.

Syntaxe de la commande `read` :

```bash
read [-n X] [-p] [-s] [variable]
```

Le premier exemple ci-dessous vous demande deux variables en entrée : « name » et « firstname ». Toutefois, comme aucun message ne vous y invite, vous devez savoir à l’avance que c’est le cas. Dans le cas de cette entrée particulière, chaque donnée d’entrée serait séparée par un espace.  Le deuxième exemple demande la variable « name » en incluant le texte de l’invite :

```bash
read name firstname
read -p "Please type your name: " name
```

| Option | Function                                 |
| ------ | ---------------------------------------- |
| `-p`   | Affiche un message de prompt.            |
| `-n`   | Limite le nombre de caractères à saisir. |
| `-s`   | Masque l'entrée.                         |

Lorsque l’option `-n` est utilisée, l’interpréteur de commandes valide automatiquement la saisie après le nombre de caractères spécifié. L'utilisateur n'a pas à appuyer sur la touche ++enter++.

```bash
read -n5 name
```

La commande `read` permet d’interrompre temporairement l’exécution du script pendant que l’utilisateur saisit des informations. La saisie de l’utilisateur est décomposée en mots affectés à une ou plusieurs variables prédéfinies. Les mots sont des chaînes de caractères séparées par le séparateur de champ.

La fin de l'entrée est déterminée en appuyant sur la touche ++enter++.

Une fois la saisie validée, chaque mot sera stocké dans la variable prédéfinie.

La division des mots est définie par le caractère séparateur de champs. Ce séparateur est stocké dans la variable système `IFS` (**Internal Field Separator**).

```bash
set | grep IFS
IFS=$' \t\n'
```

Par défaut, l'IFS contient l'espace, tab et line feed.

Lorsqu’elle est utilisée sans préciser de variable, cette commande met simplement le script en pause. Le script poursuit son exécution une fois les données d'entrée validées.

Cela permet de mettre en pause un script lors du débogage ou d'inviter l'utilisateur à appuyer sur ++enter++ pour continuer.

```bash
echo -n "Press [ENTER] to continue..."
read
```

## La commande `cut`

La commande `cut` vous permet d'isoler une colonne dans un fichier ou dans un flux.

Syntaxe de la commande `cut` :

```bash
cut [-cx] [-dy] [-fz] file
```

Exemple d'utilisation de la commande `cut` :

```bash
cut -d: -f1 /etc/passwd
```

| Option | Description                                                    |
| ------ | -------------------------------------------------------------- |
| `-c`   | Indique les numéros de séquence des caractères à sélectionner. |
| `-d`   | Spécifie le séparateur de champs.                              |
| `-f`   | Spécifie le numéro des colonnes à sélectionner.                |

Le principal avantage de cette commande réside dans sa capacité à être associée à un flux, par exemple via la commande `grep` et le *pipe* `|`.

* La commande `grep` fonctionne « verticalement » (isolement d’une ligne parmi toutes les lignes du fichier).
* La combinaison des deux commandes permet l'**isolation d'un champ spécifique dans le fichier**.

Exemple :

```bash
grep "^root:" /etc/passwd | cut -d: -f3
0
```

!!! note "Remarque"

    Les fichiers de configuration ayant une structure unique et utilisant le même séparateur de champs sont des cibles idéales pour cette combinaison de commandes.

## La commande `tr`

La commande `tr` vous permet de convertir un string.

Syntaxe de la commande `tr` :

```bash
tr [-csd] string1 string2
```

| Option | Description                                                                                                  |
| ------ | ------------------------------------------------------------------------------------------------------------ |
| `-c`   | Tous les caractères non précisés dans la première chaîne sont convertis en caractères de la deuxième chaîne. |
| `-d`   | Supprime le caractère indiqué.                                                                               |
| `-s`   | Réduit le caractère spécifié à une seule unité.                                                              |

Voici un exemple d’utilisation de la commande `tr`. Si vous utilisez `grep` pour récupérer l’entrée de `root` dans le fichier `passwd`, vous obtiendrez ceci :

```bash
grep root /etc/passwd
```

renvoie :

```bash
root:x:0:0:root:/root:/bin/bash
```

Utilisons maintenant la commande `tr` pour réduire le nombre de « o » dans la ligne :

```bash
grep root /etc/passwd | tr -s "o"
```

qui devrait retourner quelque chose comme ceci :

```bash
rot:x:0:0:rot:/rot:/bin/bash
```

## Extraire le nom et le chemin d'un fichier

La commande `basename` vous permet d'extraire le nom du fichier d'un chemin.

La commande `dirname` permet d’extraire le chemin du répertoire parent d’un fichier.

Exemples :

```bash
echo $FILE=/usr/bin/passwd
basename $FILE
```

Ce qui résulterait en `passwd`

```bash
dirname $FILE
```

Ce qui fournt le résultat : "/usr/bin"

## Arguments d'un script

La demande de saisie d’informations au moyen de la commande `read` interrompt l’exécution du script tant que l’utilisateur n’a pas entré de données.

Cette méthode, bien que très conviviale, a ses limites si le script est programmé pour s’exécuter la nuit. Pour surmonter ce problème, il est possible d'injecter les informations désirées par le biais d'arguments.

Beaucoup de commandes Linux sont basées sur ce principe.

Cette méthode a l'avantage qu'une fois le script exécuté, il ne nécessitera aucune intervention humaine pour terminer.

Son inconvénient majeur est que l’utilisateur devra être informé de la syntaxe du script afin d’éviter les erreurs.

Les arguments sont renseignés lorsque la commande de script est saisie. Iels sont séparées par un espace.

```bash
./script argument1 argument2
```

Une fois exécuté, le script enregistre les arguments saisis dans des variables prédéfinies : les `variables positionnelles`.

Ces variables peuvent être utilisées dans le script comme n’importe quelle autre variable, sauf qu’elles ne peuvent pas faire l’objet d’une affectation.

* Des variables positionnelles inutilisées existent mais sont vides.
* Les variables positionnelles sont toujours définies de la même manière :

| Variable     | Description                                           |
| ------------ | ----------------------------------------------------- |
| `$0`         | contient le nom du script tel qu'il est entré.        |
| `$1` à `$9`  | contient les valeurs du 1er au 9ème argument          |
| `${x}`       | contient la valeur de l'argument `x`, supérieur à 9.  |
| `$#`         | contient le nombre d'arguments passés.                |
| `$*` ou `$@` | contient dans une variable tous les arguments passés. |

Exemple :

```bash
#!/usr/bin/env bash
#
# Author : Damien dit LeDub
# Date : september 2019
# Version 1.0.0 : Display the value of the positional arguments
# From 1 to 3

# The field separator will be "," or space
# Important to see the difference in $* and $@
IFS=", "

# Display a text on the screen:
echo "The number of arguments (\$#) = $#"
echo "The name of the script  (\$0) = $0"
echo "The 1st argument        (\$1) = $1"
echo "The 2nd argument        (\$2) = $2"
echo "The 3rd argument        (\$3) = $3"
echo "All separated by IFS    (\$*) = $*"
echo "All without separation  (\$@) = $@"
```

Cela va donner le résultat suivant :

```bash
$ ./arguments.sh one two "tree four"
The number of arguments ($#) = 3
The name of the script  ($0) = ./arguments.sh
The 1st argument        ($1) = one
The 2nd argument        ($2) = two
The 3rd argument        ($3) = tree four
All separated by IFS    ($*) = one,two,tree four
All without separation  ($@) = one two tree four
```

!!! warning "Avertissement"

    Méfiez-vous de la différence subtile entre `$@` et `$*`. Il est dans le format de stockage des arguments :

    * `$*` : Contient les arguments au format `"$1 $2 $3 ..."`
    * `$@` : Contient les arguments au format `"$1" "$2" "$3" ...`

    C'est en modifiant la variable d'environnement `IFS` que la différence devient visible.

### La commande `shift`

La commande `shift` vous permet de décaler les variables positionnelles.

Modifiez l’exemple précédent pour illustrer l’incidence de la commande `shift` sur les variables positionnelles :

```bash
#!/usr/bin/env bash
#
# Author : Damien dit LeDub
# Date : september 2019
# Version 1.0.0 : Display the value of the positional arguments
# From 1 to 3

# The field separator will be "," or space
# Important to see the difference in $* and $@
IFS=", "

# Display a text on the screen:
echo "The number of arguments (\$#) = $#"
echo "The 1st argument        (\$1) = $1"
echo "The 2nd argument        (\$2) = $2"
echo "The 3rd argument        (\$3) = $3"
echo "All separated by IFS    (\$*) = $*"
echo "All without separation  (\$@) = $@"

shift 2
echo ""
echo "-------- SHIFT 2 ----------------"
echo ""

echo "The number of arguments (\$#) = $#"
echo "The 1st argument        (\$1) = $1"
echo "The 2nd argument        (\$2) = $2"
echo "The 3rd argument        (\$3) = $3"
echo "All separated by IFS    (\$*) = $*"
echo "All without separation  (\$@) = $@"
```

Cela va donner le résultat suivant :

```bash
./arguments.sh one two "tree four"
The number of arguments ($#) = 3
The 1st argument        ($1) = one
The 2nd argument        ($2) = two
The 3rd argument        ($3) = tree four
All separated by IFS    ($*) = one,two,tree four
All without separation  ($@) = one two tree four

-------- SHIFT 2 ----------------

The number of arguments ($#) = 1
The 1st argument        ($1) = tree four
The 2nd argument        ($2) =
The 3rd argument        ($3) =
All separated by IFS    ($*) = tree four
All without separation  ($@) = tree four
```

Comme vous pouvez le constater, la commande `shift` a décalé la position des arguments « vers la gauche », en supprimant les deux premiers.

!!! warning "Avertissement"

    Lorsque vous utilisez la commande `shift`, les variables `$#` et `$*` sont modifiées en conséquence.

### La commande `set`

La commande `set` divise une chaîne de caractères en variables positionnelles.

Syntaxe de la commande `set` :

```bash
set [value] [$variable]
```

Exemple :

```bash
$ set one two three
$ echo $1 $2 $3 $#
one two three 3
$ variable="four five six"
$ set $variable
$ echo $1 $2 $3 $#
four five six 3
```

Vous pouvez maintenant utiliser des variables positionnelles comme vous l'avez vu précédemment.
