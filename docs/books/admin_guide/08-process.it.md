---
title: Gestione dei processi
---

# Gestione dei processi

In questo capitolo si apprenderà come lavorare con i processi.

****

**Obiettivi**: In questo capitolo, futuri amministratori Linux impareranno come:

:heavy_check_mark: Riconoscere il `PID` e il `PPID` di un processo;  
:heavy_check_mark: Visualizzare e cercare processi;  
:heavy_check_mark: Gestire i processi.

:checkered_flag: **processi**, **linux**

**Conoscenza**: :star: :star:  
**Complessità**: :star:

**Tempo di lettura**: 20 minuti

****

## Generalità

Un sistema operativo è costituito da processi. Questi processi vengono eseguiti in un ordine specifico e sono correlati. Ci sono due categorie di processi, quelli focalizzati sull'ambiente utente e quelli focalizzati sull'ambiente hardware.

Quando viene eseguito un programma, il sistema creerà un processo posizionando i dati del programma e il codice in memoria e creando una **runtime stack**. Un processo è un'istanza di un programma con un ambiente di processore associato (contatore ordinale, registri, ecc.) e un ambiente di memoria.

Ogni processo ha:

* un *PID*: _**P**rocess **ID**entifier_, un identificatore di processo unico
* un *PPID*: _**P**arent **P**rocess **ID**entifier_, identificatore univoco del processo genitore

Grazie all'ereditarietà genitore-figlio, il processo `init` è il capostipite di tutti i processi.

* Un processo è sempre creato da un processo genitore
* Un processo genitore può avere più processi figlio

C'è una relazione genitore/figlio tra i processi. Un processo figlio è il risultato di un genitore che chiama la primitiva *fork()* e duplica il suo codice per creare un figlio. Il *PID* del processo figlio viene restituito al processo genitore in modo che possa comunicare. Ogni processo figlio ha l'identificatore del suo processo genitore, il *PPID*.

Il numero *PID* rappresenta il processo al momento dell'esecuzione. Al termine del processo, il numero è nuovamente disponibile per un altro processo. Eseguendo più volte lo stesso comando si otterrà ogni volta un *PID* diverso.<!-- TODO !\[Parent/child relationship between processes\](images/FON-050-001.png) -->!!! note "Nota"

    I processi non devono essere confusi con i _threads_. Ogni processo ha il suo contesto di memoria (risorse e spazio degli indirizzi), mentre i _thread_ dello stesso processo condividono questo contesto.

## Visualizzazione dei processi

Il comando `ps` visualizza lo stato dei processi in esecuzione.

```bash
ps [-e] [-f] [-u login]
```

Esempio:

```bash
# ps -fu root
```

| Opzione    | Descrizione                              |
| ---------- | ---------------------------------------- |
| `-e`       | Visualizza tutti i processi.             |
| `-f`       | Visualizza l'elenco in formato completo. |
| `-u` login | Visualizza i processi dell'utente.       |

Alcune opzioni aggiuntive:

| Opzione               | Descrizione                                             |
| --------------------- | ------------------------------------------------------- |
| `-g`                  | Visualizza i processi nel gruppo.                       |
| `-t tty`              | Visualizza i processi in esecuzione dal terminale.      |
| `-p PID`              | Visualizza le informazioni del processo.                |
| `-H`                  | Visualizza le informazioni in una struttura ad albero.  |
| `-l`                  | Visualizza in formato esteso.                           |
| `--sort COL`          | Ordina il risultato secondo una colonna.                |
| `--headers`           | Visualizza l'intestazione di ogni pagina del terminale. |
| `--format "%a %b %c"` | Personalizza il formato di visualizzazione dell'output. |

Senza un'opzione specificata, il comando `ps` visualizza solo i processi in esecuzione sul terminale corrente.

Il risultato viene visualizzato nelle seguenti colonne:

```bash
# ps -ef
UID  PID PPID C STIME  TTY TIME      CMD
root 1   0    0 Jan01  ?   00:00:03  /sbin/init
```

