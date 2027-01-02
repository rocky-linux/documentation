---
title: Bash - Verwendung von Variablen
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - Schulung
  - bash-Scripting
  - bash
---

# Bash - Verwendung von Variablen

In diesem Kapitel erfahren Sie, wie Sie Variablen in Ihre Bash-Skripte verwenden.

****

**Ziele**: In diesem Kapitel lernen Sie Folgendes:

:heavy_check_mark: Informationen für spätere Verwendung speichern;  
:heavy_check_mark: Variablen löschen und sperren;  
:heavy_check_mark: Umgebungsvariablen verwenden;  
:heavy_check_mark: Ersatzbefehle;

:checkered_flag: **linux**, **Skripting**, **bash**, **Variable**

**Vorkenntnisse**: :star: :star:  
**Komplexität**: :star:

**Lesezeit**: 11 Minuten

****

## Informationen für spätere Nutzung speichern

Wie in jeder Programmiersprache verwendet das Shell-Skript Variablen. Sie dienen dazu, Informationen im Arbeitsspeicher abzulegen, damit diese bei Bedarf während des Skripts wiederverwendet werden können.

Eine Variable entsteht, sobald sie ihren Inhalt erhält. Es bleibt bis zum Ende der Skriptausführung oder auf ausdrücklichen Wunsch des Skript-Autors gültig. Da das Skript nacheinander von Anfang bis Ende ausgeführt wird, ist es unmöglich, eine Variable aufzurufen, bevor sie erstellt wurde.

Der Inhalt einer Variablen kann während des Skripts geändert werden, da die Variable bis zum Ende des Skripts bestehen bleibt. Wenn der Inhalt gelöscht wird, bleibt die Variable aktiv, enthält jedoch nichts.

Das Konzept eines Variablentyps ist in einem Shell-Skript zwar möglich, wird aber nur selten verwendet. Der Inhalt einer Variablen ist immer ein Zeichen oder eine Zeichenkette.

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

Dieses Skript nutzt Variablen. Der Name einer Variable muss mit einem Buchstaben beginnen, kann aber jede Sequenz von Buchstaben oder Zahlen enthalten. Mit Ausnahme des Unterstrichs "_" sollten Sonderzeichen nicht verwendet werden.

Nach Konvention haben Variablen, die von einem Benutzer erstellt wurden, Kleinbuchstaben - lower case -. Dieser Name muss mit Bedacht gewählt werden, damit er weder zu vage noch zu kompliziert ist. Eine Variable kann jedoch – wie in diesem Fall – mit Großbuchstaben benannt werden, sofern es sich um eine globale Variable handelt, die vom Programm nicht verändert werden soll.

Das Zeichen `=` weist einer Variablen einen Inhalt zu:

```bash
variable=value
rep_name="/home"
```

Vor oder nach dem `=`-Zeichen steht kein Leerzeichen.

Sobald die Variable erstellt wurde, kann sie verwendet werden, indem ihr ein Dollarzeichen ($) vorangestellt wird.

```bash
file=file_name
touch $file
```

Es wird dringend empfohlen, Variablen in Anführungszeichen zu setzen, wie im folgenden Beispiel:

```bash
file=file name
touch $file
touch "$file"
```

Da der Inhalt der Variablen ein Leerzeichen enthält, erstellt der erste `touch`-Befehl zwei Dateien, während der zweite `touch`-Befehl eine Datei erstellt, deren Name ein Leerzeichen enthält.

Um den Variablennamen vom übrigen Text abzugrenzen, müssen Sie Anführungszeichen oder geschweifte Klammern verwenden:

```bash
file=file_name
touch "$file"1
touch ${file}1
```

**Die systematische Verwendung von Klammern wird empfohlen.**

Die Verwendung von Apostrophen verhindert die Interpretation von Sonderzeichen.

```bash
message="Hello"
echo "This is the content of the variable message: $message"
Here is the content of the variable message: Hello
echo 'Here is the content of the variable message: $message'
Here is the content of the variable message: $message
```

