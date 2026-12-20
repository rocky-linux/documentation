---
title: Основні команди для роботи з Git
author: tianci li
contributors: Steven Spencer, Ganna Zhyrnova, Serge
update: 2026-11-29
---

## Статус файлу

Перш ніж офіційно використовувати команди, пов’язані з Git, читачі повинні розуміти стан файлів у Git:

```mermaid
stateDiagram-v2
direction LR

classDef color1 fill:#E0E0E0
classDef color2 fill:#00CCCC
classDef color3 fill:#FFFF33
classDef color4 fill:#FF6666

state "Untracked" as s1
state "Unmodified" as s2
state "Modified" as s3
state "Staged" as s4

s1 --> s4: Add the file
s2 --> s3: Edit the file
s3 --> s4: Stage the file
s2 --> s1: Remove the file
s4 --> s2: Commit

class s1 color1
class s2 color2
class s3 color3
class s4 color4
```

- **Не відстежувані (Untracked)** — у каталозі проєкту Git містяться один або кілька файлів, які Git не розпізнає й не відстежує. Ви можете скористатися командою `git add`, щоб змінити статус цих файлів на "Staged".
- **Не змінений (Unmodified)** — Git розпізнає та відстежує один або кілька файлів, але вміст цих файлів не зазнав жодних змін. Якщо вміст одного або кількох файлів буде змінено, їхній статус зміниться на "Modified".
- **Змінено (Modified)** — Внесено зміни до вмісту одного або кількох файлів. Ви можете скористатися командою `git restore`, щоб скасувати внесені зміни.
- **Підготовлено до фіксації (Staged)** — один або кілька файлів змінено та збережено в тимчасовій області. Ви можете скористатися командою `git commit`, щоб змінити статус цих файлів на «без змін» (Unmodified). Для щойно відстежуваних файлів можна скористатися командою `git rm --cached`, щоб змінити їхній статус на «не відстежувані» (Untracked).

Якщо ви не знайомі з Git, можливо, ви не зрозумієте ці концепції. Автор використовує такі приклади, щоб проілюструвати цю думку.

## Опис команди

- `git add` — збереження щойно доданих файлів або змін у наявних файлах у тимчасовій області зберігання
- `git status` — перегляд стану файлів у поточній директорії проєкту
- `git commit` — зафіксувати зміни в локальному репозиторії
- `git rm` — видалення файлів із робочої області або області тимчасового зберігання
- `git log` — перегляд вмісту журналу (без відкату версій)

## Демонстрація стану файлу

У попередньому документі цієї серії автор використовував `E:\git-test\` як каталог проєкту Git.

У PowerShell командлет `new-Item` створює файл із порожнім вмістом — подібно до команди `touch` у GNU/Linux. Додайте новий файл до каталогу проєкту — на цьому етапі статус файлу буде «Untracked»:

```text
PS > cd E:\git-test\

PS > new-Item tmp-file.txt

    Directory: E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a---            2025/3/1    10:48              0 tmp-file.txt

PS > git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        tmp-file.txt

nothing added to commit but untracked files present (use "git add" to track)
```

Як зазначено у вихідній текстовій інформації:

- Наразі в гілці master
- Статус щойно доданого файлу — «не відстежується» (Untracked).

Збережіть файл у тимчасовій області зберігання та змініть статус файлу на «Staged»:

```text
PS > git add ./

PS > git status
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   tmp-file.txt
```

!!! tip "Дружнє нагадування"

    У GNU/Linux та Windows є два символи для позначення шляху:

    - `.` — вказує на посилання на поточний каталог
    - `..` — позначає каталог вищого рівня, на який посилається поточний каталог

На цьому етапі статус файлу **tmp-file.txt** — «Staged». За потреби ви можете скористатися командою `git rm --cached`, щоб змінити статус файлу на «не відстежуваний» (Untracked), або командою `git commit`, щоб змінити статус файлу на «без змін» (Unmodified).

```text
PS > git commit -m "Create a new blank file tmp-file.txt"
[master (root-commit) 8d28ba6] Create a new blank file tmp-file.txt
 1 file changed, 0 insertions(+), 0 deletions(-)
 create mode 100644 tmp-file.txt

