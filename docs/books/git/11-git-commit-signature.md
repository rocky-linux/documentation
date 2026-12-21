---
title: Verifying the signature of the Git commit
author: tianci li
contributors: Steven Spencer, Serge Croisé, Ganna Zhyrnova 
update: 2026-12-04
---

## Overview

As described in the "[Git initial configuration](./02-git-initial-configuration.md)", you can use the following git config options to specify the configuration scope:

- `--system` -Writes settings to the system-wide configuration file. These settings apply to all users on the system. The file location depends on the operating system:
    - **Windows**: `etc/gitconfig` in the Git installation directory.
    - **GNU/Linux**: Typically `/etc/gitconfig` if you install Git from a distribution repository.
- `--global` - writes settings to the global configuration file. These settings apply only to the current user. By default, Git stores them in the **.gitconfig** file in the user's home directory (`~/.gitconfig`).
- `--local` - Writes settings to the repository-specific configuration file (`.git/config`). These settings apply only to the current repository. Git uses this scope by default when you write configuration settings.

Git reads configuration files in the following order:

1. System configuration file (`--system`)
2. Global configuration file (`--global`)
3. Local configuration file (`--local`)

If multiple configuration files define the same setting, Git uses the last value it reads for single-valued settings.

During the initial Git configuration, the author configured only two settings: the username and email address.

```text
PS > git config --global user.name "xxxx"

PS > git config --global user.email "xxxx@outlook.com"
```

Git uses the name and email address you configure to identify the author of a commit. However, anyone can configure Git to use another person's name and email address.

To help prevent impersonation, Git supports commit signing and signature verification. This feature uses asymmetric cryptography to verify a commit's authenticity and integrity.

When GitHub successfully verifies your commit signature, it displays a green **Verified** badge next to the commit.

## Symmetric encryption and asymmetric encryption

### Symmetric encryption

Key terms:

- **Plaintext** - Original, unencrypted data, such as text, images, or files.
- **Ciphertext** - Encrypted data that requires the correct decryption key to restore the original plaintext.
- **Key** - A parameter that a cryptographic algorithm uses to encrypt or decrypt data. Cryptographic keys fall into two main categories: **symmetric keys** and **asymmetric keys**.

Symmetric encryption uses the same secret key for both encryption and decryption. The sender uses the key to encrypt the data, and the recipient uses the same key to decrypt it.

- **Encryption process** - Plaintext + encryption algorithm + symmetric key → ciphertext.
- **Decryption process** - Ciphertext + decryption algorithm + symmetric key → plaintext.

The following diagram illustrates how symmetric encryption works:

```mermaid
flowchart LR

subgraph "Sender: Jack user"
A1([Original document])
A2([Encrypt document])
A1 --> |Encryption: using a symmetric key|A2
end

subgraph "Receiver: Bob user"
B1([Encrypt document])
B2([Original document])
B1 --> |Decrypt: using a symmetric key|B2
end
```

!!! tip "Terminology"

    Some technical documents use the terms *secret key* or *shared key* to refer to a symmetric key.

### Asymmetric encryption

Key terms:

- **Asymmetric key pair** - A pair of mathematically related keys consisting of a public key and a private key.
- **Public key** - A key that you can share freely with others.
- **Private Key** - A key that you must keep confidential.

Asymmetric encryption has the following characteristics:

- Key pairing – The public and private keys form a mathematically related pair.
- Key distribution – You can share your public key with others, but you must keep your private key confidential.
- Encryption – The sender uses the recipient's public key to encrypt the data.
- Decryption – The recipient uses the corresponding private key to decrypt the data.

Asymmetric encryption and decryption work as follows:

- **Encryption process** - Plaintext + encryption algorithm + public key → ciphertext.
- **Decryption process** - Ciphertext + decryption algorithm + private key → plaintext.

The following diagram illustrates how asymmetric encryption works:

```mermaid
flowchart LR

subgraph "Sender: Jack user"
A1([Original document])
A2([Encrypt document])
A1 --> |Encryption: Using Bob's public key|A2
end

subgraph "Receiver: Bob user"
B1([Encrypt document])
B2([Original document])
B1 --> |Decrypt: Using Bob's private key|B2
end
```

## Configure GPG commit signing on Windows

This section explains how to configure GPG to sign Git commits on Windows using Git Bash.

**Step 1: Verify your email address on GitHub**

Make sure you have verified the email address associated with your GitHub account. Use the same email address for your Git committer identity and GPG key.

**Step 2: Check your GPG version**

Git for Windows typically includes GPG. Open Git Bash and run the following command to check your GPG version:

