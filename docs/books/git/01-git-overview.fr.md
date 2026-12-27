---
title: Introduction à Git
author: tianci li
contributors: Steven Spencer, Ganna Zhyrnova, Serge
update: 2026-11-26
---

## Introduction

Lorsqu’il est question de Git, le contrôle de version est le concept clé.

**Gestion de versions** : méthode utilisée durant le développement pour gérer l’historique des modifications apportées aux fichiers, répertoires, projets, au code et à d’autres contenus, permettant ainsi de revenir facilement à un état antérieur, d’effectuer des sauvegardes et de consulter les changements.

Les avantages de l'utilisation du contrôle de version sont les suivants :

- Développement collaboratif entre plusieurs personnes, souvent à distance
- Suivi et enregistrement de l'historique d'un ou de plusieurs fichiers
- Organisation et protection du code source et de la documentation
- Statistiques de charge
- Développement en parallèle pour accroître l’efficacité
- Enregistrement de l'évolution complète du développement logiciel
- Allègement de la charge des développeurs, économies sur le temps et les coûts, et réduction significative du nombre d'erreurs

Même pour les personnes ayant peu ou pas d’expérience avec Git, le contrôle de version fait déjà partie intégrante de leur travail quotidien. Par exemple, les contrats, les curriculums vitæ et les documents importants comportent souvent de nombreuses versions. Cette méthode de gestion de versions manuelle les distingue principalement grâce aux noms de fichiers :

```text
Resume-2026-10-01-v1.pdf
Resume-2026-10-03-v2.pdf
...
```

Cependant, dans un environnement professionnel, un contrat commercial peut impliquer du personnel provenant de différents services, et gérer les détails précis de toute modification peut s'avérer très délicat. Dans les projets de logiciels et les domaines d'ingénierie, il est également nécessaire de résoudre de tels problèmes, c'est pourquoi Git a été créé.

La définition officielle de Git est la suivante :

> Git est un système de contrôle de version distribué gratuit et open-source, conçu pour gérer des projets de petite ou très grande envergure avec rapidité et efficacité.

