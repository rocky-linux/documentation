---
title: Bash - Tests
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - formation
  - bash scripting
  - bash
---

# Bash - Tests

****

**Objectifs** : Dans ce chapitre, vous apprendrez à :

:heavy_check_mark: Interpreter le code de retour ;  
:heavy_check_mark: tester des fichiers et les comparer ;  
:heavy_check_mark: tester des variables, des chaînes de caractères et des nombres entiers ;  
:heavy_check_mark: effectuer une opération avec des nombres entiers ;

:checkered_flag: **linux**, **script**, **bash**, **variable**

**Connaissances**: :star: :star:  
**Complexité**: :star: :star: :star:

**Temps de lecture** : 11 minutes

****

Une fois terminées, toutes les commandes exécutées par le shell renvoient un **code de retour** (également appelé **status** ou **exit code**).

* Si la commande s’est exécutée correctement, la convention veut que le « status code » soit **0**.
* Si la commande a rencontré un problème lors de son exécution, son « status code » aura une **valeur non nulle**. Il existe de nombreuses raisons à cela : manque de droits d’accès, fichier manquant, saisie incorrecte, etc.

Vous devriez consulter le manuel de la commande `man` pour connaître les différentes valeurs du code de retour fournies par les développeurs.

Le code de retour n’est pas directement visible, mais il est stocké dans une variable spéciale : `$?`.

```bash
mkdir directory
echo $?
0
```

```bash
mkdir /directory
mkdir: unable to create directory
echo $?
1
```

```bash
command_that_does_not_exist
command_that_does_not_exist: command not found
echo $?
127
```

!!! note "Remarque"

    L’affichage du contenu de la variable `$?` à l’aide de la commande `echo` s’effectue immédiatement après la commande que vous souhaitez évaluer, car cette variable est mise à jour après chaque exécution d’une commande, d’une ligne de commande ou d’un script.

!!! tip "Astuce"

    Comme la valeur de `$?` change après l’exécution de chaque commande, il est préférable de stocker sa valeur dans une variable qui sera utilisée par la suite, pour effectuer un test ou afficher un message.

    ```
    ls no_file
    ls: cannot access 'no_file': No such file or directory
    result=$?
    echo $?
    0
    echo $result
    2
    ```

Il est également possible de créer des codes de retour dans un script. Pour ce faire, il suffit d’ajouter un argument numérique à la commande `exit`.

```bash
bash # to avoid being disconnected after the "exit 2
exit 123
echo $?
123
```

Outre l’exécution correcte d’une commande, l’interpréteur de commandes offre la possibilité d’effectuer des tests sur de nombreux modèles :

* **Fichiers** : existence, type, droits, comparaison ;
* **Strings** : longueur, comparaison ;
* **Nombres entiers** : valeur, comparaison.

Le résultat du test devrait être le suivant :

* `$?=0` : le test a été correctement exécuté et est `true` ;
* `$?=1` : le test a été correctement exécuté et est `false` ;
* `$?=2` : le test n'a pas été correctement exécuté.

## Test du type d'un fichier

Syntaxe de la commande `test` pour un fichier :

```bash
test [-d|-e|-f|-L] file
```

ou :

```bash
[ -d|-e|-f|-L file ]
```

!!! note "Remarque"

    Notez qu’il y a un espace après le `[ ` et avant le ` ]`.

Options de la commande `test` sur les fichiers :

| Option | Description                                                              |
| ------ | ------------------------------------------------------------------------ |
| `-e`   | Teste l'existance du fichier                                             |
| `-f`   | Teste si le fichier existe tout en étant de type normal                  |
| `-d`   | Vérifie si le fichier existe et est bien de type répertoire              |
| `-L`   | Vérifie si le fichier existe et s’il s’agit d’un lien symbolique         |
| `-b`   | Vérifie si le fichier existe et est d’un type spécial `block mode`     |
| `-c`   | Vérifie si le fichier existe et est d’un type spécial `character mode` |
| `-p`   | Vérifie si le fichier existe et est de type named pipe (FIFO)            |
| `-S`   | Vérifie si le fichier existe tout en étant de type `socket`            |
| `-t`   | Vérifie si le fichier existe tout en étant de type terminal              |
| `-r`   | Vérifie si le fichier existe et est lisible                              |
| `-w`   | Vérifie si le fichier existe et est accessible en écriture               |
| `-x`   | Vérifie si le fichier existe et est exécutable                           |
| `-g`   | Vérifie si le fichier existe et son SGID est défini                      |
| `-u`   | Vérifie si le fichier existe et son SUID est défini                      |
| `-s`   | Vérifie si le fichier existe et n’est pas vide (taille > 0 octet)        |

Exemple :

```bash
test -e /etc/passwd
echo $?
0
[ -w /etc/passwd ]
echo $?
1
```

Une commande interne, présente dans certains interpréteurs de commandes (dont bash), a été créée; elle est plus moderne et offre davantage de fonctionnalités que la commande externe `test`.

```bash
[[ -s /etc/passwd ]]
echo $?
1
```

!!! note "Remarque"

    Nous utiliserons donc la commande interne pour le reste de ce chapitre.

## Comparer deux fichiers

Il est également possible de comparer deux fichiers :

```bash
[[ file1 -nt|-ot|-ef file2 ]]
```