PS > git status
On branch master
nothing to commit, working tree clean
```

Якщо вміст файлу **tmp-file.txt** буде змінено, він перейде зі стану «Не змінено» у стан «Змінено»:

```text
PS > echo "This is a text content" > E:\git-test\tmp-file.txt

PS > git status
On branch master
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   tmp-file.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

За потреби ви можете використовувати `git add`, щоб зберегти змінений вміст у тимчасовій області зберігання, або використати `git restore`, щоб скасувати зміни:

```text
PS > git restore .\tmp-file.txt

PS > cat .\tmp-file.txt

PS > git status
On branch master
nothing to commit, working tree clean
```

Примітки:

- З огляду на те, що більшість людей користуються Windows, у цьому документі як приклад розглядається насамперед Windows. У разі використання GNU/Linux відповідна операція також є схожою.
- У Windows для позначення шляху можна використовувати або пряму скісну риску (`/`), або зворотну скісну риску (`\`).
- Windows PowerShell і Bash підтримують функціональність псевдонімів команд — наприклад, команди `cat` (`Get-Content`) та `echo` (`Write-Output`).
- PowerShell у Windows не розрізняє великі та малі літери в командах.

!!! question "Шлях до локального репозиторію"

    Хоча я виконав операцію `git commit`, я не побачив жодних інших файлів у каталозі проєкту. Чи виконав я це неправильно? Ні. Локальний репозиторій розташований у прихованому каталозі **.git** усередині каталогу проєкту.

## Інші поширені операції

### Змінити останній коміт

Якщо після виконання `git commit` ви виявите, що в коміті бракує певних файлів, або що ви неправильно вказали інформацію для попереднього коміту, ви можете скористатися опцією `--amend`, щоб виконати коміт повторно:

```text
PS > git commit --amend -m "The commit information to be entered"
```

Щодо помилки в тексті інформації про коміт:

- Якщо ви не вносили жодних змін після останнього коміту, то використання команди `git commit --amend -m "new commit"` залишить знімок без змін і оновить лише інформацію про коміт.

Якщо під час операції коміту ви пропустили деякі файли, скористайтеся:

```text
PS > git commit -m 'initial commit'

PS > git add forgotten_file

PS > git commit --amend -m "new commit"
```

Хоча ви виконали дві операції коміту, Git зафіксує в журналі лише один коміт.

### Видалення

Відповідний варіант вживання:

```text
git rm [ options ] FILE ...
```

Видаліть файл із робочої області або області підготовки. Якщо це рекурсивна операція, додайте опцію `-r`. Якщо ви хочете видалити файли лише зі зони підготовки (staging area), скористайтеся командою `git rm --cached FILE ...`.

### Перейменування файлу або каталогу

!!! tip "Дружнє нагадування"

    Для перейменування файлів або каталогів слід використовувати `git mv`, а не команду `mv` у PowerShell чи Bash.

Правильне перейменування файлів:

```text
PS > echo "First Line" > .\tmp-file.txt

PS > git add ./

PS > git commit -m "First commit"
[master 155e16e] First commit
 1 file changed, 1 insertion(+)

PS > git mv .\tmp-file.txt .\Tmp-File.txt

PS > git status
On branch master
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        renamed:    tmp-file.txt -> Tmp-File.txt
```

Згідно з вихідними даними, перейменований файл перебуває у стані «Staged».

Зафіксувати в локальному репозиторії:

```text
PS > git commit -m "Rename tmp-file.txt to Tmp-File.txt"
[master 8b8f0d4] Rename tmp-file.txt to Tmp-File.txt
 1 file changed, 0 insertions(+), 0 deletions(-)
 rename tmp-file.txt => Tmp-File.txt (100%)
```

Якщо інформація про ваш коміт записана неправильно:

```text
PS > git commit --amend -m "rename"
[master cf27112] rename
 Date: Sun Nov 29 13:36:16 2026 +0800
 1 file changed, 0 insertions(+), 0 deletions(-)
 rename tmp-file.txt => Tmp-File.txt (100%)
```

Переглянути записи журналу:

```text
PS > git log --oneline
cf27112 (HEAD -> master) rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```