| Colonna | Descrizione                           |
| ------- | ------------------------------------- |
| `UID`   | Utente proprietario.                  |
| `PID`   | Identificatore di processo.           |
| `PPID`  | Identificatore del processo genitore. |
| `C`     | Priorità del processo.                |
| `STIME` | Data e ora di esecuzione.             |
| `TTY`   | Terminale di esecuzione.              |
| `TIME`  | Durata di elaborazione.               |
| `CMD`   | Comando eseguito.                     |

Il comportamento del controllo può essere completamente personalizzato:

```bash
# ps -e --format "%P %p %c %n" --sort ppid --headers
 PPID   PID COMMAND          NI
    0     1 systemd           0
    0     2 kthreadd          0
    1   516 systemd-journal   0
    1   538 systemd-udevd     0
    1   598 lvmetad           0
    1   643 auditd           -4
    1   668 rtkit-daemon      1
    1   670 sssd              0
```

## Tipi di processi

Il processo dell'utente:

* viene avviato da un terminale associato a un utente
* accede alle risorse tramite richieste o daemon

Il processo di sistema (*daemon*):

* viene avviato dal sistema
* non è associato a nessun terminale ed è di proprietà di un utente di sistema (spesso `root`)
* è caricato al momento dell'avvio, risiede in memoria ed è in attesa di una chiamata
* è solitamente identificato dalla lettera `d` associata al nome del processo

I processi di sistema sono quindi chiamati daemon (***D**isk **A**nd **E**xecution **MON**itor*).

## Autorizzazioni e diritti

Le credenziali dell'utente vengono passate al processo creato quando viene eseguito un comando.

Per impostazione predefinita, l'`EUID` (identificatore utente effettivo) e l'`EGID` (identificatore gruppo effettivo) di un processo coincidono con l'`RUID` (identificatore utente reale) e l'`RGID` (identificatore gruppo reale). `EUID` e `EGID` si riferiscono rispettivamente all'`UID` e al `GID` del processo corrispondente, mentre `RUID` e `RGID` si riferiscono rispettivamente all'`UID` e al `GID` dell'iniziatore originale del processo.

Quando a un comando vengono assegnati permessi `SUID` o `SGID`, dopo che l'utente ha eseguito il comando, l'`EUID` o l'`EGID` del processo cambiano nel `UID` o `GID` del comando, anziché nel `UID` (`RUID`) o `GID` (`RGID`) dell'utente che ha avviato il processo. Pertanto, in circostanze particolari, l'`EUID` (o l'`EGID`) del processo può essere diverso dall'`RUID` (o dal `RGID`).

Ogni volta che si accede a un file, il sistema verifica i diritti del processo in base ai suoi identificatori effettivi.

## Gestione dei processi

Un processo non può essere eseguito indefinitamente, perché questo sarebbe a discapito di altri processi in esecuzione e impedirebbe il multitasking.

Pertanto, il tempo di elaborazione totale disponibile viene suddiviso in piccoli intervalli e ogni processo (con una priorità) accede al processore in modo sequenziale. Il processo assumerà diversi stati durante il suo ciclo di vita, tra cui:

* ready: in attesa della disponibilità del processore
* in esecuzione: accede al processore
* sospeso: in attesa di un I/O (input/output)
* fermato: in attesa di un segnale da un altro processo
* zombie: richiesta di distruzione
* morto: il processo genitore termina il processo figlio

La sequenza di chiusura del processo è la seguente:

1. Chiusura dei file aperti
2. Rilascio della memoria usata
3. Invio di un segnale ai processi genitore e figlio

Quando un processo genitore termina, i suoi figli vengono detti orfani. Vengono quindi adottati dal processo `init`, che provvederà a distruggerli.

### La priorità di un processo

GNU/Linux appartiene alla famiglia dei sistemi operativi a condivisione di tempo. I processori lavorano in time-sharing e ogni processo occupa una parte del tempo del processore. I processi vengono classificati per priorità:

* Processo in tempo reale: il processo con priorità **0-99** è programmato dall'algoritmo di schedulazione in tempo reale.
* Processi ordinari: i processi con priorità dinamiche da **100-139** sono programmati utilizzando un algoritmo di schedulazione completamente equo.
* Valore di nice: parametro utilizzato per regolare la priorità di un processo ordinario. L'intervallo è **-20-19**.

