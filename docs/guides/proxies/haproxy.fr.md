---
title: Équilibreur de charge TCP et proxy inverse HAProxy
author: Neel Chauhan
tags:
  - proxy
  - proxies
---

## Introduction

[HAProxy](https://www.haproxy.org/) est un répartiteur de charge (load balancer) et proxy inverse TCP et HTTP haute performance, utilisé par des sites web majeurs tels que GitHub, Stack Overflow, Reddit, Slack et Tumblr. La plupart le considèrent comme l’équilibreur de charge open source _de facto_ standard.

## Prérequis

Voici les exigences minimales pour utiliser cette procédure :

- Au moins un serveur TCP hébergé derrière l'installation de HAProxy

## Installation de HAProxy

Pour installer HAProxy, commencez par installer le dépôt EPEL (Extra Packages for Enterprise Linux) :

```bash
dnf install -y epel-release
```

Ensuite installez `HAProxy` :

```bash
dnf install -y haproxy
```

## Configuration de HAProxy

Pour configurer HAProxy, commencez par sauvegarder la configuration d'origine, puis... L'auteur utilise `vim` pour cela, mais si vous préférez `nano` ou un autre outil, n'hésitez pas à l'utiliser à la place :

```bash
cp /etc/haproxy/haproxy.cfg /etc/haproxy/haproxy.cfg.old
vim /etc/haproxy/haproxy.cfg
```

```bash
frontend www_front
    bind *:22
    mode tcp
    default_backend www_back

backend www_back
    mode tcp
    balance roundrobin
    server server1 10.0.0.2:22 check
    server server2 10.0.0.3:22 check
```

Modifiez les adresses IP et le numéro de port de chaque serveur TCP backend sur votre réseau local (LAN). Vous pouvez utiliser la directive `server` autant de fois que nécessaire pour chaque serveur.

## Écoute sur des ports non HTTP

Si HAProxy sert de proxy pour un service non-HTTP (par exemple SSH), activez l'indicateur `haproxy_connect_any` :

```bash
setsebool -P haproxy_connect_any 1
```

## Activation de HAProxy

Vous pouvez désormais activer HAProxy :

```bash
systemctl enable --now haproxy
```

## Conclusion

Les applications Web modernes utilisent souvent plus de capacité qu'un seul serveur ou qu'une seule instance cloud ne peut en gérer, ce qui rend les outils d'équilibrage de charge nécessaires.

Bien que certains fournisseurs infonuagiques proposent des répartiteurs de charge gérés, l’utilisation de HAProxy permet souvent de réaliser des économies et offre la souplesse d’intégrer également des serveurs hors cloud. Des entreprises comme 37signals et Dropbox font ainsi.

De plus, même si vous n’avez pas de site Web ou d’application mobile qui connaît un succès viral, HAProxy demeure utile. Par exemple, l'auteur utilise HAProxy comme proxy SSH sur un VPS entre sa connexion professionnelle et sa connexion personnelle, les connexions directes étant lentes.
