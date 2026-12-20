---
title: Функція тегування в Git
author: tianci li
contributors: Steven Spencer, Serge Croisé
update: 2026-12-02
---

## Огляд

У повсякденному житті ви використовуєте теги — як випливає з їхньої назви — для позначення об’єктів, щоб згодом їх можна було швидко знайти.

У Git, окрім ідентифікатора та інформації про коміт, до конкретного коміту можна додати тег, що полегшить його пошук надалі.

Зауважте, що теги не є обов’язковими в записі коміту Git. Ви можете вибірково додавати теги за потреби — як до нового запису коміту, так і до вже наявного.

У Git є два типи тегів:

1. **Легка мітка** — встановлення тимчасової позначки на новий або наявний запис коміту.
2. **Анотований тег** — повноцінний об'єкт, що зберігається в базі даних Git і містить таку інформацію, як ім'я автора тегу, адреса електронної пошти, дата й час, а також підпис тегу; це дозволяє перевіряти та підтверджувати достовірність цих даних.

## Пов’язані команди

- `git tag` - Створює, видаляє, переглядає, перейменовує та перевіряє теги. Серед поширених варіантів:

    - `-l` - Виводить список наявних тегів. Серед них `git tag` еквівалентний `git tag -l`. Ця опція також підтримує необов’язковий «шаблон» — аналог символів підстановки (wildcards), які використовують у Bash. Наприклад, `?` відповідає будь-якому одному символу; `*` — нулю або більше довільних символів; а конструкція `[ ]` дозволяє вказати набір символів, будь-який з яких може відповідати одному символу в тексті.
    - `-n <Num>` - Використовуйте це разом із опцією `-l`, щоб відобразити перші n рядків коментарів до тегів (якщо такі є). Якщо «Num» не вказано, то значенням «Num» за замовчуванням є 1.
    - `-a` - Створює анотований тег.
    - `-m` - Додає один або кілька рядків пояснювального тексту до анотованої мітки. У Bash використовуйте `\n` для перенесення рядків у багаторядковому тексті; водночас на інших платформах опція `-m` може ігноруватися, і замість цього буде викликано відповідний текстовий редактор.
    - `-s` - Створює тег із GPG-підписом.
    - `-d` - Видаляє один або кілька наявних тегів.
    - `--sort=<Key>` - Сортує за певним «ключем». «Ключ» — це один із наведених: objectsize, authordate, committerdate, creatordate, taggerdate або version:refname. Наприклад, команда `git tag -l --sort=creatordate` впорядкує теги в прямому порядку за часом створення коміту (тобто Git спочатку виводить назву тегу, що відповідає найстарішому коміту), а команда `git tag -l --sort=-creatordate` — у зворотному порядку (тобто Git спочатку виводить назву тегу, що відповідає найновішому коміту).

- `git show <Tag-Name>` - Відображає детальну інформацію про конкретний тег.

- `git ls-remote --tags <Remote-Name>` - Відображає інформацію про теги для віддаленого репозиторію.

Стандартні вимоги до назв тегів:

1. Це не повинно закінчуватися символом «.»
2. Він не може містити `*`, `?`, `[`, `~`, `^`, `:`, `..`, `\,` та пробіл
3. До написання слів із великої літери немає жодних особливих вимог
4. Ви можете з’єднати кілька слів дефісами або підкресленнями
5. Інші спеціальні символи, що не згадувалися

## Легковагий тег

Нижче наведено приклад використання полегшеного тегу:

1. **Додавання тегу до запису про останній коміт**

    ```text
    PS > git log --oneline
    db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
    986c763 Add content to the new file error.log
    3a45dc3 Add three lines of content to the new file error.log
    41342af Create start.log file
    cf27112 rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt

    PS > git tag Merge-conflict db409da

    PS > git tag -l
    Merge-conflict
    ```

2. **Додавання тегу до запису про старий коміт**

    ```text
    PS > git tag Rename cf27112

    PS > git tag -l
    Merge-conflict
    Rename
    ```

    **За замовчуванням сортування тегів здійснюється не за хронологічним порядком їх додавання, а за лексикографічним порядком назв тегів.**

3. **Отримання інформації про наявний тег**

    ```text
    PS > git show Rename
    commit cf2711224e65d372584f66b0aaab2aaa3ab14c01 (tag: Rename)
    Author: xxxx <xxxx@outlook.com>
    Date:   Sun Nov 29 13:36:16 2026 +0800

        rename

    diff --git a/tmp-file.txt b/Tmp-File.txt
    similarity index 100%
    rename from tmp-file.txt
    rename to Tmp-File.txt
    ```