La priorità predefinita di un processo è **0**.

### Modalità di funzionamento

I processi possono essere eseguiti in due modi:

* **sincrona**: l'utente perde l'accesso alla shell durante l'esecuzione del comando. Il prompt dei comandi riappare alla fine dell'esecuzione del processo.
* **asincrona**: il processo viene elaborato in background. Il prompt dei comandi viene visualizzato di nuovo immediatamente.

I vincoli della modalità asincrona:

* il comando o lo script non devono attendere l'input della tastiera
* il comando o lo script non devono restituire alcun risultato sullo schermo
* chiudere la shell termina il processo

## Comandi di gestione dei processi

### Comando `kill`

Il comando `kill` invia un segnale di arresto a un processo.

```bash
kill [-signal] PID
```

Esempio:

```bash
kill -9 1664
```

| Codice | Segnale   | Descrizione                                                                                                   |
| ------ | --------- | ------------------------------------------------------------------------------------------------------------- |
| `2`    | *SIGINT*  | Interrompe il processo (++control+"c"++)                                                                      |
| `9`    | *SIGKILL* | Il processo viene terminato immediatamente                                                                    |
| `15`   | *SIGTERM* | Arresto pulito del processo                                                                                   |
| `18`   | *SIGCONT* | Riprende il processo. I processi che utilizzano il segnale SIGSTOP possono usarlo per continuare l'esecuzione |
| `19`   | *SIGSTOP* | Sospende il processo (ferma il processo). L'effetto di questo segnale è equivalente a ++ctrl+"z"++            |

I segnali sono i mezzi di comunicazione tra i processi. Il comando `kill` invia un segnale a un processo.

!!! tip "Suggerimento"

    L'elenco completo dei segnali presi in considerazione dal comando `kill` è disponibile digitando il comando:

    ```
    $ man 7 signal
    ```

### Comando `nohup`

`nohup` consente di avviare un processo indipendentemente da una connessione.

```bash
nohup comando
```

Esempio:

```bash
nohup myprogram.sh 0</dev/null &
```

`nohup` ignora il segnale `SIGHUP` inviato quando un utente si disconnette.

!!! Note "Domanda"

    `nohup` gestisce l'output e l'errore standard ma non l'input standard, da cui il reindirizzamento di questo input a `/dev/null`.

### [Ctrl] + [z]

Il processo sincrono viene temporaneamente sospeso premendo contemporaneamente i tasti ++control+"z"++. L'accesso al prompt viene ripristinato dopo la visualizzazione del numero del processo appena sospeso.

### Istruzione `&`

L'istruzione `&` esegue il comando in modo asincrono (il comando viene quindi chiamato *job*) e visualizza il numero di *job*. L'accesso al prompt viene quindi restituito.

Esempio:

```bash
$ time ls -lR / > list.ls 2> /dev/null &
[1] 15430
$
```

Il numero di *job* viene assegnato durante l'elaborazione in background e viene visualizzato tra parentesi quadre, seguito dal `PID`.

### Comandi `fg` e `bg`

Il comando `fg` mette il processo in primo piano:

```bash
$ time ls -lR / > list.ls 2>/dev/null &
$ fg 1
time ls -lR / > list.ls 2> /dev/null
```

mentre il comando `bg` lo sposta in background:

```bash
[CTRL]+[Z]
^Z
[1]+ Stopped
$ bg 1
[1] 15430
$
```

Sia che sia stato messo in background al momento della creazione con l'argomento `&` o successivamente con i tasti ++control+"z"++, un processo può essere riportato in primo piano con il comando `fg` e il suo numero di job.

### Comando `jobs`

Il comando `jobs` visualizza l'elenco dei processi in esecuzione in background e specifica il loro numero di job.

Esempio:

```bash
$ jobs
[1]- Running    sleep 1000
[2]+ Running    find / > arbo.txt
```

Le colonne rappresentano:

