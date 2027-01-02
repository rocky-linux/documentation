---
title: HAProxy – TCP Loadbalancer und Reverse-Proxy
author: Neel Chauhan
tags:
  - proxy
  - proxies
---

## Einleitung

[HAProxy](https://www.haproxy.org/) ist ein leistungsstarker TCP- und HTTP-Reverse-Proxy-Loadbalancer, der von großen Websites wie GitHub, Stack Overflow, Reddit, Slack und Tumblr eingesetzt wird. Die meisten Leute betrachten es als den _de facto_ Standard-Open-Source-Loadbalancer.

## Voraussetzungen

Im Folgenden sind die Mindestanforderungen für die Anwendung dieses Verfahrens aufgeführt:

- Mindestens ein TCP-Server, der hinter der HAProxy-Installation gehostet wird

## HAProxy-Installation

Um HAProxy zu installieren, richten Sie zunächst das EPEL-Repository (Extra Packages for Enterprise Linux) ein:

```bash
dnf install -y epel-release
```

Installieren Sie anschließend HAProxy:

```bash
dnf install -y haproxy
```

## HAProxy-Konfiguration

Um HAProxy zu konfigurieren, erstellen Sie zunächst ein Backup der vorhandenen Konfiguration und... Der Autor verwendet hierfür `vim`, aber wenn Sie `nano` oder etwas anderes bevorzugen, können Sie dies gerne einsetzen:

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

Ändern Sie die IP-Adressen und die Port-Nummer für jeden Backend-TCP-Server in Ihrem LAN. Sie können die `server`-Direktive für jeden Server so oft verwenden, wie Sie möchten.

## Lauschen auf Nicht-HTTP-Ports

Wenn HAProxy einen Nicht-HTTP-Dienst (z. B. SSH) als Proxy verwendet, setzen Sie das Flag `haproxy_connect_any`:

```bash
setsebool -P haproxy_connect_any 1
```

## HAProxy Aktivierung

Sie können HAProxy jetzt aktivieren:

```bash
systemctl enable --now haproxy
```

## Zusammenfassung

Moderne Webanwendungen beanspruchen häufig mehr Kapazität, als ein einzelner Server oder eine Cloud-Instanz bewältigen kann; daher sind Load-Balancing-Tools erforderlich.

Während einige Cloud-Anbieter Managed Load Balancer bereitstellen, spart der Einsatz von HAProxy häufig Kosten und bietet zudem die Flexibilität, auch Server außerhalb der Cloud zu nutzen. Unternehmen wie 37signals und Dropbox tun dies.

Darüber hinaus ist HAProxy selbst dann nützlich, wenn Sie keine virale Website oder mobile App haben. Der Autor verwendet beispielsweise HAProxy als SSH-Proxy auf einem VPS zwischen seinem geschäftlichen und seinem privaten Anschluss, da direkte Verbindungen langsam sind.