4. **Видалення одного або кількох наявних тегів**

    ```text
    PS > git tag -d Merge-conflict
    Deleted tag 'Merge-conflict' (was db409da)
    ```

5. **Перейменування наявного тега**

    Git не підтримує безпосереднє перейменування наявних тегів. Наприклад, вам потрібно виконати операцію перейменування опосередковано.

    ```text
    PS > git tag -d Rename

    PS > git tag Tmp-File cf27112
    ```

6. **Сортувати теги**

    ```text
    PS > git tag alpha 8d28ba6

    PS > git tag beta 41342af

    PS > git tag c1 986c763

    PS > git log --oneline
    db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
    986c763 (tag: c1) Add content to the new file error.log
    3a45dc3 Add three lines of content to the new file error.log
    41342af (tag: beta) Create start.log file
    cf27112 (tag: Tmp-File) rename
    155e16e First commit
    8d28ba6 (tag: alpha) Create a new blank file tmp-file.txt

    # Сортування за замовчуванням — у лексикографічному порядку.
    PS > git tag -l
    Tmp-File
    alpha
    beta
    c1

    # Розташуйте теги в хронологічному порядку відповідно до часу створення записів комітів.
    PS > git tag -l --sort=creatordate
    alpha
    Tmp-File
    beta
    c1

    # Відсортуйте теги у зворотному хронологічному порядку на основі часу створення записів комітів.
    PS > git tag -l --sort=-creatordate
    c1
    beta
    Tmp-File
    alpha
    ```

## Анотований тег

Спершу видаліть полегшені теги, продемонстровані раніше:

```text
PS > git tag -d c1 beta Tmp-File alpha
Deleted tag 'c1' (was 986c763)
Deleted tag 'beta' (was 41342af)
Deleted tag 'Tmp-File' (was cf27112)
Deleted tag 'alpha' (was 8d28ba6)
```

1. **Створіть анотований тег для останнього запису коміту**

    ```text
    PS > git log --oneline
    db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
    986c763 Add content to the new file error.log
    3a45dc3 Add three lines of content to the new file error.log
    41342af Create start.log file
    cf27112 rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt

    # Припускаючи, що «db409a» — це майбутня версія, яка має вийти
    PS > git tag -a "v-1.0.0-2026-12-02"  -m "The first release version" db409da

    PS > git tag -l
    v-1.0.0-2026-12-02

    PS > git show v-1.0.0-2026-12-02
    tag v-1.0.0-2026-12-02
    Tagger: xxxx <xxxx@outlook.com>
    Date:   Wed Dec 2 20:15:32 2026 +0800

    The first release version

    commit db409daf2a4d154b8b76ee538f5f78a5a1d169b9 (HEAD -> master, tag: v-1.0.0-2026-12-02)
    Merge: 986c763 3a45dc3
    Author: xxxx <xxxx@outlook.com>
    Date:   Wed Dec 2 14:15:44 2026 +0800

        Manually resolve the merge conflict of error.log and retain the modifications of each branch

    diff --cc error.log
    index fa17872,3e5c121..7c53563
    --- a/error.log
    +++ b/error.log
    @@@ -1,3 -1,3 +1,4 @@@
    Windows
    +RockyLinux
    + GNU/Linux
    Macos
    ```

    Як бачите, вихідна інформація анотованого тегу поділяється на три частини:

    1. Метадані самого анотованого тегу
    2. Інформація, що відповідає запису про коміт
    3. Зміна вмісту файлу

2. **Створіть анотований тег для історії комітів**

    ```text
    PS > git tag -a "v-0.0.1" -m "test" 41342af
    ```

Видаліть анотовані теги з демонстрації:

```text
PS > git tag -d v-0.0.1 v-1.0.0-2026-12-02
Deleted tag 'v-0.0.1' (was 018892c)
Deleted tag 'v-1.0.0-2026-12-02' (was acbf661)
```

## Віддалений репозиторій

### Надіслати теги до віддаленого репозиторію

За замовчуванням команда `git push` не надсилає до віддаленого репозиторію ні «легковагові» теги, ні анотовані теги.

- `git push <Remote-Name> <Tag-Name>` - Відправляє один тег
- `git push <Remote-Name> --tags` - Відправляє всі теги одночасно

### Видалити теги з віддаленого репозиторію

Використання:

```text
# Спочатку видаліть теги локального репозиторію
PS > git tag -d <Tag-Name> ...

# Знову видаліть теги віддаленого репозиторію
PS > git push <Remote-Name> -d <Tag-Name> ...
```

### Переглянути теги віддаленого репозиторію

Використання:

```text
PS > git ls-remote --tags <Remote-Name>
```
