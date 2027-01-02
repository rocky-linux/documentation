---
title: Bash - Structures conditionnelles if et case
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - formation
  - bash scripting
  - bash
---

# Bash - Structures conditionnelles `if` et `case`

****

**Objectifs** <br/> Dans ce chapitre, vous apprendrez à :

:heavy_check_mark: la syntaxe de `if`;  
:heavy_check_mark: la syntaxe de `case` ;

:checkered_flag: **linux**, **script**, **bash**, **structures conditionnelles**

**Connaissances** : :star: :star:  
**Complexité** : :star: :star: :star:

**Temps de lecture : **23 minutes

****

## Structures conditionnelles

Si la variable `$?` est utilisée pour connaître le résultat d’un test ou l’exécution d’une commande, elle peut seulement être affichée et n’a aucune incidence sur l’exécution d’un script.

Mais nous pouvons l'utiliser dans une structure conditionnelle. **If** the test is good **then** I do this action **otherwise** I do this other action.

Syntaxe de l'alternative conditionnelle `if`:

```bash
if command
then
    command if $?=0
else
    command if $?!=0
fi
```

La commande placée après le mot `if` peut être n’importe quelle commande, puisque c’est son code de retour (`$?`) qui sera évalué. Il est souvent pratique d’utiliser la commande `test` pour définir plusieurs actions en fonction du résultat de ce test (existence d’un fichier, variable non vide, droits d’écriture accordés).

L’utilisation d’une commande classique (`mkdir`, `tar`, ...) vous permet de définir les actions à effectuer en cas de succès, ou les messages d’erreur à afficher en cas d’échec.

Exemples :

```bash
if [[ -e /etc/passwd ]]
then
    echo "The file exists"
else
    echo "The file does not exist"
fi

if mkdir rep
then
    cd rep
fi
```

Si le bloc `else` commence par une nouvelle structure `if`, vous pouvez fusionner le `else` et le `if` à l’aide de `elif`, comme illustré ci-dessous :

```bash
[...]
else
  if [[ -e /etc/ ]]
[...]

[...]
# is equivalent to
elif [[ -e /etc ]]
[...]
```

!!! note "Résumé"

    La structure `if` / `then` / `else` / `fi` évalue la commande placée après `if` :

    * Si le code de retour de cette commande est `0` (`true`), l’interpréteur de commandes exécutera les commandes placées après `then` ;
    * Si le code de retour est différent de `0` (`false`), l’interpréteur de commandes exécutera les commandes placées après `else`.

    Le bloc `else` est facultatif.

    Il est souvent nécessaire d’effectuer certaines actions uniquement si l’évaluation de la commande est vraie, et de ne rien faire si elle est fausse.

    Le mot clé `fi` ferme la structure.

Lorsqu’il n’y a qu’une seule commande à exécuter dans le bloc `then`, il est possible d’utiliser une syntaxe plus simple.

La commande à exécuter si `$?` est `true` est placée après `&&`, tandis que la commande à exécuter si `$?` est `false` est placée après `||` (facultatif).

Exemple :

```bash
[[ -e /etc/passwd ]] && echo "The file exists" || echo "The file does not exist"
mkdir dir && echo "The directory is created".
```

Il est également possible d'évaluer et de remplacer une variable par une structure plus légère que `if`.

Cette syntaxe implémente les accolades :

* Affiche une valeur de remplacement si la variable est vide :

    ```bash
    ${variable:-value}
    ```

* Affiche une valeur de remplacement si la variable n’est pas vide :

    ```bash
    ${variable:+value}
    ```

* Assigne une nouvelle valeur à la variable si elle est vide :

    ```bash
    ${variable:=value}
    ```

Exemples :

```bash
name=""
echo ${name:-linux}
linux
echo $name

echo ${name:=linux}
linux
echo $name
linux
echo ${name:+tux}
tux
echo $name
linux
```

!!! hint "Conseil"

    Lorsque vous choisissez entre l’utilisation de `if`, `then`, `else` et `fi` ou celle des exemples de syntaxe plus simples présentés, gardez à l’esprit la lisibilité de votre script. Si personne d’autre que vous ne va utiliser le script, vous pouvez alors utiliser ce qui vous convient le mieux. Si quelqu'un d'autre doit réviser, déboguer ou tracer le script que vous créez, utilisez la forme la plus auto-documentée (`if`, `then`, etc.) ou assurez-vous de documenter soigneusement votre script afin que la syntaxe la plus simple soit réellement comprise par ceux qui pourraient avoir besoin de modifier et d'utiliser le script. Documenter le script est *toujours* une bonne chose, comme cela a été mentionné à plusieurs reprises plus tôt dans ces leçons.

## Structure conditionnelle alternative : structure `case`

Une succession de structures `if` peut rapidement devenir lourde et complexe. Lorsqu’il s’agit de l’évaluation d’une même variable, il est possible d’utiliser une structure conditionnelle comportant plusieurs branches. Les valeurs de la variable peuvent être spécifiées ou appartenir à une liste de possibilités.

**Les wildcards peuvent être utilisés**.

La structure `case ... in` / `esac` évalue la variable placée après `case` et la compare aux valeurs définies.

À la première égalité rencontrée, les commandes placées entre `)` et `;;` sont exécutées.

La variable évaluée et les valeurs proposées peuvent être des chaînes de caractères ou les résultats de sous-exécutions de commandes.

Placé à la fin de la structure, le choix `*` indique les actions à exécuter pour toutes les valeurs qui n’ont pas été testées précédemment.

Syntaxe du cas de remplacement conditionnel :

```bash
case $variable in
  value1)
    commands if $variable = value1
    ;;
  value2)
    commands if $variable = value2
    ;;
  [..]
  *)
    commands for all values of $variable != of value1 and value2
    ;;
esac
```

Lorsque la valeur est susceptible de varier, il est conseillé d’utiliser des caractères génériques entre `[]` pour préciser les possibilités :

```bash
[Yy][Ee][Ss])
  echo "yes"
  ;;
```

Le caractère `|` permet également de préciser une valeur ou une autre :

```bash
"yes" | "YES")
  echo "yes"
  ;;
```
