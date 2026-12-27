---
title: Variables - Utilisation avec les logs
author: Steven Spencer
contributors: Antoine Le Morvan, Ganna Zhyrnova
tested_with: 8.5
tags:
  - bash scripting
  - bash
  - Exemple de variables
---

# Utilisation de variables – Une application concrète avec des journaux « log »

## Introduction

Dans la leçon deux, "bash - Utiliser des variables", vous avez vu quelques façons de faire avec des variables et appris beaucoup sur les variables qui peuvent être utilisées. Il ne s’agit là que d’un exemple concret de l’utilisation de variables dans vos scripts Bash.

## Information

Lorsqu'un administrateur système doit gérer les fichiers de log, il y a parfois des divers formats qui entrent en jeu. Supposons que vous voulez obtenir des informations sur le fichier `dnf.log` (`/var/log/dnf.log`). Regardons rapidement à quoi ressemble ce fichier journal en utilisant `tail /var/log/dnf.log` :


```
2022-05-04T09:02:18-0400 DEBUG extras: using metadata from Thu 28 Apr 2022 04:25:35 PM EDT.
2022-05-04T09:02:18-0400 DEBUG repo: using cache for: powertools
2022-05-04T09:02:18-0400 DEBUG powertools: using metadata from Thu 28 Apr 2022 04:25:36 PM EDT.
2022-05-04T09:02:18-0400 DEBUG repo: using cache for: epel
2022-05-04T09:02:18-0400 DEBUG epel: using metadata from Tue 03 May 2022 11:55:16 AM EDT.
2022-05-04T09:02:18-0400 DEBUG repo: using cache for: epel-modular
2022-05-04T09:02:18-0400 DEBUG epel-modular: using metadata from Sun 17 Apr 2022 07:09:16 PM EDT.
2022-05-04T09:02:18-0400 INFO Last metadata expiration check: 3:07:06 ago on Wed 04 May 2022 05:55:12 AM EDT.
2022-05-04T09:02:18-0400 DDEBUG timer: sack setup: 512 ms
2022-05-04T09:02:18-0400 DDEBUG Cleaning up.
```

Maintenant, jetez un coup d'œil au fichier de log `messages`, `tail /var/log/messages` :

```
May  4 08:47:19 localhost systemd[1]: Starting dnf makecache...
May  4 08:47:19 localhost dnf[108937]: Metadata cache refreshed recently.
May  4 08:47:19 localhost systemd[1]: dnf-makecache.service: Succeeded.
May  4 08:47:19 localhost systemd[1]: Started dnf makecache.
May  4 08:51:59 localhost NetworkManager[981]: <info>  [1651668719.5310] dhcp4 (eno1): state changed extended -> extended, address=192.168.1.141
May  4 08:51:59 localhost dbus-daemon[843]: [system] Activating via systemd: service name='org.freedesktop.nm_dispatcher' unit='dbus-org.freedesktop.nm-dispatcher.service' requested by ':1.10' (uid=0 pid=981 comm="/usr/sbin/NetworkManager --no-daemon " label="system_u:system_r:NetworkManager_t:s0")
May  4 08:51:59 localhost systemd[1]: Starting Network Manager Script Dispatcher Service...
May  4 08:51:59 localhost dbus-daemon[843]: [system] Successfully activated service 'org.freedesktop.nm_dispatcher'
May  4 08:51:59 localhost systemd[1]: Started Network Manager Script Dispatcher Service.
May  4 08:52:09 localhost systemd[1]: NetworkManager-dispatcher.service: Succeeded.
```

Et finissons par jeter un coup d'œil sur la sortie de la commande `date` :

```
Wed May  4 09:47:00 EDT 2022
```

## Résultats et Objectifs

Ce que nous pouvons voir ici, c'est que les deux fichiers de log, `dnf.log` et `messages` affichent la date de manière complètement différente. Si nous voulions récupérer les informations du log `messages` dans un script `bash` en utilisant `date` nous pourrions le faire sans grand problème, mais obtenir les mêmes informations à partir du fichier `dnf.log` prendrait quelque temps. Supposons qu’en tant qu’administrateur système, vous deviez examiner le fichier `dnf.log` quotidiennement pour vous assurer qu’aucun élément n’a été ajouté au système à votre insu ou n’est susceptible de causer des problèmes. Vous souhaitez que ces renseignements soient extraits du fichier `dnf.log` en fonction de la date, puis envoyés par courriel quotidiennement. Vous utiliserez une tâche `cron` pour automatiser cela, mais nous devons d’abord obtenir un script qui effectuera l’action souhaitée.

