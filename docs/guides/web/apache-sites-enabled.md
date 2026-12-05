---
title: Apache multiple site
author: Steven Spencer
contributors: Ezequiel Bruni, Ganna Zhyrnova
tested_with: 8.5, 8.6, 9.0
tags:
  - web
  - apache
  - multiple site
---

!!! info "Updated for newer versions of Rocky"

    A recent forum post from a user attempting to use this procedure for a multiple site setup, had the author thinking about needed changes to the procedure. To be clear, the argument that `sites-available` and `sites-enabled` is not the Rocky way of configuring a web environment is technically true. That said, this procedure still works very well, and like other non-Rocky specific procedures, actually may be preferable to the Rocky or Red Hat methods. Ease of changes in an emergency is one of those benefits. Still, the author wrote this procedure clear back in 2021. Many things have changed since then. This update attempts to move the procedure into 2027, while maintaining the essential elements.

## What you need

* A server running Rocky Linux

* Knowledge of the command-line and text editors. This example uses `vi`, but feel free to use your favorite editor.

!!! tip

    If you would like to learn about the `vi` text editor, [here is a tutorial](https://www.tutorialspoint.com/unix/unix-vi-editor.htm).

* Basic knowledge of installing and running web services

* The ability to `sudo` to elevate privileges.

## Introduction

Rocky Linux has many ways for you to set up a website. This is just one method, using Apache on a single server. The design of this method is for multiple servers on one piece of hardware, but it can also act as a base configuration for a single site server.

Historical fact: This server setup appears to have started with Debian-based systems, but it is perfectly adaptable to any Linux operating system running Apache.

For those looking for a similar setup for Nginx, [examine this guide](nginx-multisite.md).

## Install Apache

You will need other packages for your website, such as PHP, a database, or other packages. Installing PHP along with `httpd` will get you the most recent version from the Rocky Linux repositories.

Just remember that you may need modules, such as `php-bcmath` or `php-mysqlnd`. Your web application specifications will dictate what you need. You can install these when needed. For now, you will install `httpd` and PHP:

From the command-line run:

```bash
sudo dnf install httpd php
```

## Add extra directories

This method uses a couple of additional directories, which do not currently exist on the system. You need to add two directories in `/etc/httpd/` called `sites-available` and `sites-enabled`.

From the command-line enter:

```bash
sudo mkdir -p /etc/httpd/sites-available /etc/httpd/sites-enabled
```

This creates the directories you need.

You also need a directory where our sites are going to be. This can be anywhere, but a good way to keep things organized is to create a "sub-domains" directory. Put this in /var/www: `mkdir /var/www/sub-domains/` to decrease complexity.

## Configuration

In recent versions of `httpd`, the main configuration normally stays unchanged with the defaults `httpd` provides. Some exceptions exist, but for bigger changes outside of the main configuration file, `httpd` provides a directory that is automatically read when the service starts: `/etc/httpd/conf.d/` To set up your site configurations to load using this directory, create a file called `01_sites-enabled.conf`. The "01" here ensures that this configuration file loads first. From the `/etc/httpd/conf.d/README`:

```text
This directory holds configuration files for the Apache HTTP Server;
any files in this directory which have the ".conf" extension will be
processed as httpd configuration files.  The directory is used in
addition to the directory /etc/httpd/conf.modules.d/, which contains
configuration files necessary to load modules.

Files are processed in sorted order.  See httpd.conf(5) for more
information.
```

Create the configuration file with:

```bash
sudo vi /etc/httpd/conf.d/01_sites-enabled.conf
```

Then add a single line to the file that ensures the loading of your `sites-enabled` configuration files:

```bash
Inculde /etc/httpd/sites-enabled
```

Your actual configuration files will be in `/etc/httpd/sites-available` and you will symbolically link them in `/etc/httpd/sites-enabled`.

### The reason for doing this

Say you have 10 websites all running on the same server on different IP addresses. Say that site B has some major updates, and you have to make changes to the configuration for that site. Say also that something goes wrong with the changes made, and when you restart `httpd` to read in the changes, `httpd` does not start. Not only will the site you were working on not start, but neither will the rest of them. With this method, you can remove the symbolic link for the site that caused the problem, and restart `httpd`. It will start working again, and you are able fix the broken site's configuration in relative peace.

It takes the pressure off, knowing the telephone will not ring with some upset customer or employer because a service is off-line.

### The site configuration

The other benefit of this method is that it allows you to fully specify everything outside the default `httpd.conf` file. The default `httpd.conf` file loads the defaults, and your site configurations do everything else. Great, right? Plus again, it makes troubleshooting a broken site configuration less complex.

!!! warning

    Modern websites will always need SSL/TLS certificates for security. You can use Cerbot (Let's Encrypt) or a purchased SSL/TLS certificate. Use port 80 (`http`) only for testing.

Say you have a website that loads a wiki. You will need a configuration file. For now, use port 80 (`http`) for testing.

You first need to create this configuration file in `sites-available`:

```bash
sudo vi /etc/httpd/sites-available/com.wiki.www
```

The configuration file content will look something like this. This is an example only:

```apache
<VirtualHost *:80>
        ServerName your-server-hostname
        ServerAdmin username@rockylinux.org
        DocumentRoot /var/www/sub-domains/your-server-hostname/html
        DirectoryIndex index.php index.htm index.html
        Alias /icons/ /var/www/icons/
        # ScriptAlias /cgi-bin/ /var/www/sub-domains/your-server-hostname/cgi-bin/

    CustomLog "/var/log/httpd/your-server-hostname-access_log" combined
    ErrorLog  "/var/log/httpd/your-server-hostname-error_log"

        <Directory /var/www/sub-domains/your-server-hostname/html>
                Options -ExecCGI -Indexes
                AllowOverride None

                Order deny,allow
                Deny from all
                Allow from all

                Satisfy all
        </Directory>
</VirtualHost>
```

You need to write (save) it with ++shift+colon+"w"+"q"++.

In the example, loading the wiki site happens from the `html` subdirectory of *your-server-hostname*, which means that the path you created in `/var/www` (above) will need some additional directories to satisfy this:

```bash
sudo mkdir -p /var/www/sub-domains/your-server-hostname/html
```

For our example wiki configuration, the `your-server-hostname` would be `com.wiki.www`

This will create the entire path with a single command. Next you want to install your files to this directory that will actually run the website. This might be something you made yourself, or an installable web application (in this case a wiki) that you downloaded.

Copy your files to the path you created:

```bash
sudo cp -Rf wiki_source/* /var/www/sub-domains/your-server-hostname/html/
```

## Configuration `https` using an SSL/TLS certificate

As stated earlier, every web server created these days *should* be running with SSL/TLS (the secure socket layer).

This process starts by generating a private key and CSR (certificate signing request) and submitting the CSR to the certificate authority to buy the SSL/TLS certificate. The process of generating these keys is somewhat extensive.

If you are not familiar with SSL/TLS key generation examine: [Generating SSL Keys](../security/ssl_keys_https.md)

You can also use this alternate process, using an [SSL certificate from Let's Encrypt](../security/generating_ssl_keys_lets_encrypt.md)

### Placement of the SSL/TLS keys and certificates

Since you have your keys and certificate files, you need to place them logically in your filesystem on the web server. As you have seen with the example configuration file, you are placing your web files in `/var/www/sub-domains/your-server-hostname/html`.

You want to place your certificate and key files with the domain, but outside of the document root, which in this case is the `html` directory.

You never want to risk exposing your certificates and keys to the web. That would be bad!

Instead, you will create a directory structure for our SSL/TLS files, outside the document root:

```bash
sudo mkdir -p /var/www/sub-domains/your-server-hostname/ssl/{ssl.key,ssl.crt,ssl.csr}`
```

If you are new to the "tree" syntax for making directories, what the above says is:

Make a directory called `ssl` and make three directories inside called `ssl.key`, `ssl.crt`, and `ssl.csr`.

Just a note ahead of time: Storing the certificate signing request (CSR) file in the tree is not necessary, but it simplifies some things. If you ever need to reissue the certificate from a different provider, having a stored copy of the CSR is a good idea. The question becomes where can you store it so that you will remember, and storing it within the tree of your website is logical.

If the name of your `key`, `csr`, and `crt` (certificate) files are the name of your site, and if you have them currently in the `/root` directory, you will copy them up to their locations with:

```bash
sudo cp /root/com.wiki.www.key /var/www/sub-domains/your-server-hostname/ssl/ssl.key/
sudo cp /root/com.wiki.www.csr /var/www/sub-domains/your-server-hostname/ssl/ssl.csr/
sudo cp /root/com.wiki.www.crt /var/www/sub-domains/your-server-hostname/ssl/ssl.crt/
```

### The site configuration - `https`

Once you have generated your keys and purchased the SSL/TLS certificate, you can move forward with the website configuration using your keys.

For starters, break down the beginning of the configuration file. For instance, even though you still want to listen on port 80 (standard `http` port) for incoming requests, you do not want any of those requests to actually go to port 80.

You want them to go to port 443 (or "`http` secure", better known as SSL/TLS or `https`). Our port 80 configuration section will be minimal:

```apache
<VirtualHost *:80>
        ServerName your-server-hostname
        ServerAdmin username@rockylinux.org
        Redirect / https://your-server-hostname/
</VirtualHost>
```

What this says is to send any regular web request to the `https` configuration instead. The apache "Redirect" option shown is temporary. When testing is complete and you can see that the site is running as expected, you can change this to "Redirect permanent."

A permanent redirect will teach the search engines, and soon any traffic to your site that comes from search engines will go only to port 443 (`https`) without hitting port 80 (`http`) first.

Next, you need to define the `https` part of the configuration file:

!!! info

    As of Apache 2.4.8, the `SSLCertificateChainFile` directive is deprecated. The extension of the `SSLCertificateFile` directive includes the CA certificate of a the provider.

```apache
<VirtualHost *:80>
        ServerName your-server-hostname
        ServerAdmin username@rockylinux.org
        Redirect / https://your-server-hostname/
</VirtualHost>
<VirtualHost *:443>
        ServerName your-server-hostname
        ServerAdmin username@rockylinux.org
        DocumentRoot /var/www/sub-domains/your-server-hostname/html
        DirectoryIndex index.php index.htm index.html
        Alias /icons/ /var/www/icons/
        # ScriptAlias /cgi-bin/ /var/www/sub-domains/your-server-hostname/cgi-bin/

    CustomLog "/var/log/`http`d/your-server-hostname-access_log" combined
    ErrorLog  "/var/log/`http`d/your-server-hostname-error_log"

        SSLEngine on
        SSLProtocol all -SSLv2 -SSLv3 -TLSv1
        SSLHonorCipherOrder on
        SSLCipherSuite EECDH+ECDSA+AESGCM:EECDH+aRSA+AESGCM:EECDH+ECDSA+SHA384:EECDH+ECDSA+SHA256:EECDH+aRSA+SHA384
:EECDH+aRSA+SHA256:EECDH+aRSA+RC4:EECDH:EDH+aRSA:RC4:!aNULL:!eNULL:!LOW:!3DES:!MD5:!EXP:!PSK:!SRP:!DSS

        SSLCertificateFile /var/www/sub-domains/your-server-hostname/ssl/ssl.crt/com.wiki.www.crt
        SSLCertificateKeyFile /var/www/sub-domains/your-server-hostname/ssl/ssl.key/com.wiki.www.key

        <Directory /var/www/sub-domains/your-server-hostname/html>
                Options -ExecCGI -Indexes
                AllowOverride None

                Order deny,allow
                Deny from all
                Allow from all

                Satisfy all
        </Directory>
</VirtualHost>
```

!!! warning "A note on cipher suites"

    This document was originally written for Rocky Linux 8. A **great deal** has changed since then. For one thing, you might want to leave out the `SSLHonorCipherOrder on` and `SSLCipherSuite` lines completely and let the server's default configuration pick that up. If you maintain an updated server (in other words, you run `dnf upgrade` routinely), then this should handle the security and update of the cipher suites without separate configuration manipulation. In this way, you will avoid using deprecated or dangerous cipher suites in your configuration. If for some reason you **need** to manipulate these in your configuration, research your entries carefully.

So, breaking down this configuration further, after the normal portions of the configuration and down to the SSL/TLS section:

* `SSLEngine on` - says to use SSL/TLS
* `SSLProtocol all -SSLv2 -SSLv3 -TLSv1` - says to use all available protocols, except those with vulnerabilities. You should research periodically the protocols currently acceptable for use.
* If used, `SSLHonorCipherOrder on` - this deals with the next line regarding the cipher suites (if used, `SSLCipherSuite`), and says to deal with them in the order shown. This is another area where reviewing the cipher suites should occur periodically, or removing these lines in favor of allowing the `httpd` default configuration to take care of these for you.
* `SSLCertificateFile` - is exactly what it says: the newly purchased and applied certificate file and its location, including the Certificate Authority file (CA) from the provider.
* `SSLCertificateKeyFile` - the key you generated when creating your certificate signing request.

Take everything live and if no errors exist when starting the web service, and if going to your website reveals `https` without errors, you are ready to go.

## Take it live

Remember that your custom `/etc/httpd/conf.d/01_sites-enabled.conf` file is including `/etc/httpd/sites-enabled` in the file. When `httpd` restarts, it will load whatever configuration files are in that `sites-enabled` directory. But all of your configuration files are in `sites-available`.

That is by design, so that you can remove things when or if `httpd` fails to restart. To enable your configuration file, you need to create a symbolic link to that file in `sites-enabled` and start or restart the web service. To do this, you use this command:

```bash
sudo ln -s /etc/httpd/sites-available/your-server-hostname /etc/httpd/sites-enabled/
```

This will create the link to the configuration file in *sites-enabled*.

Now just start `httpd` with `sudo systemctl start httpd`. Or restart it if it is already running: `sudo systemctl restart httpd`, and assuming the web service restarts, you can now go and do some testing on your site.

## Conclusion

While this particular philosophy is not how Rocky or Red Hat Linux normally configures websites, it is still a viable solution that works well and provides a high degree of protection against `httpd` server service failures due to configuration changes.