```text
Bash > gpg --version
gpg (GnuPG) 2.4.9
libgcrypt 1.12.4-unknown
Copyright (C) 2025 g10 Code GmbH
License GNU GPL-3.0-or-later <https://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.

Home: /c/Users/litia/.gnupg
Supported algorithms:
Pubkey: RSA, ELG, DSA, ECDH, ECDSA, EDDSA
Cipher: IDEA, 3DES, CAST5, BLOWFISH, AES, AES192, AES256, TWOFISH,
        CAMELLIA128, CAMELLIA192, CAMELLIA256
Hash: SHA1, RIPEMD160, SHA256, SHA384, SHA512, SHA224
Compression: Uncompressed, ZIP, ZLIB, BZIP2
```

If Git Bash cannot find the gpg command, download and install GnuPG.

GitHub supports the following GPG key algorithms:

- RSA
- ElGamal
- DSA
- ECDH
- ECDSA
- EdDSA

**Step 3: Check existing GPG key pairs**

Before you generate a new GPG key pair, run the following command to check for existing key pairs. If GPG finds one or more key pairs, it displays output similar to the following:

```text
Bash > gpg --list-secret-keys --keyid-format=long
/c/Users/litia/.gnupg/pubring.kbx
---------------------------------
sec   rsa4096/4D6FE61DACDB01E6 2023-11-02 [SC] [expires: 2025-11-02]
    7D87FC5C3FC33F78EA1058E14D6FE61DACDB01E6
uid                 [ultimate] xxxx <xxxxx@outlook.com>
```

The following table describes the command output.

- "/c/Users/litia/.gnupg/pubring.kbx" - Path to the public keyring file.
- "sec" - Primary secret key.
- "rsa4096" - RSA algorithm with a key length of 4,096 bits.
- "4D6FE61DACDB01E6" - Long-form key ID.
- "2023-11-02" - Key creation date.
- "[SC]" - Key capabilities. S indicates signing, and C indicates certification.
- "expires: 2025-11-02" - Key expiration date.
- "7D87FC5C3FC33F78EA1058E14D6FE61DACDB01E6" - Full key fingerprint.
- "ssb" - Secret subkey, if present

If you do not have a valid GPG key pair suitable for signing commits, proceed to Step 4.

If you want to use an existing valid GPG key pair, run the following command to export your public key in ASCII-armored format. Replace 4D6FE61DACDB01E6 with your key ID.

```text
Bash > gpg --armor --export 4D6FE61DACDB01E6
```

Copy the entire output, including the -----BEGIN PGP PUBLIC KEY BLOCK----- and -----END PGP PUBLIC KEY BLOCK----- lines.

Next, proceed to "Step 5".

**Step 4: Generate a new GPG key pair**

To generate a new GPG key pair, run the following command:

```text
Bash > gpg --full-generate-key
```

After you run the command, GPG prompts you to provide the following information:
- Key algorithm
- Key length (in bits)
- Key expiration date
- Real name
- Email address
- Comment (optional)
- Passphrase to protect your private key.

```text
Please select what kind of key you want:
  (1) RSA and RSA (default) 
  (2) DSA and Elgamal       
  (3) DSA (sign only)       
  (4) RSA (sign only)       
 (14) Existing key from card
Your selection? 1
RSA keys may be between 1024 and 4096 bits long.
What keysize do you want? (3072) 4096
Requested keysize is 4096 bits
Please specify how long the key should be valid.
        0 = key does not expire
     <n>  = key expires in n days
     <n>w = key expires in n weeks
     <n>m = key expires in n months
     <n>y = key expires in n years
Key is valid for? (0) 30
Key expires at 2023-06-28 13:52:13    
Is this correct? (y/N) y

GnuPG needs to construct a user ID to identify your key.

Real name: xxxx
Email address: xxx@outlook.com
Comment: 
You selected this USER-ID:
   "xxxx <xxx@outlook.com>"

Change (N)ame, (C)omment, (E)mail or (O)kay/(Q)uit? o
We need to generate a lot of random bytes. It is a good idea to perform
some other action (type on the keyboard, move the mouse, utilize the
disks) during the prime generation; this gives the random number
generator a better chance to gain enough entropy.
We need to generate a lot of random bytes. It is a good idea to perform
some other action (type on the keyboard, move the mouse, utilize the
disks) during the prime generation; this gives the random number
generator a better chance to gain enough entropy.
gpg: key 6F8508D561C608EC marked as ultimately trusted
gpg: directory '/c/Users/litia/.gnupg/openpgp-revocs.d' created
gpg: revocation certificate stored as '/c/Users/litia/.gnupg/openpgp-revocs.d/D1EDFAA78BB6FD04B701AC056F8508D561C608EC.rev'
public and secret key created and signed.

pub   rsa4096 2023-05-29 [SC] [expires: 2023-06-28]
     D1EDFAA78BB6FD04B701AC056F8508D561C608EC
uid                      xxxx <xxx@outlook.com>
sub   rsa4096 2023-05-29 [E] [expires: 2023-06-28]
```

