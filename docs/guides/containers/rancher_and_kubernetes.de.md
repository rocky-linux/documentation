---
title: Working with Rancher and Kubernetes
author: Antoine Le Morvan
contributors: Steven Spencer, Ganna Zhyrnova
update: 2024-02-22
tested_with: 9.3
tags:
  - rancher
  - kubernetes
  - Container
  - docker
---

# Working with Rancher and Kubernetes

**Kubernetes** (**K8s**) is an open-source container orchestration system for managing the deployment and management of containerized applications.

K8s has made a name for itself on the market, so there is no need to introduce it anymore.

Cloud providers have made it easy to deploy managed Kubernetes platforms, but what about setting up and managing an on-premise cluster?

How easy is it to manage multiple clusters, whether on-premise or multi-cloud?

The answer to the last two questions is No. Setting up an on-premise cluster is difficult, and managing a multi-cloud cluster can be a real headache.

That is where the subject of this guide comes in: **Rancher**! Rancher ist ebenfalls ein Open-Source-System, das die Installation und Orchestrierung mehrerer Multi-Cloud- oder On-Premise-Cluster ermöglicht und interessante Features wie einen Anwendungskatalog und eine praktische Weboberfläche zur Visualisierung von Ressourcen bietet.

Mit Rancher können Sie von Cloud-Anbietern verwaltete Kubernetes-Cluster bereitstellen, bestehende Kubernetes-Cluster importieren oder K3s- (kurz gesagt, eine abgespeckte Version von K8s) oder K8s-Cluster bereitstellen.

This guide will help you discover Rancher, install and start it, and then create an on-premise Kubernetes cluster deployed on Rocky Linux servers.

## Rancher-Bereitstellung

Installing Rancher is quite trivial if you have Docker installed on your server.

You can find the Docker installation [here in gemstones](https://docs.rockylinux.org/gemstones/containers/docker/).

To run on a Rocky 9, Rancher will also require loading modules/
/run//run/

One way of ensuring the loading of necessary modules during system startup is to create a `/etc/modules-load.d/rancher.conf` file with the following contents:

```text
ip_tables
ip_conntrack
iptable_filter
ipt_state
```

And the easiest way to apply that changes is to reboot the server: `sudo reboot`.

Once rebooted, you can ensure proper loading of the modules thanks to the `lsmod | grep <module_name>` command.

We now have a system ready to receive the Rancher container:

```bash
docker pull rancher/rancher:latest
docker run -d --name=rancher --privileged --restart=unless-stopped -p 80:80 -p 443:443 rancher/rancher:latest
```

!!! note "Anmerkung"

    Wenn Sie neugierig sind, schauen Sie sich die Protokolle des neuen Containers an. Sie werden sehen, dass gerade ein K3s-Cluster (mit einem einzelnen Knoten) erstellt wurde! So funktioniert Rancher in seiner Standalone-Version.
    
    ![k3s local cluster](img/rancher_k3s_local_cluster.png)

As Rancher listens on port 443, open your firewall to allow access from the outside:

```bash
firewall-cmd --permanent --zone=public --add-service=https
firewall-cmd --zone=public --add-service=https
```

If you go to the newly deployed Rancher web interface, a message will inform you how to retrieve the admin administrator password in your container logs.

To do this, launch the following command:

```bash
docker logs rancher  2>&1 | grep "Bootstrap Password:"
```

You are ready to connect to the Rancher's webUI.

![rancher](img/rancher_login.png)

!!! note "Anmerkung"

    Diese Lösung ist keineswegs produktionsreif. Sie müssen sicherstellen, dass das System hochverfügbar ist, aber es ist ein guter Anfang. Erwägen Sie die Bereitstellung von Rancher auf einem bestehenden Kubernetes-Cluster für optimale Hochverfügbarkeit.

## Kubernetes auf Rocky Linux 9 Servers

Rancher offers its docker-based version of Kubernetes: RKE (Rancher Kubernetes Engine).

All you need is several Rocky Linux servers and the [Docker engine](https://docs.rockylinux.org/gemstones/containers/docker/) installed on them.

Do not forget that one of the requirements of Kubernetes is to have an odd number of master nodes (1 or 3, for example). For our tests, start with 3 master nodes and 2 additional nodes with only the worker role.

Once Docker is installed on the servers, stop `firewalld` and run `nftables` on each servers:

```bash
systemctl stop firewalld
systemctl disable firewalld
systemctl start nftables
systemctl enable nftables
```

We are ready for our cluster creation.

### Cluster-Erstellung

In the cluster management area, create a new cluster:

![create cluster](img/rancher_cluster_create.png)

Sie können wahlweise einen Cluster bei einem gehosteten Kubernetes-Anbieter erstellen, neue Knoten bereitstellen und einen Cluster mit RKE2/K3s erstellen oder, in unserem Fall, vorhandene Knoten verwenden und einen Cluster mit RKE2/K3s erstellen.

Wählen Sie die letzte Option.

Enter a cluster name and description.

Take your time to discover the various options available before launching cluster creation.

![cluster creation](img/rancher_create_custom_cluster.png)

Once the cluster has been created, go to the Registration tab to add our servers:

![registring hosts](img/rancher_hosts_registration.png)

First, select the various roles of the node you are adding and copy the necessary command line. If your cluster uses a self-signed certificate, check the appropriate box.

Go to the node you wish to add to the configuration and paste the command you copied earlier.

Nach wenigen Minuten wird der Server dem Cluster hinzugefügt, und wenn es sich um den ersten Server handelt und er alle Rollen besitzt, wird der Cluster in der Weboberfläche verfügbar sein.

Once you have added the 5 servers, you should get a result similar to this one:

![clusters hosts](img/rancher_cluster_ready.png)

## Zusammenfassung

Herzlichen Glückwunsch! You have installed your first Kubernetes cluster in just a few minutes/hours, thanks to Rancher's features.

If you are new to Kubernetes, you can already be proud of yourself: you are on the right track. You now have everything you need to continue your discovery of Kubernetes.