1. numero di job
2. l'ordine di esecuzione dei processi:

   * un `+` : il processo selezionato per impostazione predefinita per i comandi `fg` e `bg` quando non viene specificato alcun numero di job
   * un `-` : questo processo è il processo successivo che prenderà il posto del processo contrassegnato con `+` `+`

3. *Running* (processo in esecuzione) o *Stopped* (processo sospeso)
4. il comando

### Comandi `nice` e `renice`

Il comando `nice` consente di eseguire un comando specificandone la priorità.

```bash
nice priorità comando
```

Esempio di utilizzo:

```bash
nice --adjustment=-5 find / -name "file"

nice -n -5 find / -name "file"

nice --5 find / -name "file"

nice -n 5 find / -name "file"

nice find / -name "file"
```

A differenza di `root`, un utente standard può solo ridurre la priorità di un processo e saranno accettati solo valori compresi tra 0 e 19.

Come mostrato nell'esempio precedente, i primi tre comandi indicano l'impostazione del valore di Nice a "-5", mentre il secondo comando è quello consigliato. Il quarto comando indica l'impostazione del valore di Nice su "5". Per il quinto comando, il fatto di non digitare alcuna opzione significa che il valore di Nice è impostato su "10".

!!! tip "Suggerimento"

    "Nice" è l'abbreviazione di "niceness". 
    
    Digitando direttamente il comando `nice` si ottiene il valore Nice della shell corrente. 
    
    È possibile eliminare il limite del valore di Nice per ciascun utente o gruppo modificando il file `/etc/security/limits.conf`.

Esempio:

```bash
renice priorità [-g GID] [-p PID] [-u UID]
```

Esempio:

```bash
renice -n 15 -p 1664
```

| Opzione | Descrizione                                 |
| ------- | ------------------------------------------- |
| `-g`    | `GID` del gruppo proprietario del processo. |
| `-p`    | `PID` del processo.                         |
| `-u`    | `UID` del proprietario del processo.        |

Il comando `renice` agisce sui processi già in esecuzione. Pertanto, è possibile modificare la priorità di un processo specifico e di più processi appartenenti a un utente o a un gruppo.

!!! Tip "Suggerimento"

    Il comando `pidof`, associato al comando `xargs` (vedi il corso Comandi avanzati), permette di applicare una nuova priorità in un singolo comando:

    ```
    $ pidof sleep | xargs renice -n 20
    ```

Per adattarsi a distribuzioni diverse, si dovrebbe cercare di usare il più possibile forme di comando come `nice -n 5` o `renice -n 6`.

### Comando `top`

Il comando `top` visualizza i processi e il loro consumo di risorse.

```bash
$ top
PID  USER PR NI ... %CPU %MEM  TIME+    COMMAND
2514 root 20 0       15    5.5 0:01.14   top
```

| Colonna   | Descrizione                       |
| --------- | --------------------------------- |
| `PID`     | Identificatore del processo.      |
| `USER`    | Utente proprietario.              |
| `PR`      | Priorità del processo.            |
| `NI`      | Valore di Nice.                   |
| `%CPU`    | Carico del processore.            |
| `%MEM`    | Carico di memoria.                |
| `TIME+`   | Tempo di utilizzo del processore. |
| `COMMAND` | Comando eseguito.                 |

Il comando `top` permette di controllare i processi in tempo reale e in modalità interattiva.

### Comandi `pgrep` e `pkill`

Il comando `pgrep` cerca tra i processi in esecuzione un nome di processo e visualizza il *PID* che soddisfa i criteri di selezione sull'output standard.

Il comando `pkill` invia a ogni processo il segnale specificato (per impostazione predefinita *SIGTERM*).

```bash
pgrep processo
pkill [opzione] [-segnale] processo
```

Esempi:

* Ottenere il numero del processo di `sshd`:

  ```bash
  pgrep -u root sshd
  ```

* Terminare tutti i processi di `tomcat`:

  ```bash
  pkill tomcat
  ```

!!! note "Nota"

    Prima di terminare un processo, è meglio sapere esattamente a cosa serve; in caso contrario, si possono verificare crash del sistema o altri problemi imprevedibili.

