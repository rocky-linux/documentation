---
title: Tor-Relais
author: Neel Chauhan
contributors: Steven Spencer
tested_with: 8.7, 9.2
tags:
  - Proxy
  - Proxys
---

# Tor-Relais

## Einleitung

[Tor](https://www.torproject.org/) ist ein Anonymitätsdienst und eine Software, die den Datenverkehr über drei von Freiwilligen betriebene Server, sogenannte Relays, weiterleitet. Das Three-Hop-Design soll die Privatsphäre gewährleisten, indem es Überwachungsversuchen widersteht.

## Voraussetzungen

Die Mindestanforderungen für die Anwendung dieses Verfahrens sind folgende:

- Eine öffentliche IPv4-Adresse, entweder direkt auf dem Server oder mit Portweiterleitung
- Ein System, das rund um die Uhr laufen kann, um für das Tor-Netzwerk verfügbar zu sein
- Die Möglichkeit, Befehle als Root-Benutzer auszuführen oder mit `sudo` die Berechtigungen zu erhöhen
- Erfahrung mit einem Kommandozeilen-Editor. The author is using `vi` or `vim` here, but substitute in your favorite editor
- Comfort with changing SELinux and firewall settings
- An unmetered connection, or a connection with a high bandwidth limit
- Optional: A public IPv6 address for dual-stack connectivity

## Tor Installation

To install Tor, you need to first install the EPEL (Extra Packages for Enterprise Linux) and run updates:

```bash
dnf -y install epel-release && dnf -y update
```

Dann Tor installieren:

```bash
dnf -y install tor
```

## Tor Konfiguration

Nach der Installation der Pakete müssen Sie Tor konfigurieren. The author uses `vi` for this, but if you prefer `nano` or something else, go ahead and substitute that in:

```bash
vi /etc/tor/torrc
```

The default `torrc` file is pretty descriptive, but can get long if you just want a Tor relay. A minimum relay configuration is similar to this:

```bash
Nickname TorRelay
ORPort 9001
ContactInfo you@example.com
Log notice syslog
```

### Die Konfiguration im Detail

- The `Nickname` is a (non-unique) nickname for your Tor relay.
- The `ORPort` is the TCP port your Tor relay listens on. Die Vorbelegung lautet `9001`.
- The `ContactInfo` is your contact information, in case there's issues with your Tor relay. Set this to your email address.
- The `Log` is the severity and destination of your Tor relay logs. We are logging `notice` to prevent sensitive information from being logged, and `syslog` to output to the `systemd` log.

### System-Konfiguration

If you have chosen another TCP/IP port than `9001` (the default), you will need to adjust the SELinux `tor_port_t` to whitelist your Tor relay's port. Beispiel:

```bash
semanage port -a -t tor_port_t -p tcp 12345
```

Replace `12345` with the TCP Port you set in your `ORPort`.

You will also need to open your `ORPort` port in the firewall. Beispiel:

```bash
firewall-cmd --zone=public --add-port=9001/tcp
firewall-cmd --runtime-to-permanent
```

Replace `9001` with the TCP Port you set in your `ORPort`.

## Begrenzung der Bandbreite

If you do not want to dedicate all your bandwidth to Tor, say you have a fair use policy at your ISP, you can limit your bandwidth. You can limit in terms of bandwidth (e.g., 100 megabits) or traffic in a period of time (e.g., 5GB per day).

To do this, edit the `torrc` file:

```bash
vi /etc/tor/torrc
```

If you want to limit the bandwidth, you will need to append the following line to your `torrc` file:

```bash
RelayBandwidthRate 12500 KB
```

This will allow 12500 KB per second of bandwidth, which is about 100 megabits per second.

If you prefer to transfer a specific amount of traffic in a period of time, say per day, append the following instead:

```bash
AccountingStart day 00:00
AccountingMax 20 GB
```

Diese Werte bedeuten Folgendes:

- Your bandwidth accounting period is every day starting at 00:00 system time. You can also change `day` to `week` or `month`, or replace `00:00` with another time.
- In your bandwidth accounting period, you will transfer 20 GB. Increase or decrease the value if you want to allow more or less bandwidth for your relay.

What happens after you used your specified bandwidth? Your relay will block new connection attempts until the end of the period. Wenn das Relais in diesem Zeitraum nicht die angegebene Bandbreite verwendet hat, wird der Zähler ohne Ausfallzeit zurückgesetzt.

## Testen und Hochfahren

Once you have set your Tor relay configuration, the next step is to turn up the Tor daemon:

```bash
systemctl enable --now tor
```

In your systemd logs, you should get a line like:

```bash
Jan 14 15:46:36 hostname tor[1142]: Jan 14 15:46:36.000 [notice] Self-testing indicates your ORPort A.B.C.D:9001 is reachable from the outside. Excellent. Publishing server descriptor.
```

This indicates your relay is accessible.

Within a few hours, your relay will be listed on [Tor Relay Status](https://metrics.torproject.org/rs.html) by typing in your Nickname or public IP address.

## Überlegungen żum `Relay`

You can also extend the configuration to make your Tor relay an exit or bridge relay. You can also set up a maximum of 8 relays per public IP address. The Tor systemd unit file in EPEL is not designed for more than one instance, but the unit file can be copied and modified to accommodate a multi-relay setup.

Exit relays are the last hop of a Tor circuit connecting directly to websites. Bridge relays are unlisted relays that help users with internet censorship connect to Tor.

Options for the `torrc` file are in [the man page](https://2019.www.torproject.org/docs/tor-manual.html.en). Here, we describe a basic configuration for an exit and bridge relay.

### Betreiben eines Exit-Relays

!!! warning

    Wenn Sie ein Exit-Relay betreiben möchten, vergewissern Sie sich, dass Ihr ISP oder Hosting-Anbieter damit einverstanden ist. Missbrauchsbeschwerden über Exit-Relays sind sehr häufig, da sie den letzten Knotenpunkt eines Tor-Netzwerks darstellen, der im Namen von Tor-Nutzern direkt mit Websites verbunden ist. Viele ISPs und Hosting-Anbieter verbieten Tor-Exit-Relays aus diesem Grund.
    
    Wenn Sie sich nicht sicher sind, ob Ihr ISP Tor-Exit-Relays zulässt, lesen Sie die Nutzungsbedingungen oder fragen Sie Ihren ISP. Falls Ihr ISP dies nicht zulässt, suchen Sie sich einen anderen ISP oder Hosting-Anbieter oder ziehen Sie stattdessen ein Middle- oder Bridge-Relay in Betracht.

If you want to run an exit relay, you'll need to append the following to your `torrc`:

```bash
ExitRelay 1
```

However, this will use the following default exit policy:

```bash
ExitPolicy reject *:25
ExitPolicy reject *:119
ExitPolicy reject *:135-139
ExitPolicy reject *:445
ExitPolicy reject *:563
ExitPolicy reject *:1214
ExitPolicy reject *:4661-4666
ExitPolicy reject *:6346-6429
ExitPolicy reject *:6699
ExitPolicy reject *:6881-6999
ExitPolicy accept *:*
```

This exit policy blocks only a tiny subset of TCP ports, which allows abuse from BitTorrent and SSH, with which many ISPs are uncomfortable.

If you want to use a [reduced exit policy](https://gitlab.torproject.org/legacy/trac/-/wikis/doc/ReducedExitPolicy), you can set it in the `torrc`:

```bash
ReducedExitPolicy 1
```

You can also have a more restrictive exit policy, for instance only allowing DNS, HTTP, and HTTPS traffic. Sie können das wie folgt setzen:

```bash
ExitPolicy accept *:53
ExitPolicy accept *:80
ExitPolicy accept *:443
ExitPolicy reject *:*
```

Diese Werte bedeuten Folgendes:

- We allow exit traffic to TCP ports 53 (DNS), 80 (HTTP), and 443 (HTTPS) with our `ExitPolicy accept` lines
- We disallow exit traffic to any other TCP port with our wildcard `ExitPolicy reject` lines

If you want an unrestrictive exit policy, by only blocking SMTP traffic, this can be set as:

```bash
ExitPolicy reject *:25
ExitPolicy reject *:465
ExitPolicy reject *:587
ExitPolicy accpet *:*
```

Diese Werte bedeuten folgendes

- We disallow exit traffic to the standard SMTP TCP ports of 25, 465, and 587 in our `ExitPolicy reject` lines
- We allow exit traffic to all other TCP ports in our wildcard `ExitPolicy accept` line

We can also allow or block a range of ports as follows:

```bash
ExitPolicy accept *:80-81
ExitPolicy reject *:993-995
```

Diese Werte bedeuten Folgendes:

- We allow exit traffic to TCP ports 80-81
- We disallow exit traffic to TCP ports 993-995, which are used for the SSL-secured IMAP, IRC, and POP3 variants

You can also allow exit traffic to IPv6 addresses, assuming your server has dual-stack connectivity:

```bash
IPv6Exit 1
```

### Einrichten einer `obfs4`-Brücke

Direct connections to Tor are blocked in many parts of the world, including China, Iran, Russia, and Turkmenistan. In those countries, unlisted bridge relays are used by Tor clients.

Tor arbeitet mit einem System von [steckbaren Transporten](https://support.torproject.org/glossary/pluggable-transports/), die es ermöglichen, Tor-Verkehr als andere Protokolle zu maskieren, beispielsweise als nicht identifizierbarer Dummy-Verkehr (obfs4), WebRTC (snowflake) oder HTTPS-Verbindungen zu Microsoft-Diensten (meek).

Due to its versatility, obfs4 is the most popular pluggable transport.

To set up an obfs4 bridge, as obfs4 is not in the EPEL repos, we will need to compile it from scratch. Let us first install the necessary packages:

```bash
dnf install git golang policycoreutils-python-utils
```

Next, we will download and extract the obfs4 source code:

```bash
wget https://gitlab.com/yawning/obfs4/-/archive/obfs4proxy-0.0.14/obfs4-obfs4proxy-0.0.14.tar.bz2
tar jxvf obfs4-obfs4proxy-0.0.14.tar.bz2
cd obfs4-obfs4proxy-0.0.14/obfs4proxy/
```

You can also get obfs4 directly from `git clone`, but that depends on a newer version of Go than what exists in AppStream so we will not use that.

Then, we will compile and install obfs4:

```bash
go build
cp -a obfs4proxy /usr/local/bin/
```

Once obfs4 is installed, we will append the following to our `torrc`:

```bash
ServerTransportPlugin obfs4 exec /usr/local/bin/obfs4proxy
ServerTransportListenAddr obfs4 0.0.0.0:12345
ExtORPort auto
```

Diese Werte bedeuten Folgendes:

- We are running an obfs4 pluggable transport located at `/usr/local/bin/obfs4proxy` on our `ServerTransportPlugin` line
- `ServerTransportListenAddr` makes our pluggable transport listen on port 12345
- Die `ExtORPort`-Leitung lauscht auf einem zufällig ausgewählten Port auf Verbindungen zwischen Tor und dem `pluggable transport`. Normally, this line should not be changed

Wenn Sie auf einem anderen TCP-Port lauschen möchten, ersetzen Sie `12345` durch den gewünschten TCP-Port.

Wir werden den gewählten TCP-Port `12345` (oder den von Ihnen gewählten Port) auch in SELinux und `firewalld` zulassen:

```bash
semanage port -a -t tor_port_t -p tcp 12345
firewall-cmd --zone=public --add-port=12345/tcp
firewall-cmd --runtime-to-permanent
```

## Betrieb mehrerer Relais

Wie bereits erwähnt, können Sie bis zu 8 Tor-Relays pro öffentlicher IP-Adresse einrichten. Wenn wir beispielsweise 5 öffentliche IP-Adressen haben, können wir maximal 40 Relays auf unserem Server einrichten.

Sie benötigen jedoch für jedes ausgeführte Relais eine benutzerdefinierte Systemd-Unit-Datei.

Fügen Sie nun eine sekundäre Systemd-Unit-Datei unter `/usr/lib/systemd/system/torX` hinzu:

```bash
[Unit]
Description=Anonymizing overlay network for TCP
After=syslog.target network.target nss-lookup.target
PartOf=tor-master.service
ReloadPropagatedFrom=tor-master.service

[Service]
Type=notify
NotifyAccess=all
ExecStartPre=/usr/bin/tor --runasdaemon 0 -f /etc/tor/torrcX --DataDirectory /var/lib/tor/X --DataDirectoryGroupReadable 1 --User toranon --verify-config
ExecStart=/usr/bin/tor --runasdaemon 0 -f /etc/tor/torrcX --DataDirectory /var/lib/tor/X --DataDirectoryGroupReadable 1 --User toranon
ExecReload=/bin/kill -HUP ${MAINPID}
KillSignal=SIGINT
TimeoutSec=30
Restart=on-failure
RestartSec=1
WatchdogSec=1m
LimitNOFILE=32768

# Hardening
PrivateTmp=yes
DeviceAllow=/dev/null rw
DeviceAllow=/dev/urandom r
ProtectHome=yes
ProtectSystem=full
ReadOnlyDirectories=/run
ReadOnlyDirectories=/var
ReadWriteDirectories=/run/tor
ReadWriteDirectories=/var/lib/tor
ReadWriteDirectories=/var/log/tor
CapabilityBoundingSet=CAP_SETUID CAP_SETGID CAP_NET_BIND_SERVICE CAP_DAC_READ_SEARCH
PermissionsStartOnly=yes

[Install]
WantedBy = multi-user.target
```

Ersetzen Sie das Suffix `X` nach `tor`/`torrc` durch den gewünschten Namen. Der Autor nummeriert es der Einfachheit halber gerne, es kann aber alles Mögliche sein.

Anschließend fügen Sie die `torrc`-Datei der Instanz in `/etc/tor/torrcX` hinzu. Ensure each instance has a separate port and/or IP address.

We will also allow our chosen TCP port `12345` (or the port in `torrcX`) in SELinux and `firewalld`:

```bash
semanage port -a -t tor_port_t -p tcp 12345
firewall-cmd --zone=public --add-port=12345/tcp
firewall-cmd --runtime-to-permanent
```

After that, enable the `torX` systemd unit:

```bash
systemctl enable --now torX
```

Repeat these steps for each relay you want to run.

## Zusammenfassung

Unlike a conventional VPN service, Tor takes advantage of volunteer-run relays to ensure privacy and anonymity, which you just set up.

Der Betrieb eines Tor-Relays erfordert zwar ein zuverlässiges System und für die Ausgänge einen unterstützenden Internetdienstanbieter, aber das Hinzufügen weiterer Relays verbessert die Privatsphäre und macht Tor schneller mit weniger potenziellen Fehlerquellen.
