---
title: Merge конфлікти в Git
author: tianci li
contributors: Steven Spencer, Serge Croisé
update: 2026-12-02
---

## Огляд

Тут ви дізнаєтеся, як вирішувати конфлікти вмісту, що виникають під час виконання операцій злиття в Git.

## Демонстрація merge конфлікту в локальному репозиторії

**Крок 1: Створення нової гілки на основі останнього коміту в гілці master**

```
PS > cd E:\git-test\

PS > git branch
* master

PS > git log --oneline
41342af (HEAD -> master) Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt

PS > ls

    Directory:E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a---           2026/12/1    19:18             11 start.log
-a---           2026/12/1    18:19             12 Tmp-File.txt

PS > git switch -c features 41342af
Switched to a new branch 'features'
```

**Крок 2: Додавання файлу error.log у гілку features**

```
PS > New-Item error.log

# In PowerShell, "`n" represents line break
PS > echo "Windows`nGNU/Linux`nMacos" > error.log

PS > cat .\error.log
Windows
GNU/Linux
Macos

PS > git add ./

PS > git commit -m "Add three lines of content to the new file error.log"
[features 3a45dc3] Add three lines of content to the new file error.log
 1 file changed, 3 insertions(+)
 create mode 100644 error.log
```

**Крок 3: Додавання файлу із такою ж назвою в гілку master, вміст другого рядка якого відрізняється**

```
PS > git switch master

PS > New-Item error.log

PS > echo "Windows`nRockyLinux`nMacos" > error.log

PS > cat .\error.log
Windows
RockyLinux
Macos

PS > git add ./

PS > git commit -m "Add content to the new file error.log"
[master 986c763] Add content to the new file error.log
 1 file changed, 3 insertions(+)
 create mode 100644 error.log
```

**Крок 4: Об’єднання зміни з features із гілкою master**

```
PS > git switch master

PS > git merge features
Auto-merging error.log
CONFLICT (add/add): Merge conflict in error.log
Automatic merge failed; fix conflicts and then commit the result.

PS > cat .\error.log
Windows
<<<<<<< HEAD
RockyLinux
=======
GNU/Linux
>>>>>>> features
Macos
```

Як показано у вмісті файлу:

- Відокремте змінений вміст двох гілок за допомогою «==========»
- Використовуйте «<<<<<<<», щоб позначити цільову гілку
- Використовуйте «>>>>>>>» для позначення вихідної гілки

**Крок 5: Вручну вирішіть конфлікти, що виникають під час процесу злиття**

Якби я був керівником проєкту, я вважав би зміни, внесені в один і той самий файл в обох гілках, цілком прийнятними:

```
# Використовуйте відповідний текстовий редактор для внесення змін; вміст відповідного файлу:
PS > cat .\error.log
Windows
RockyLinux
GNU/Linux
Macos

PS > git status
On branch master
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both added:      error.log

no changes added to commit (use "git add" and/or "git commit -a")

PS > git add ./

PS > git commit -m "Manually resolve the merge conflict of error.log and retain the modifications of each branch"
[master db409da] Manually resolve the merge conflict of error.log and retain the modifications of each branch

PS > git status
On branch master
nothing to commit, working tree clean

PS > cat .\error.log
Windows
RockyLinux
GNU/Linux
Macos

PS > git log --oneline
db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
986c763 Add content to the new file error.log
3a45dc3 (features) Add three lines of content to the new file error.log
41342af Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```

**Крок 6: Видалення вихідної гілки, яка більше не потрібна**

```
PS > git branch -d features
Deleted branch features (was 3a45dc3).

PS > git branch
* master
```