Oltre a inviare segnali ai processi interessati, il comando `pkill` può anche terminare la sessione di connessione dell'utente in base al numero di terminale, come ad esempio:

```bash
pkill -t pts/1
```

### Comando `killall`

Questo comando funziona più o meno come il comando `pkill`. L'utilizzo è: `killall [opzione] [ -s SIGNAL | -SIGNAL ] NOME`. Il segnale predefinito è *SIGTERM*.

| Opzioni | Descrizione                                                                      |
|:------- |:-------------------------------------------------------------------------------- |
| `-l`    | elenca tutti i nomi dei segnali conosciuti                                       |
| `-i`    | chiede conferma prima di terminare                                               |
| `-I`    | corrispondenza del nome del processo senza distinzione tra maiuscole e minuscole |

Esempio:

```bash
killall tomcat
```

### Comando `pstree`

Questo comando visualizza i processi in formato ad albero; la sua sintassi è `pstree [opzione]`.

| Opzione | Descrizione                                      |
|:------- |:------------------------------------------------ |
| `-p`    | Visualizza il PID del processo                   |
| `-n`    | Ordina l'output per PID                          |
| `-h`    | Evidenzia il processo corrente e i suoi antenati |
| `-u`    | Mostra le transizioni uid                        |

```bash
$ pstree -pnhu
systemd(1)─┬─systemd-journal(595)
           ├─systemd-udevd(625)
           ├─auditd(671)───{auditd}(672)
           ├─dbus-daemon(714,dbus)
           ├─NetworkManager(715)─┬─{NetworkManager}(756)
           │                     └─{NetworkManager}(757)
           ├─systemd-logind(721)
           ├─chronyd(737,chrony)
           ├─sshd(758)───sshd(1398)───sshd(1410)───bash(1411)───pstree(1500)
           ├─tuned(759)─┬─{tuned}(1376)
           │            ├─{tuned}(1381)
           │            ├─{tuned}(1382)
           │            └─{tuned}(1384)
           ├─agetty(763)
           ├─crond(768)
           ├─polkitd(1375,polkitd)─┬─{polkitd}(1387)
           │                       ├─{polkitd}(1388)
           │                       ├─{polkitd}(1389)
           │                       ├─{polkitd}(1390)
           │                       └─{polkitd}(1392)
           └─systemd(1401)───(sd-pam)(1404)
```

### Processi orfani e processi zombie

**processo orfano**: Quando un processo genitore termina, i suoi figli sono detti orfani. Il processo init adotta questi processi e la raccolta dello stato continua finché non vengono distrutti. Da un punto di vista concettuale, il processo orfano non comporta alcun rischio.

**processo zombie**: Dopo che un processo figlio ha completato il suo lavoro e viene terminato, il suo processo genitore deve chiamare la funzione di elaborazione del segnale wait() o waitpid() per ottenere lo stato di terminazione del processo figlio. Se il processo genitore non lo fa, anche se il processo figlio è già uscito, conserva le informazioni sullo stato di uscita nella tabella dei processi di sistema. Poiché il processo genitore non può ottenere le informazioni di stato del processo figlio, questi processi continueranno a occupare risorse nella tabella dei processi. I processi in questo stato vengono chiamati zombie.

Rischio:

* Occupano le risorse del sistema e causano una riduzione delle prestazioni della macchina.
* Impossibile generare nuovi processi figli.

Come si può verificare la presenza di processi zombie nel sistema attuale?

```bash
ps -lef | awk '{print $2}' | grep Z
```

Questi caratteri possono comparire in questa colonna:

* **D** - sospensione ininterrotta (di solito IO)
* **I** - thread del kernel inattivo
* **R** - in esecuzione o eseguibile (in coda di esecuzione)
* **S** - sospensione interrompibile (attesa del completamento di un evento)
* **T** - fermato dal segnale di controllo del job
* **t** - interrotto dal debugger durante il tracciamento
* **W** - paging (non più valido dal kernel 2.6.xx)
* **X** - morto (non si dovrebbe mai vedere)
* **Z** - processo defunto ("zombie"), terminato ma non recuperato dal suo genitore
