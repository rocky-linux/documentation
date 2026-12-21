---
title: Керування гілками в Git
author: tianci li
contributors: Steven Spencer, Serge Croisé
update: 2026-12-01
---

## Огляд

Як зазначалося в попередньому документі, за звичайних умов динамічний вказівник HEAD вказує на вказівник гілки, який, своєю чергою, вказує на запис останнього коміту.

```text
HEAD (Dynamic pointer)
  │
  ▼
[master] (Branch pointer)
  │
  ▼
Commit C3 (Latest commit record)
```

!!! info "Примітки:"

    1. HEAD вказує на гілку master. На диску — а саме у файлі `.git\HEAD` у каталозі проєкту — міститься такий запис: `ref: refs/heads/master`
    2. Вказівник гілки master вказує на останній коміт. На диску, а саме у файлі `.git/refs/heads/master` у каталозі проєкту, міститься ідентифікатор коміту.
    3. Після того, як ви додаєте C4 поверх C3, вказівник гілки master переміщується на C4, а HEAD опосередковано вказує на C4 — через master.

Гілки в Git — це легковагові вказівники, а не копії коду, що забезпечують низькі накладні витрати та простоту керування.

Будучи однією з ключових особливостей Git, створення гілок має такі переваги:

- **Ефективна співпраця** — кожен розробник або команда розробників веде окрему гілку та зливає її з основною гілкою, коли зміни готові.
- **Ізоляція ризиків** — кожен розробник або кожна команда розробників виконує налагодження та внесення змін у власній окремій гілці, не впливаючи на реальну роботу бізнесу.
- **Паралельна розробка** — великі та складні бізнес-системи зазвичай мають кілька основних модулів. Завдяки функції розгалуження в Git можна одночасно розвивати кілька бізнес-функцій або модулів, не створюючи перешкод одне для одного.

Коли кілька гілок змінюють одне й те саме місце в одному файлі, ймовірно, виникають конфлікти, які керівник проєкту має вирішувати вручну. Цей документ стосується лише управління гілками Git. У наступному документі пояснюється, як виникають конфлікти та як їх вирішувати вручну.

Більшість розробників використовують Git із такими гілками, як:

- `master`
- `develop`
- `release`
- `features`

## Пов’язані команди

До часто використовуваних команд належать:

- `git branch` - Створення, видалення та перегляд гілок
- `git switch` - Перемикання гілок у новій версії Git
- `git checkout` - Перемикання гілок у старій версії Git

### `git branch`

1. Переглянути всі гілки локального репозиторію

    ```text
    PS > git branch
    * master
    new-b
    ```

    Використовуйте `*`, щоб позначити гілку, на якій Git перебуває в даний момент.

2. **Переглянути всі гілки віддаленого репозиторію**

    ```text
    PS > git branch -r
    ```

3. **Переглянути всі гілки локальних і віддалених репозиторіїв**

    ```text
    PS > git branch -a
    ```

4. **Створити нову гілку**

    ```text
    PS > git branch
    * master
    new-b

    PS > git log --oneline
    cf27112 (HEAD -> master) rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt
    ```

    Припустимо, вам потрібно створити нову гілку, відштовхуючись від коміту `cf27112`:

    ```text
    PS > git branch b1 cf27112

    PS > git switch b1
    Switched to branch 'b1'

    PS > git log --oneline
    cf27112 (HEAD -> b1, master) rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt
    ```

5. **Видалити одну або кілька гілок**

    Операція видалення гілки передбачає такі два варіанти:

    - `-d` - Перш ніж скористатися цією опцією для видалення відповідної гілки, необхідно злити її з цільовою гілкою. Підтримує видалення кількох гілок однією командою.
    - `-D` - Примусово видалити відповідну гілку, не об’єднуючи її з цільовою гілкою. Підтримує видалення кількох гілок однією командою.

    ```text
    PS > git branch -d <branch-name> ...

    PS > git branch -D <branch-name> ...
    ```

