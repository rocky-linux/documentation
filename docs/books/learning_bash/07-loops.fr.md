---
title: Bash - Boucles
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova, Serge
tested_with: 8.5
tags:
  - formation
  - script bash
  - bash
---

# Bash - Boucles

****

**Objectifs** : Dans ce chapitre, vous apprendrez :

:heavy_check_mark: l'utilisation des boucles ;

:checkered_flag: **linux**, **script**, **bash**, **boucles**

**Connaissances** : :star: :star:  
**Complexité** : :star: :star: :star:

**Temps de lecture : **20 minutes

****

L’interpréteur `bash` permet l’utilisation de **boucles**. Ces structures permettent l’exécution d’**un bloc de commandes à plusieurs reprises** (de 0 à l’infini) selon une valeur définie de manière statique, dynamique ou conditionnelle :

* `while`
* `until`
* `for`
* `select`

Peu importe la boucle utilisée, les commandes à répéter sont placées **entre** `do` et `done`.

## La structure de la boucle conditionnelle `while`

La structure `while` / `do` / `done` évalue la commande placée après `while`.

Si cette commande est vraie (`$? = 0`), les commandes placées entre `do` et `done` sont exécutées. Le script revient ensuite au début pour évaluer à nouveau la commande.

Quand la commande évaluée est fausse (`$? != 0`), le shell reprend l'exécution du script à la première commande après avoir terminé.

Syntaxe de la structure de la boucle conditionnelle `while` :

```bash
while command
do
  command if $? = 0
done
```

Exemple en utilisant la structure conditionnelle `while` :

```bash
while [[ -e /etc/passwd ]]]
do
  echo "Le fichier existe"
done
```

Si la commande évaluée ne varie pas, la boucle sera infinie et le l’interpréteur de commande n'exécutera jamais les commandes placées après le script. Cela peut être intentionnel, mais il peut aussi s'agir d'une erreur. Il faut donc être **très prudent avec les commandes qui gèrent la boucle et trouver un moyen d'**en sortir.

Pour sortir d’une boucle `while`, il faut s’assurer que la condition évaluée n’est plus vraie, ce qui n’est pas toujours possible.

Il existe des commandes qui permettent de modifier le comportement d'une boucle :

* `exit`
* `break`
* `continue`

## La commande « exit »

La commande `exit` termine l'exécution du script.

Syntaxe de la commande `exit` :

```bash
exit [n]
```

Exemple en utilisant la commande `exit` :

```bash
bash # to avoid being disconnected after the "exit 1
exit 1
echo $?
1
```

La commande `exit` met fin au script immédiatement. Il est possible de spécifier le code de retour du script en le donnant en argument (de `0` à `255`). Si aucun argument n'est fourni, le code de retour de la dernière commande du script sera transmis à la variable `$?`.

## Les commandes `break` et `continue`

La commande `break` permet d’interrompre la boucle en passant à la première commande située après `done`.

La commande `continue` permet de relancer la boucle en revenant à la première commande après `done`.

```bash
while [[ -d / ]]                                                   INT ✘  17s 
do
  echo "Do you want to continue? (yes/no)"
  read ans
  [[ $ans = "yes" ]] && continue
  [[ $ans = "no" ]] && break
done
```

## Les commandes `true` / `false`

La commande `true` renvoie toujours `true`, tandis que la commande `false` renvoie toujours `false`.

```bash
true
echo $?
0
false
echo $?
1
```

Utilisés comme condition d’une boucle, ils permettent soit l’exécution d’une boucle infinie, soit la désactivation de cette boucle.

Exemple :

```bash
while true
do
  echo "Voulez-vous continuer ? (yes/no)"
  read ans
  [[ $ans = "yes" ]] && continue
  [[ $ans = "no" ]] && break
done
```

## Structure de la boucle `until`

La structure `until` / `do` / `done` évalue la commande placée après `until`.