## Variablen löschen und sperren

Der `unset` Befehl erlaubt das Löschen einer Variable.

Beispiel:

```bash
name="NAME"
firstname="Firstname"
echo "$name $firstname"
NAME Firstname
unset firstname
echo "$name $firstname"
NAME
```

Der Befehl `readonly` oder `typeset -r` sperrt eine Variable.

Beispiel:

```bash
name="NAME"
readonly name
name="OTHER NAME"
bash: name: read-only variable
unset name
bash: name: read-only variable
```

!!! note "Anmerkung"

    Ein `set -u` am Anfang des Skripts bewirkt, dass die Ausführung des Skripts gestoppt wird, falls nicht deklarierte Variablen verwendet werden.

## Verwendung der Umgebungsvariablen

**Umgebungsvariablen** und **Systemvariablen** sind Variablen, die vom System für dessen Betrieb verwendet werden. Üblicherweise werden diese mit Großbuchstaben benannt.

Wie alle Variablen können sie bei der Ausführung eines Skripts angezeigt werden. Auch wenn dies nachdrücklich nicht empfohlen wird, können sie dennoch modifiziert werden.

Der Befehl `env` zeigt alle verwendeten Umgebungsvariablen an.

Der Befehl `set` zeigt alle verwendeten Systemvariablen an.

Unter den Dutzenden von Umgebungsvariablen sind einige für die Verwendung in einem Shell-Skript von Interesse:

| Variablen                        | Beschreibung                                                                      |
| -------------------------------- | --------------------------------------------------------------------------------- |
| `HOSTNAME`                       | Hostname der Maschine.                                                            |
| `USER`, `USERNAME` und `LOGNAME` | Name des mit der Sitzung verbundenen Benutzers.                                   |
| `PATH`                           | Pfad zum Auffinden der Befehle.                                                   |
| `PWD`                            | Aktuelles Verzeichnis; wird bei jeder Ausführung des Befehls `cd` aktualisiert. |
| `HOME`                           | Login-Verzeichnis.                                                                |
| `$$`                             | Prozess-ID der Skriptausführung.                                                  |
| `$?`                             | Rückgabecode des zuletzt ausgeführten Befehls.                                    |

Mit dem Befehl `export` können Sie eine Variable exportieren.

Eine Variable ist nur in der Umgebung des Shell-Skriptprozesses gültig. Damit die **Kind-Prozesse** des Skripts die Variablen und deren Inhalte kennen, müssen diese exportiert werden.

Die Änderung einer in einem Kind-Prozess exportierten Variablen lässt sich nicht auf den Elternprozess zurückführen.

!!! note "Anmerkung"

    Ohne Angabe von Optionen zeigt der Befehl `export` die Namen und Werte der in der Umgebung exportierten Variablen an.

## Ersatzbefehle

Es ist möglich, das Ergebnis eines Befehls in einer Variablen zu speichern.

!!! note "Anmerkung"

    Dieser Vorgang ist nur für Befehle zulässig, die am Ende ihrer Ausführung eine Meldung zurückgeben.

Die Syntax für die Unterausführung eines Befehls lautet wie folgt:

```bash
variable=`command`
variable=$(command) # bevorzugte Syntax
```

Beispiel:

```bash
day=`date +%d`
homedir=$(pwd)
```

Angesichts all dessen, was wir gerade gesehen haben, könnte unser Backup-Skript so aussehen:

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

Ausführung des Backup-Skripts:

```bash
sudo ./backup.sh
```

das wird folgendes Ergebnis liefern:

```bash
**************************************************************
     Backup Script - Backup Script - Backup auf Desktop                      
**************************************************************
Die Sicherung wird im Ordner backup-088 gemacht.
Creating the directory...
Starte die Sicherung von /etc/passwd, /etc/shadow, /etc/group, /etc/gshadow nach /root/backup-088:
Sicherung beendet!
```
