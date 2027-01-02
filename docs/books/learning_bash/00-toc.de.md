---
title: Lernen der Bash mit Rocky
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - Ausbildung
  - bash Skripting
  - bash
---

# Lernen der Bash mit Rocky

In diesem Abschnitt erfahren Sie mehr über Bash-Skripte, ein Thema, der jeder Administrator eines Tages beherrschen muss.

## Allgemeines

Die Shell ist ein Kommando-Interpreter von Linux. Es ist eine Binärdatei, die nicht Teil des Kernels ist, sondern eine besondere  Ebene bildet, daher ihr Name "shell".

Es analysiert die vom Benutzer eingegebenen Befehle und führt sie dann aus.

Es gibt mehrere Shells, die alle einige gemeinsame Merkmale haben. Dem Nutzer steht es frei, jenes zu nutzen, das ihm am besten passt. Hier einige Beispiele:

* die **Bourne-Again Shell** (`bash`),
* die **Korn Shell** (`ksh`),
* die **C Shell** (`csh`),
* usw...

`bash` ist standardmäßig in den meisten (allen) Linux-Distributionen vorhanden. Sie zeichnet sich durch ihre praktischen und benutzerfreundlichen Eigenschaften aus.

Die Shell ist zudem eine **grundlegende Programmiersprache**, die dank einiger spezieller Befehle Folgendes ermöglicht:

* die Verwendung von **Variablen**,
* **bedingte Ausführung** von Befehlen,
* die **Wiederholung** der Befehle.

Shell-Skripte haben den Vorteil, dass sie **schnell** und **zuverlässig** erstellt werden können – ganz **ohne Kompilierung** oder die Installation zusätzlicher Befehle. Ein Shell-Skript ist nur eine Textdatei ohne Schnick-Schnack (fett, kursiv, usw...).

!!! note "Hinweis"

    Obwohl die Shell eine „einfache“ Programmiersprache ist, ist sie dennoch sehr mächtig. Entscheidend ist das gute Design der implementierten Skripte.

Um ein Shell-Skript zu schreiben, muss man lediglich alle erforderlichen Befehle in einer einzigen Textdatei zusammenstellen. Indem man diese Datei ausführbar macht, liest die Shell sie nacheinander und führt die darin enthaltenen Befehle einen nach dem anderen aus. Es ist zudem möglich, es auszuführen, indem man den Namen des Skripts als Argument an die Bash-Binary übergibt.

Wenn die Shell auf einen Fehler trifft, zeigt sie eine Meldung an, um das Problem zu identifizieren, führt aber das Skript weiter aus. Aber es gibt Mechanismen, um die Ausführung eines Skripts zu stoppen, wenn ein Fehler auftritt. Befehlsspezifische Fehler werden ebenfalls auf dem Bildschirm oder in Dateien angezeigt.

Was ist ein gutes Skript? Es ist:

* **zuverlässig**: der Betrieb ist einwandfrei, auch im Falle von falscher Verwendung;
* **kommentiert**: Der Code ist mit Anmerkungen versehen, um das erneute Lesen sowie die zukünftige Weiterentwicklung zu erleichtern;
* **lesbar** : Der Stil entspricht den für das jeweilige Projekt vereinbarten Konventionen, der Code ist angemessen eingerückt, die Befehle sind durch Abstände gegliedert usw.
* **portabel**: Der Code läuft auf jedem Linux-System; dies umfasst Abhängigkeitsmanagement, Rechteverwaltung usw.