Query GPG key pair information:

```text
Bash > gpg --list-secret-keys --keyid-format=long
/c/Users/litia/.gnupg/pubring.kbx
---------------------------------
sec   rsa4096/6F8508D561C608EC 2023-05-29 [SC] [expires: 2023-06-28]   
     D1EDFAA78BB6FD04B701AC056F8508D561C608EC
uid                 [ultimate] tianci li <xxx@outlook.com>
ssb   rsa4096/BF049206D8276597 2023-05-29 [E] [expires: 2023-06-28] 
```

Export the GPG key pair in ASCII format:

```text
Bash > gpg --armor --export 6F8508D561C608EC
-----BEGIN PGP PUBLIC KEY BLOCK-----

mQINBGR0PgoBEADiZIndSmpHG50kanb70p9eTooT65fg9jygAQPdOqV/aznCJS0M
YkQpwxY80PqUEnWdUNMbw9QWC3HdlAyzc1I3FTA3zbxIEEHNQfqkXH9mka6SnL2s
...
FXJJqMFnizpORqh9yAyNPn5cKMDdLeTQlaqCCrjov9T7v8XQabPuHNPuaozOJjTx
t5w1J0cp858drosOrP7U3gjXIs3xcpA1PvCGOgoSjz0F1iuzgRr15CmXoyNkChcd
aHhb+aLATiyegnF3gca4ww==
=B39W
-----END PGP PUBLIC KEY BLOCK-----
```

Paste the output of this command into GitHub.

**Step 5: Add your GPG public key to your GitHub account**

1. In the upper-right corner of any GitHub page, click your profile picture.
2. Select Settings.
3. In the Access section of the sidebar, select SSH and GPG keys.
4. Click New GPG key.
5. In the Title field, enter a descriptive name for your GPG key.
6. In the Key field, paste your ASCII-armored GPG public key.
7. Click Add GPG key.
8. If GitHub prompts you to authenticate, confirm your identity.

**Step 6: Configure Git to sign commits with GPG**

To configure Git to use your GPG signing key, run the following command. Replace 6F8508D561C608EC with your GPG key ID.

```text
Bash > git config --global user.signingkey 6F8508D561C608EC
```

To enable automatic signing for all new commits across your repositories, run the following command:

```text
Bash > git config --global commit.gpgsign true
```

**Step 7: Verify your commit signature**

1. Create a commit using git commit.
2. If GPG prompts you for a passphrase, enter your GPG key passphrase.
3. Push your commit to GitHub using git push.
4. Open your repository on GitHub and navigate to the commit history.
5. Locate your commit and check its verification status.
   
If GitHub successfully verifies your commit signature, it displays a Verified badge next to the commit.

## Q & A

**Q: What should I do if my GPG key expires?**

You can use the `gpg --edit-key` command to extend the expiration date of an existing GPG key.

1. Run the following command. Replace `<GPG-key-ID>` with your GPG key ID.
   
```text
Bash > gpg --edit-key <GPG-key-ID>
```

2. At the GPG prompt, enter the following command:

```text
gpg > expire
```

3. Follow the prompts to specify and confirm the new expiration date.
4. Save your changes.

```text
gpg > save
```

**Q: How can I delete an existing GPG key pair?**

To delete a GPG key pair from your local computer, delete the private key first, followed by the public key.

!!! warning "Potential data loss"
    Before you delete your private key, make sure you have a secure backup if you still need to decrypt previously encrypted data.

1. Delete the private key.

```text
Bash > gpg --delete-secret-keys <GPG-key-ID>
```

2. Delete the public key.

```text
Bash > gpg --delete-key <GPG-key-ID>
```
3. Verify that GPG no longer lists the deleted keys.

```text
gpg --list-keys
gpg --list-secret-keys
```
If neither command lists the specified key, you have successfully deleted the key pair.

## How GPG works

GPG stands for GNU Privacy Guard. It is a free, open-source implementation of the [OpenPGP](https://www.openpgp.org/) standard and an alternative to Pretty Good Privacy (PGP), originally developed by Phil Zimmermann.

GPG uses a hybrid encryption system that combines symmetric and asymmetric encryption. It also uses cryptographic hash functions to verify data integrity and support digital signatures.

Each component serves a specific purpose:
- **Asymmetric encryption** – Protects the symmetric session key using the recipient's public key.
- **Symmetric encryption** – Encrypts and decrypts the actual data efficiently using a shared session key.
- **Cryptographic hash** functions – Generate a fixed-length representation of the data that helps detect changes during signature verification.
- **Digital signatures** – Allow recipients to verify the authenticity and integrity of signed data.
- 
When you sign a Git commit, GPG uses your private key to generate a digital signature. GitHub uses your public key to verify the signature.