### `git switch`

1. Перемкнути гілку

    ```text
    PS > git switch <Branch-Name>
    ```

2. Перемкнутися на нову гілку під час її створення

    ```text
    PS > git switch -c <Branch-Name>
    ```

    Як зазначалося в попередньому документі:

    > HEAD вказує на вказівник гілки, який, своєю чергою, вказує на останній коміт. На цьому етапі HEAD усе ще опосередковано вказує на запис останнього коміту — через вказівник гілки.

### `git checkout`

1. Перемкнути гілку

    ```text
    PS > git checkout <Branch-Name>
    ```

2. Перемкнутися на нову гілку під час її створення

    ```text
    PS > git checkout -b <Branch-Name>
    ```

### Приклад використання

Видаліть показану гілку й залиште лише гілку master:

```text
PS > git branch
* b1
  master
  new-b

PS > git switch master
Switched to branch 'master'

PS > git branch -D b1 new-b
Deleted branch b1 (was cf27112).
Deleted branch new-b (was e34355a).
```

Далі продемонстровано повний процес: від створення та злиття гілки до її видалення.

```text
PS > git log --oneline
cf27112 (HEAD -> master) rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt

PS > git switch -c dev cf27112
Switched to a new branch 'dev'

PS > git branch
* dev
  master

PS > git log --oneline
cf27112 (HEAD -> dev, master) rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt

# Create a new file on the dev branch and write the file content into it
PS > new-Item start.log
PS > echo "GNU/Linux" > .\start.log

PS > git switch master
Switched to branch 'master'

# Files created in other branches can also be displayed on the master branch
PS > ls

    Directory:E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a---           2026/12/1    19:00             11 start.log
-a---           2026/12/1    18:19             12 Tmp-File.txt

# У двох поточних гілках файл перебуває у стані «не відстежується» (Untracked).
PS > git status
On branch master
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        start.log

до коміту нічого не додано, але є невідстежувані файли (скористайтеся «git add», щоб почати їх відстежувати)

PS > git switch dev && git status
Switched to branch 'dev'
On branch dev
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        start.log

до коміту нічого не додано, але є невідстежувані файли (скористайтеся «git add», щоб почати їх відстежувати)
```

Виконайте операцію коміту у гілці dev:

```text
PS > git switch dev

PS > git add ./

PS > git commit -m "Create start.log file"
[dev 41342af] Create start.log file
 1 file changed, 1 insertion(+)
 create mode 100644 start.log
```

Якщо розробник виконує операцію коміту, стан гілки master — такий:

```text
PS > git switch master
Switched to branch 'master'

PS > git status
On branch master
nothing to commit, working tree clean
```

Об’єднайте зміни з гілки dev у гілку master:

```text
# Метод об’єднання, який тут використовується, — «merge», а існує ще один тип об’єднання під назвою «rebase».
PS > git switch master

PS > git merge dev
Updating cf27112..41342af
Fast-forward
 start.log | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 start.log

PS > ls

    Directory:E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a---           2026/12/1    19:18             11 start.log
-a---           2026/12/1    18:19             12 Tmp-File.txt

PS > cat .\start.log
GNU/Linux
```

Оскільки злиття гілки dev у гілку master успішно завершено, гілка dev більше не потрібна:

```text
PS > git branch -d dev
Deleted branch dev (was 41342af).

PS > git log --oneline
41342af (HEAD -> master) Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```

Під час використання методу «merge» вихідна гілка надає зміни, тоді як цільова гілка їх отримує. Іншими словами, вам потрібно спочатку переключитися на цільову гілку, перш ніж ви зможете виконати операцію злиття на наступному кроці.

- Вихідна гілка — щоб уникнути неоднозначності та плутанини, рекомендується не використовувати термін «downstream branch».
- Цільова гілка — щоб уникнути неоднозначності та плутанини, рекомендується не використовувати термін «upstream-гілка».
