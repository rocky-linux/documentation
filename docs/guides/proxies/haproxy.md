---
title: HAProxy TCP Load Balancer and Reverse Proxy
author: Neel Chauhan
tags:
  - proxy
  - proxies
---

## Introduction

[HAProxy](https://www.haproxy.org/) is a high-performance TCP and HTTP reverse proxy load balancer used by major websites including GitHub, Stack Overflow, Reddit, Slack, and Tumblr. Most consider it the *de-facto* open source load balancer.

## Prerequisites and assumptions

The following are minimum requirements for using this procedure:

- At least one TCP server hosted behind the HAProxy installation

## Installing HAProxy

To install HAProxy, first install the EPEL (Extra Packages for Enterprise Linux) repository:

```bash
dnf install -y epel-release
```

Then install HAProxy:

```bash
dnf install -y haproxy
```

## Configuring HAProxy

To configure HAProxy, first backup the stock configuration and then. The author uses `vim` for this, but if you prefer `nano` or something else, go ahead and substitute that in:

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

Change the IP addresses and port number for each backend TCP server on your LAN. You can use the `server` directive as many times for each server as you need to.

## Listening on non-HTTP ports

If HAProxy is proxying a non-HTTP service (e.g. SSH), set the `haproxy_connect_any` flag:

```bash
setsebool -P haproxy_connect_any 1
```

## Enabling HAProxy

You can now enable HAProxy:

```bash
systemctl enable --now haproxy
```

## Conclusion

Modern web applications often use more capacity than what a single server or cloud instance can handle, making load balancing tools necessary.

While select cloud providers offer managed load balancers, running HAProxy often saves money and gives the flexibility to also use non-cloud servers. Companies such as 37signals and Dropbox do this.

In addition, even if you do not have a viral website or mobile app, HAProxy is still useful. For example, the author uses HAProxy as an SSH proxy on a VPS between his business and home connection due to direct connections being slow.
