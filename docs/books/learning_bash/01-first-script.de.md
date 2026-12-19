---
title: Bash - Das erste Skript
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - Schulung
  - bash-Scripting
  - bash
---

# Bash - Das erste Skript

In diesem Kapitel erfahren Sie, wie Sie Ihr erstes Skript in bash schreiben.

****

**Ziele**: In diesem Kapitel lernen Sie Folgendes:

:heavy_check_mark: Ihr erstes Skript in bash schreiben;  
:heavy_check_mark: Ihr erstes Skript ausführen;  
:heavy_check_mark: angeben, welche Shell mit dem sog. Shebang verwendet werden soll;

:checkered_flag: **linux**, **Skript**, **bash**

**Vorkenntnisse**: :star:  
**Komplexität**: :star:

**Lesezeit**: 11 Minuten

****

## Mein erstes Skript

Um mit dem Schreiben eines Shellskripts zu beginnen, ist es praktisch, einen Texteditor zu verwenden, der Syntaxhervorhebung unterstützt.

`vim`, zum Beispiel, ist ein gutes Werkzeug dafür.

Der Name des Skripts sollte einige Regeln beachten:

* keine Namen existierender Befehle;
* nur alphanumerische Zeichen - a-z, A-Z, 0-9, _ -, d.h. keine Sonderzeichen oder Leerzeichen;
* Die Erweiterung .sh, um anzugeben, dass es sich um ein Shell-Skript handelt.

!!! note "Hinweis"

    Der Autor verwendet das "$"-Zeichen während dieser Lektionen, um den Befehlsprompt des Benutzers anzuzeigen.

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

Geben Sie Folgendes ein, um dieses Skript als Argument für bash ausführen zu können:

```bash
$ bash hello-world.sh
Hello world!
```

Oder, einfacher ausgedrückt, nachdem dem Programm Ausführungsberechtigungen erteilt wurden:

```bash
$ chmod u+x ./hello-world.sh
$ ./hello-world.sh
Hello world!
```

!!! note "Hinweis"

    Um das Skript auszuführen, müssen Sie es mit `./` vor dem Namen aufrufen, wenn Sie sich in dem Verzeichnis befinden, in dem sich das Skript befindet. Falls es sich nicht in diesem Verzeichnis befindet, müssen Sie es unter Angabe des vollständigen Pfads zum Skript aufrufen ODER es in ein Verzeichnis verschieben, das in Ihrer Umgebungsvariablen `PATH` enthalten ist (Beispiele: `/usr/local/sbin`, `/usr/local/bin` usw.)
    Der Interpreter wird es ablehnen, ein Skript auszuführen, das im aktuellen Verzeichnis vorhanden ist, ohne einen Pfad anzugeben (hier `./` davor).
    
    Der `chmod` Befehl wird nur einmal auf einem neu erstellten Skript angewendet.

Die erste Zeile, die Sie in ein Skript schreiben, ist der Name der Shell-Binärdatei, die Sie zum Ausführen verwenden möchten. Wenn Sie die `ksh` Shell oder die Interpreter-Sprache `python` verwenden möchten, würden Sie folgende Zeile ersetzen:

```bash
#!/usr/bin/env bash
```

durch:

```bash
#!/usr/bin/env ksh
```

oder durch:

```bash
#!/usr/bin/env python3
```

Diese erste Zeile heißt `shebang`. Es beginnt mit den beiden Zeichen `#!` gefolgt von dem Pfad zur Binärdatei des zu verwendenden Befehlsinterpreters.

!!! hint "Über den Shebang"

    Sie haben möglicherweise den „shebang“ in einem Skript gefunden, das Sie angeschaut haben, welches keinen „env“-Abschnitt beinhaltet und lediglich den Interpreter angibt. (Beispiel: `#!/bin/bash`). Die Methode des Autors gilt als die empfohlene und korrekte Art, den „shebang“ zu formatieren.
    
    Warum wird die Methode des Autors empfohlen? Weil es die Portierbarkeit des Skripts erhöht. Wenn sich der Interpreter aus irgendeinem Grund in einem völlig anderen Verzeichnis befände, würde der Interpreter dennoch gefunden werden, wenn die Vorgehensweise des Autors verwendet würde.

Während des Schreibvorgangs sollten Sie darüber nachdenken, das Skript zu überarbeiten, indem Sie insbesondere Kommentare verwenden:

* eine allgemeine Einleitung zu Beginn, um den Zweck des Skripts, seinen Autor, seine Version, seine Verwendung usw. anzugeben.
* während der Implementierung, um zu helfen, die Anweisungen zu verstehen.

Kommentare können auf einer eigenen Zeile stehen oder am Ende einer Zeile, die einen Befehl enthält.

Beispiel:

```bash
# This program displays the date
date # This line is the line that displays the date!
```