## Script

Pour parvenir à vos fins, vous utiliserez une variable nommée « today » dans votre script, laquelle formatera la date selon celle qui s’affiche dans le fichier `dnf.log`.  Pour obtenir le format correct de `date`, nous utilisons `+%F` qui nous donnera le format « yyyy-mm-dd » que nous recherchons. Comme seule la date nous intéresse — et non les heures ou toute autre information —, c’est tout ce dont nous aurons besoin pour extraire les renseignements pertinents du fichier `dnf.log`. Essayez cette partie du script :

```
#!/usr/bin/env bash
# script to grab dnf.log data and send it to administrator daily

today=$(date +%F)
echo $today
```

Vous utilisez ici la commande `echo` pour vérifier si le formatage de la date a bien réussi. Lorsque vous exécutez le script, vous devriez obtenir un résultat affichant la date d’aujourd’hui, et qui ressemble à ceci :

```
2022-05-04
```

Dans ce cas, c’est parfait : on peut supprimer la ligne de « débogage » et poursuivre. Ajoutons une autre variable nommée « logfile » que nous définirons à `/var/log/dnf.log`, puis voyons si nous pouvons effectuer une recherche avec `grep` en utilisant notre variable « today ». Pour l'instant, laissez-le fonctionner avec la sortie standard :

```
#!/usr/bin/env bash
# script to grab dnf.log data and send it to administrator daily

today=`date +%F`
logfile=/var/log/dnf.log

/bin/grep $today $logfile
```

Le fichier `dnf.log` contient quotidiennement une grande quantité d’informations ; l'auteur ne les affiche donc pas ici, mais le résultat que vous verrez ne contiendra que les données du jour. Essayez le script et, s’il fonctionne, vous pourrez passer à l’étape suivante. Une fois le résultat vérifié, l’étape suivante consiste à effectuer une redirection pour envoyer l’information par courriel.

!!! tip "Astuce"

    Vous devez avoir installé `mailx` et un démon de messagerie, tel que `postfix`, pour réaliser cette prochaine étape. Il faudra *probablement* aussi effectuer une certaine configuration pour que vous puissiez recevoir des courriels provenant de votre serveur à l’adresse courriel de votre entreprise. Ne vous préoccupez pas de ces étapes pour l’instant; vous pouvez consulter le fichier `maillog` pour vérifier si la tentative a eu lieu, puis prendre les mesures nécessaires pour assurer l’acheminement des courriels de votre serveur vers votre adresse courriel. Ce document n'abordera pas le sujet. Pour l'instant :

    ```
    dnf install mailx postfix
    systemctl enable --now postfix
    ```

```
#!/usr/bin/env bash
# script to grab dnf.log data and send it to administrator daily

today=`date +%F`
logfile=/var/log/dnf.log

/bin/grep $today $logfile | /bin/mail -s "DNF logfile data for $today" systemadministrator@domain.ext
```

Veuillez examiner maintenant les ajouts au script. Vous avez ajouté un signe `pipe` `|` pour rediriger la sortie vers `/bin/mail`, défini l’objet du courriel (`-s`) à l’aide du contenu entre guillemets, et désigné « systemadministrator@domain.ext » comme destinataire. Remplacez ce dernier bit par votre adresse e-mail, puis essayez à nouveau d'exécuter le script.

Comme mentionné, vous ne recevrez probablement pas le courriel sans apporter certaines modifications à votre configuration de messagerie Postfix. Toutefois, vous devriez constater la tentative dans `/var/log/maillog`.

## Étapes suivantes

La prochaine étape consiste à faire en sorte que votre serveur puisse envoyer des courriels. Vous pouvez consulter [Postfix for Reporting](../../../guides/email/postfix_reporting.md) pour vous aider à démarrer sur ce plan. Vous devez également automatiser ce script pour qu’il s’exécute quotidiennement; pour ce faire, vous utiliserez `cron`. Il existe plusieurs références ici : [cron](../../../guides/automation/cron_jobs_howto.md), [anacron](../../../guides/automation/anacron.md) et [cronie](../../../guides/automation/cronie.md). Pour en savoir plus sur le formatage des dates, consultez `man date` ou [ce lien](https://man7.org/linux/man-pages/man1/date.1.html).
