---
title: Початкове налаштування Git
author: tianci li
contributors: Steven Spencer, Ganna Zhyrnova, Serge
update: 2026-11-26
---

## Огляд

Після встановлення Git в операційній системі користувачам необхідно виконати базове налаштування, щоб мати змогу правильно ним користуватися. Вам потрібно виконати ці базові налаштування лише один раз.

## Початкове налаштування

Після встановлення Git ви можете використовувати команду `git config` для налаштування параметрів Git. Поширені опції для цієї команди:

- `--system` — записує елементи конфігурації до системного конфігураційного файлу; ці налаштування діють для будь-якого користувача, який входить до операційної системи. В операційній системі Windows зміна конфігурації стосується вмісту файлу **/etc/gitconfig** у каталозі, де встановлено Git. У GNU/Linux, якщо Git встановлюється з репозиторію, це відповідає вмісту файлу **/etc/gitconfig**.
- `--global` — записує елементи конфігурації у глобальний конфігураційний файл; ці налаштування застосовуються лише до користувача, який наразі увійшов до операційної системи. Зміна конфігурації в цьому випадку відповідає вмісту файлу **.gitconfig** у домашньому каталозі поточного користувача (який також називають основним каталогом).
- `--local` — записує елементи конфігурації у файл конфігурації проєкту, який стосується лише каталогу проєкту Git. Зміна конфігурації тут відповідає вмісту файлу git/config у проєкті.
- `--list` — виводить відповідну інформацію.
- `--show-origin` — Виводить конкретні елементи конфігурації та шляхи до файлів, у яких вони містяться.
- `--unset <name>` — Видаляє певні налаштування із системного файлу конфігурації, глобального файлу конфігурації або файлу конфігурації проєкту.

Послідовність, у якій Git зчитує конфігураційні файли:

1. файл конфігурації системи
2. глобальний конфігураційний файл
3. файл конфігурації проєкту

У разі наявності дубльованого елемента конфігурації перевагу має остання зчитана конфігурація.

## Windows

Ви можете налаштувати своє ім'я користувача та адресу електронної пошти в Git Bash:

```bash
Bash > git config --global user.name "xxxx"

Bash > git config --global user.email "xxxx@outlook.com"
```

Якщо у вашому Git є інші налаштування конфігурації, вивід може містити:

```bash
Bash > git config --list --show-origin
file:D:/Program Files/Git/etc/gitconfig diff.astextplain.textconv=astextplain
file:D:/Program Files/Git/etc/gitconfig filter.lfs.clean=git-lfs clean -- %f
file:D:/Program Files/Git/etc/gitconfig filter.lfs.smudge=git-lfs smudge -- %f
file:D:/Program Files/Git/etc/gitconfig filter.lfs.process=git-lfs filter-process
file:D:/Program Files/Git/etc/gitconfig filter.lfs.required=true
file:D:/Program Files/Git/etc/gitconfig http.sslbackend=openssl
file:D:/Program Files/Git/etc/gitconfig http.sslcainfo=D:/Program Files/Git/mingw64/etc/ssl/certs/ca-bundle.crt
file:D:/Program Files/Git/etc/gitconfig core.autocrlf=true
file:D:/Program Files/Git/etc/gitconfig core.fscache=true
file:D:/Program Files/Git/etc/gitconfig core.symlinks=false
file:D:/Program Files/Git/etc/gitconfig pull.rebase=false
file:D:/Program Files/Git/etc/gitconfig credential.helper=manager
file:D:/Program Files/Git/etc/gitconfig credential.https://dev.azure.com.usehttppath=true
file:D:/Program Files/Git/etc/gitconfig init.defaultbranch=master
file:C:/Users/litia/.gitconfig  http.sslverify=false
file:C:/Users/litia/.gitconfig  user.email=xxxx@outlook.com
file:C:/Users/litia/.gitconfig  user.name=xxxx
file:C:/Users/litia/.gitconfig  user.signingkey=4D6FE61DACDB01E6
file:C:/Users/litia/.gitconfig  commit.gpgsign=true

Bash > git config --global --list
http.sslverify=false
user.email=xxxx@outlook.com
user.name=xxxx
user.signingkey=4D6FE61DACDB01E6
commit.gpgsign=true
```

У поточному середовищі автора:

- `D:/Program Files/Git/` — директорія встановлення Git
- `D:/Program Files/Git/etc/gitconfig` — системний конфігураційний файл
- `C:/Users/litia/.gitconfig` — глобальний конфігураційний файл для користувача "litia"

## GNU/Linux

Запишіть елементи конфігурації у глобальний конфігураційний файл:

```bash
[root@RL10.3 ~]# git config --global user.name "xxxx"

[root@RL10.3 ~]# git config --global user.email "xxxx@gmail.com"

[root@RL10.3 ~]# git config --global -l
user.name=xxxx
user.email=xxxx@gmail.com

[root@RL10.3 ~]# git config --list --show-origin
file:/root/.gitconfig   user.name=xxxx
file:/root/.gitconfig   user.email=xxxx@gmail.com
```

## Вміст конфігураційного файлу

Вміст конфігураційних файлів Git відповідає формату INI, наприклад:

```ini
[user]
    name = xxxx
    email = xxxx@outlook.com
    signingkey = B301AD47E264A878
[commit]
    gpgsign = true
```

- Використовуйте "[ ]", щоб вказати назву розділу.
- Пари «ключ — значення» мають формат «Ключ = Значення»
- Розділ може містити одну або кілька пар «ключ — значення»
- Рядки, що починаються з «;» або «#», є рядками коментарів
- Те, чи робите ви відступи для пар «ключ — значення», впливає на те, як Git їх інтерпретує.