Si cette commande est fausse (`$? != 0`), les commandes placées entre `do` et `done` sont exécutées. Le script revient ensuite au début pour évaluer à nouveau la commande.

Lorsque la commande évaluée est vraie (`$ ? = 0`), le shell reprend l'exécution du script à la première commande après `done`.

Syntaxe de la structure de la boucle conditionnelle `until` :

```bash
until command
do
  command if $? != 0
done
```

Exemple d'utilisation de la structure conditionnelle `until` :

```bash
until [[ -e test_until ]]
do
  echo "The file does not exist"
  touch test_until
done
```

## La structure de choix `select`

La structure `select` / `do` / `done` permet d'afficher un menu avec plusieurs choix et une demande de saisie.

Chaque élément de la liste comporte un choix numéroté. Lorsque vous saisissez un choix, la valeur choisie est affectée à la variable placée après `select` (créée à cet effet).

Il exécute ensuite les commandes placées entre `do` et `done` avec cette valeur.

* La variable `PS3` contient l'invitation à saisir le choix ;
* La variable `REPLY` renverra le numéro du choix.

Une commande `break` est nécessaire pour quitter la boucle.

!!! Note

    La structure `select` est très utile pour les menus simples. Pour personnaliser un affichage plus complet, les commandes `echo` et `read` doivent être utilisées dans une boucle `while`.

Syntaxe de la structure de boucle conditionnelle `select`:

```bash
PS3="Your choice:"
select variable in var1 var2 var3
do
  commands
done
```

Exemple d'utilisation de la structure conditionnelle `select` :

```bash
PS3="Your choice: "
select choice in coffee tea chocolate
do
  echo "You have chosen the $REPLY: $choice"
done
```

Si ce script est exécuté, il affiche quelque chose comme ceci :

```text
1) Café
2) Thé
3) Chocolat
Votre choix : 2
Vous avez choisi le choix 2 : Thé
Votre choix :
```

## La structure de boucle `for` sur une liste de valeurs

La structure `for` / `do` / `done` assigne le premier élément de la liste à la variable placée après `for` (créée à cette occasion). Il exécute ensuite les commandes placées entre `do` et `done` avec cette valeur. Le script revient ensuite au début pour assigner l'élément suivant de la liste à la variable de travail. Lorsque le dernier élément a été utilisé, l'interpréteur de commandes reprend l'exécution à la première commande après `"done"`.

Syntaxe de la structure de la boucle `for` sur une liste de valeurs :

```bash
for variable in list
do
  commands
done
```

Exemple d'utilisation de la structure conditionnelle `for` :

```bash
for file in /home /etc/passwd /root/fic.txt
do
  file $file
done
```

Toute commande produisant une liste de valeurs peut être placée après le `in` à l'aide d'une sous-exécution.

* Avec la variable `IFS` contenant `$' \t\n'`, la boucle `for` traitera **chaque mot** issu du résultat de cette commande comme une liste d’éléments sur lesquels itérer.
* Avec la variable `IFS` contenant `$'\t\n'` (c’est-à-dire sans espaces), la boucle `for` traitera chaque ligne du résultat de cette commande.

Il peut s'agir des fichiers d'un répertoire. Dans ce cas, la variable prendra comme valeur chacun des noms de fichiers présents :

```bash
for file in $(ls -d /tmp/*)
do
  echo $file
done
```

Il peut s'agir d'un fichier. Dans ce cas, la variable prendra comme valeur chaque mot contenu dans le fichier parcouru, du début à la fin :

```bash
cat my_file.txt
first line
second line
third line
for LINE in $(cat my_file.txt); do echo $LINE; done
first
line
second
line
third line
line
```

Pour lire un fichier ligne par ligne, vous devez modifier la valeur de la variable d’environnement `IFS`.

```bash
IFS=$'\t\n'
for LINE in $(cat my_file.txt); do echo $LINE; done
first line
second line
third line
```