| Option | Description                                                       |
| ------ | ----------------------------------------------------------------- |
| `-nt`  | Teste si le premier fichier est plus récent que le second         |
| `-ot`  | Teste si le premier fichier est plus ancien que le second         |
| `-ef`  | Vérifie si le premier fichier est un lien physique vers le second |

## Test des variables

Il est possible de tester les variables ainsi :

```bash
[[ -z|-n $variable ]]
```

| Option | Description                         |
| ------ | ----------------------------------- |
| `-z`   | Teste si la variable est vide       |
| `-n`   | Teste si la variable n'est pas vide |

## Test de Chaînes de Caractères

Il est également possible de comparer deux chaînes :

```bash
[[ string1 =|!=|<|> string2 ]]
```

Exemple :

```bash
[[ "$var" = "Rocky rocks!" ]]
echo $?
0
```

| Option | Description                                                                |
| ------ | -------------------------------------------------------------------------- |
| `=`    | Teste si la première chaîne est égale à la seconde                         |
| `!=`   | Vérifie si la première chaîne est différente de la seconde                 |
| `<` | Vérifie si la première chaîne précède la seconde dans l'ordre ASCII        |
| `>` | Vérifie si la première chaîne se situe après la seconde dans l’ordre ASCII |

## Comparaison de nombres entiers

Syntaxe pour tester les nombres entiers :

```bash
[[ "num1" -eq|-ne|-gt|-lt "num2" ]]
```

Exemple :

```bash
var=1
[[ "$var" -eq "1" ]]
echo $?
0
```

```bash
var=2
[[ "$var" -eq "1" ]]
echo $?
1
```

| Option | Description                                        |
| ------ | -------------------------------------------------- |
| `-eq`  | Teste si le premier nombre est égal au second      |
| `-ne`  | Teste si le premier nombre est différent du second |
| `-gt`  | Teste si le premier nombre est supérieur au second |
| `-lt`  | Teste si le premier nombre est inférieur au second |

!!! note "Remarque "

    Étant donné que les valeurs numériques sont traitées par le shell comme des caractères (ou des strings) ordinaires, un test sur un caractère peut retourner le même résultat, qu'il soit traité comme un nombre ou non.

    ```
    test "1" = "1"
    echo $?
    0
    test "1" -eq "1"
    echo $?
    0
    ```


    Mais le résultat du test n’aura pas la même signification :

    * Dans le premier cas, cela signifie que les deux caractères ont la même valeur dans la table ASCII.
    * Dans le deuxième cas, cela signifiera que les deux nombres sont égaux.

## Tests Combinés

La combinaison de tests vous permet d’exécuter plusieurs tests en une seule commande. Il est possible de tester le même argument (fichier, chaîne ou valeur numérique) à plusieurs reprises, ou de tester des arguments différents.

```bash
[ option1 argument1 [-a|-o] option2 argument2 ]
```

```bash
ls -lad /etc
drwxr-xr-x 142 root root 12288 sept. 20 09:25 /etc
[ -d /etc -a -x /etc ]
echo $?
0
```

| Option | Description                                                        |
| ------ | ------------------------------------------------------------------ |
| `-a`   | `AND` : Le test sera vrai si toutes les patterns sont vrais.     |
| `-o`   | OR : Le test sera vrai si au moins une des conditions est remplie. |

Avec la commande interne, il est préférable d’utiliser cette syntaxe :

```bash
[[ -d "/etc" && -x "/etc" ]]
```

Les tests peuvent être regroupés à l’aide de parenthèses `(` `)` pour leur donner la priorité.

```bash
(TEST1 -a TEST2) -a TEST3
```

Le caractère `!` sert à effectuer le test inverse de celui demandé par l'option :

```bash
test -e /file # true if file exists
! test -e /file # true if file does not exist
```

## Opérations numériques

La commande `expr` effectue une opération avec des nombres entiers.

```bash
expr num1 [+] [-] [\*] [/] [%] num2
```

Exemple :

```bash
expr 2 + 2
4
```

!!! warning "Avertissement"

    Veillez à entourer le signe d’opération d’un espace. Vous recevrez un message d'erreur si vous oubliez.
    Dans le cas d’une multiplication, le caractère générique `*` est précédé d’un `\` pour éviter une mauvaise interprétation.

| Option | Description    |
| ------ | -------------- |
| `+`    | Ajouter        |
| `-`    | Soustraction   |
| `\*` | Multiplication |
| `/`    | Division       |
| `%`    | Modulo         |

## La commande `typeset`

La commande `typeset -i` déclare une variable comme un entier.

Exemple :

```bash
typeset -i var1
var1=1+1
var2=1+1
echo $var1
2
echo $var2
1+1
```

## La commande `let`

La commande `let` teste si un caractère est numérique.

Exemple :

```bash
var1="10"
var2="AA"
let $var1
echo $?
0
let $var2
echo $?
1
```

!!! warning "Avertissement"

    La commande `let` ne retourne pas de code retour cohérent lorsqu'il évalue le chiffre `0`.

    ```
    let 0
    echo $?
    1
    ```

La commande `let` vous permet également d'effectuer des opérations mathématiques :

```bash
let var=5+5
echo $var
10
```

`let` peut être remplacé par l'expression `$(( ))`.

```bash
echo $((5+2))
7
echo $((5*2))
10
var=$((5*3))
echo $var
15
```