En plus de [Git](https://git-scm.com/), il existe également d'autres systèmes de contrôle de version tels que [SVN](https://subversion.apache.org/) et [CVS](https://cvs.nongnu.org/).

## Classification des systèmes de contrôle de version

1. **Gestion de version locale** – Stocke les versions historiques des fichiers sur le disque dur de l'ordinateur local et enregistre les mises à jour des fichiers sous forme d'instantanés ou de fichiers correctifs. Ce système de contrôle de version ne prend pas en charge la collaboration entre plusieurs personnes sur différents appareils. Il est mieux adapté aux utilisateurs individuels. Un représentant typique est le système
   [RCS](https://www.gnu.org/software/rcs/).
2. **Gestion de versions centralisée (aussi appelée contrôle de version centralisé)** –
   Stocke l’ensemble de l’historique des versions de manière uniforme sur un serveur central.
   Les utilisateurs ne conservent localement que la copie la plus récente et synchronisée des fichiers. Pour soumettre des mises à jour et consulter les versions antérieures, l’utilisateur doit disposer d’une connexion Internet. Si le serveur central tombe en panne, toutes les données seront perdues ; il s’agit d’un point de défaillance critique. Un représentant typique est SVN.
3. **Contrôle de version distribué** – Chaque utilisateur synchronise localement l’historique complet des versions du projet, ce qui permet de soumettre des modifications hors ligne et de consulter l’historique intégral sans avoir besoin d’une connexion Internet. Un représentant typique est Git.

## Histoire de Git

Si vous connaissez l’histoire de la naissance de GNU/Linux, vous devriez connaître la chronologie de ces événements marquants :

> **1982** : Le système UNIX d’AT&T est devenu une version commerciale qui, en plus d’être payante, ne permettait ni la distribution ni la reproduction gratuites. <br/>
> **1987** : Influencés par BSD, de nombreux experts amateurs ont mis au point leurs propres versions de systèmes de type UNIX. <br/> Pour enseigner le cours sur les systèmes d’exploitation, le professeur **Andrew S. Tanenbaum**, d’une université néerlandaise, a mis au point MINIX (une version simplifiée d’UNIX, fondée sur la 7e édition d’UNIX, qui était alors en vigueur), permettant ainsi aux étudiants de consulter et d’obtenir le code source complet du système d’exploitation. <br/>
> **1991** : Un étudiant nommé Linus Torvalds, de l’Université d’Helsinki en Finlande, se spécialisait en informatique et étudiait le système d’exploitation [MINIX](http://www.minix3.org/) à l’époque. <br/> Plus tard, Linus et quelques passionnés ont pris le système d’exploitation MINIX comme modèle. Ils ont utilisé des outils tels que Bash et GCC, les ont combinés avec des correctifs provenant de Linus lui-même et d’autres contributeurs.  
> Ils ont développé une version du noyau Linux et l’ont rendue accessible sur Internet pour permettre aux gens de l’étudier, de la télécharger et de l’améliorer. <br/> En **septembre** de la même année, la version 0.01 du noyau Linux a été publiée sur [le serveur FTP de FUNET](https://ftp.funet.fi/), avec 10 239 lignes de code. <br/> FUNET signifie Finnish University and Research Network. <br/> En **octobre** de la même année, la version 0.02 a été publiée. <br/> En **décembre** de la même année, la version 0.11 a été publiée. <br/>
> **Février 1992** : La version 0.12 du noyau Linux est publiée et distribuée sous la licence libre GPL.     La version précédente du noyau Linux ne permettait pas la redistribution commerciale. <br/>
> **14 mars 1994** : Publication de la version 1.0.0 du noyau Linux. <br/>

<br/>
Linus a publié le noyau Linux en Open Source, et de nombreux passionnés de logiciels libres à travers le monde y ont participé.
<br/> Avant 2002, tout en assurant la maintenance du noyau Linux, Linus consacrait beaucoup de temps à des tâches fastidieuses, comme la soumission de correctifs et la sauvegarde d’archives.

En **2002**, alors que la taille du code du noyau Linux augmentait de façon significative, sa maintenance est devenue de plus en plus difficile.        L’ensemble de l’équipe de projet a donc adopté un système de contrôle de version distribué propriétaire, [BitKeeper](https://www.bitkeeper.org/), pour gérer et maintenir le code.

De nombreux experts techniques de la communauté du logiciel libre se seraient préparé à étudier et à décortiquer BitKeeper, notamment le programmeur australien **Andrew Tridgwell**, créateur de Samba.

En **2005**, l’entreprise commerciale BitMover, qui a développé BitKeeper, a mis fin à son partenariat avec la communauté du noyau Linux — un projet à code source ouvert — et a révoqué le droit de cette communauté d’utiliser BitKeeper gratuitement. L'entreprise BitMover aurait soupçonné un développeur (Andrew Tridgell) d'avoir fait de l'ingénierie inverse sur le protocole.

Comme ils ne pouvaient plus utiliser BitKeeper, et que la maintenance du noyau Linux devait se poursuivre, Linus a développé un prototype fonctionnel Git en langage C en environ deux semaines. Linus a passé un mois à gérer le code source du noyau Linux avec Git.

Au moment de la publication du présent document, la version de Git est 2.98.0 (2026-12-21).

## Installation

- Pour le système d’exploitation Windows, téléchargez le [paquet d’installation](https://github.com/git-for-windows/git/releases/download/v2.56.1.windows.1/Git-2.56.1-64-bit.exe) sur l’ordinateur local et procédez à l’installation. Après l’installation, un clic droit sur une zone vide du bureau vous invitera à utiliser Git.
- Pour le système d’exploitation GNU/Linux – Pour les distributions en amont et en aval basées sur RHEL, exécutez la commande  
  `dnf -y install git`

Pour des instructions d’installation détaillées, [veuillez consulter le site officiel](https://git-scm.com/install/).

## Convention de nommage des fichiers

Les versions actuelles des logiciels adoptent principalement deux conventions de nommage :

- **SemVer (versionnage sémantique)** – Proposé par **Tom Preston-Werner** et largement utilisé au sein de la communauté mondiale du logiciel libre. Dans les conversations courantes, on parle aussi de la convention de nommage de version à trois segments ou de la convention de nommage de version séparée par des points. Son format de base est **X.Y.Z (version majeure.version mineure.numéro de révision)**, parfois accompagné d’identifiants de version étendus supplémentaires. Par exemple :

    ```text
    1.0.0
    2.1.5
    3.0.0-alpha
    4.2.5-beta.2
    5.6.0+20261125
    ```

  Les versions logicielles présentes dans le dépôt Rocky Linux adoptent cette convention de nommage.

  Veuillez noter que la spécification SemVer interdit explicitement les zéros non significatifs. Par exemple, ce type de nommage de version n’est pas conforme à la spécification :

    ```text
    01.02.03
    1.02.3
    2.1.005
    ```

  Pour plus d’information, [consultez le site officiel](https://semver.org/).

- **CalVer (versionnage par calendrier)** – c'est une convention de nommage des versions axée sur le calendrier de publication du projet. <br/> Les formats les plus populaires sont les suivants :

    - **YYYY.MINOR.MICRO** – « YYYY » représente une année à quatre chiffres, tandis que « MINOR » et « MICRO » commencent à 0 et augmentent chaque année. Par exemple, `2026.0.0`
    - **YYYY.M.D** –
      L’année, le mois et le jour correspondant à la date souhaitée. Les dates comportant moins de deux chiffres sont généralement complétées par un zéro initial, par exemple `2026.01.14`
    - **YYYY.M.D-modifier.N‌** –
      Par exemple `2026.5.4-alpha.2` <br/> <br/> <small> <br/>
      **🌐 Traductions** :
      [crowdin](https://crowdin.com/project/rockydocs/activity-stream)
      [rockydocs](https://crowdin.com/project/rockydocs/fr) <br/>
      **🌍 Traducteurs** :
      [Ganna Zhyrnova](https://crowdin.com/profile/anna_zhy/activity),
      [ambaradan](https://crowdin.com/profile/ambaradan/activity),
      [Enrico Billi](https://crowdin.com/profile/enrico.billi/activity),
      [tianci li](https://crowdin.com/profile/jimcat8/activity),
      [Serge](https://crowdin.com/profile/serge.croise/activity) <br/> </small> <br/>
