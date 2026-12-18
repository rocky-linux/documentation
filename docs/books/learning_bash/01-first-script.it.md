---
title: Bash - Primo script
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
tested_with: 8.5
tags:
  - education
  - bash scripting
  - bash
---

# Bash - Primo script

In questo capitolo imparerete a scrivere il vostro primo script in bash.

****

**Obiettivi**: In questo capitolo imparerete a:

:heavy_check_mark: Scrivere il vostro primo script in bash;  
:heavy_check_mark: Eseguire il vostro primo script;  
:heavy_check_mark: Specificare quale shell usare con il cosiddetto shebang.

:checkered_flag: **linux**, **script**, **bash**

**Conoscenza**: :star:  
**Complessità**: :star:

**Tempo di lettura**: 10 minuti

****

## Il mio primo script

Per iniziare a scrivere uno script di shell, è conveniente utilizzare un editor di testo che supporti l'evidenziazione della sintassi.

`vim`, ad esempio, è un ottimo strumento per questo scopo.

Il nome dello script deve rispettare alcune regole:

* nessun nome di comandi esistenti;
* solo caratteri alfanumerici, trattini o trattini bassi (no spazi, caratteri speciali o accentati);
* estensione .sh per indicare che si tratta di uno script di shell.

!!! note "Nota"

    In queste lezioni l'autore utilizza il simbolo "$" per indicare il prompt dei comandi dell'utente.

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

Per poter eseguire questo script, come argomento di bash:

```bash
$ bash hello-world.sh
Hello world!
```

O, più semplicemente, dopo avergli assegnato i permessi di esecuzione:

```bash
$ chmod u+x ./hello-world.sh
$ ./hello-world.sh
Hello world!
```

!!! note "Nota"

    Per eseguire lo script, è necessario chiamarlo con `./` prima del nome quando ci si trova nella directory in cui risiede lo script. Se non si trova in quella directory, è necessario richiamarlo con l'intero percorso dello script, OPPURE collocarlo in una directory che si trova all'interno della variabile d'ambiente PATH (esempi: `/usr/local/sbin`, `/usr/local/bin`, ecc.)
    L'interprete rifiuterà di eseguire uno script presente nella directory corrente senza indicare un percorso (qui con `./` prima di esso).
    
    Il comando `chmod` deve essere passato una sola volta su uno script appena creato.

La prima riga da scrivere in qualsiasi script è quella che indica il nome del binario di shell da usare per eseguirlo. Se si vuole usare la shell `ksh` o il linguaggio interpretato `python`, si sostituisce la riga:

```bash
#!/usr/bin/env bash
```

con:

```bash
#!/usr/bin/env ksh
```

o con :

```bash
#!/usr/bin/env python
```

Questa prima riga si chiama "`shebang`". Inizia con i caratteri `#!` seguiti dal percorso del binario dell'interprete dei comandi da utilizzare.

!!! hint "A proposito dello shebang"

    Può capitare di incontrare il "shebang" in uno script esaminato che non contiene la sezione "env" e contiene semplicemente l'interprete da usare. (Esempio: `#!/bin/bash`). Il metodo dell'autore è considerato il modo raccomandato e corretto per formattare il "shebang".
    
    Perché si raccomanda il metodo dell'autore? Perché aumenta la portabilità dello script. Se per qualche motivo l'interprete si trovasse in una directory completamente diversa, l'interprete verrebbe **comunque** trovato se si usasse il metodo dell'autore.

Durante il processo di scrittura, conviene rileggere lo script, aiutandosi in particolare con i commenti:

* una presentazione generale, all'inizio, per indicare lo scopo dello script, il suo autore, la sua versione, il suo utilizzo, ecc.
* lungo il testo per aiutare a comprendere le azioni.

I commenti possono essere inseriti su una riga separata o alla fine di una riga contenente un comando.

Esempio:

```bash
# Questo programma visualizza la data
date # Questa riga è la riga che visualizza la data!
```
