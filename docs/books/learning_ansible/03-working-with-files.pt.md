---
title: Gestão de Ficheiros
---

# Ansible — Gestão de Ficheiros

Nesse capítulo irá aprender a gerir ficheiros com o Ansible.

****

**Objetivos**: Neste capítulo vai aprender como:

:heavy_check_mark: modificar o conteúdo do ficheiro;  
:heavy_check_mark: subir arquivos para os servidores de destino;  
:heavy_check_mark: recuperar arquivos dos servidores de destino.

:checkered_flag: **ansible**, **módulo**, **ficheiros**

**Conhecimento**: :star: :star:  
**Complexidade**: :star:

**Tempo de leitura**: 23 minutos

****

Dependendo das suas necessidades, terá que utilizar diferentes módulos do Ansible para modificar os ficheiros de configuração do sistema.

## Módulo `ini_file`

Quando deseja modificar um ficheiro INI (secção entre os pares `[]` e `key=value`), a maneira mais fácil é utilizar o módulo `ini_file`.

!!! note "Nota"

    Mais informações podem ser [encontradas aqui](https://docs.ansible.com/ansible/latest/collections/community/general/ini_file_module.html).

O módulo requer:

* O valor da secção
* O nome da opção
* O novo valor

Exemplos de uso:

```bash
- name: change value on inifile
  community.general.ini_file:
    dest: /path/to/file.ini
    section: SECTIONNAME
    option: OPTIONNAME
    value: NEWVALUE
```

## Módulo `lineinfile`

Para ter certeza de que uma linha está presente em um arquivo, ou quando uma única linha em um ficheiro precisa ser adicionada ou alterada, utilize o módulo `linefile`.

!!! note "Nota"

    Mais informações podem ser [encontradas aqui](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/lineinfile_module.html).

Nesse caso, a linha a ser modificada em um arquivo será encontrada a utilizar uma expressão regular regexp.

Por exemplo, para se certificar de que a linha iniciada com `SELINUX=` no arquivo `/etc/selinux/config` contenha o valor `enforcing`:

```bash
- ansible.builtin.lineinfile:
    path: /etc/selinux/config
    regexp: '^SELINUX='
    line: 'SELINUX=enforcing'
```

## Módulo `copy`

Quando um ficheiro tem que ser copiado do servidor Ansible para um ou mais anfitriões, é melhor utilizar o módulo `copy`.

!!! note "Nota"

    Mais informações podem ser [encontradas aqui](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/copy_module.html).

Aqui estamos a copiar o ficheiro `myflile.conf` de um local para outro:

```bash
- ansible.builtin.copy:
    src: /data/ansible/sources/myfile.conf
    dest: /etc/myfile.conf
    owner: root
    group: root
    mode: 0644
```

## Módulo `fetch`

Quando um arquivo precisa ser copiado de um servidor remoto para o servidor local, é melhor utilizar o módulo `fetch`.

!!! note "Nota"

    Mais informações podem ser [encontradas aqui](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/fetch_module.html).

Esse módulo faz o oposto do módulo `copy`:

```bash
- ansible.builtin.fetch:
    src: /etc/myfile.conf
    dest: /data/ansible/backup/myfile-{{ inventory_hostname }}.conf
    flat: yes
```

## Módulo `template`

Ansible e seu módulo `template` utilizam o sistema de modelos **Jinja2** (http://jinja.pocoo.org/docs/) para gerar arquivos nos anfitriões.

!!! note "Nota"

    Mais informações podem ser [encontradas aqui](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/template_module.html).

For example:

```bash
- ansible.builtin.template:
    src: /data/ansible/templates/monfichier.j2
    dest: /etc/myfile.conf
    owner: root
    group: root
    mode: 0644
```

É possível adicionar um passo de validação se o serviço de destino permitir (por exemplo, apache com o comando `apachectl -t`):

```bash
- template:
    src: /data/ansible/templates/vhost.j2
    dest: /etc/httpd/sites-available/vhost.conf
    owner: root
    group: root
    mode: 0644
    validate: '/usr/sbin/apachectl -t'
```

## Módulo `get_url`

Para subir arquivos de um sítio web ou ftp para um ou mais anfitriões, utilize o módulo `get_url`:

```bash
- get_url:
    url: http://site.com/archive.zip
    dest: /tmp/archive.zip
    mode: 0640
    checksum: sha256:f772bd36185515581aa9a2e4b38fb97940ff28764900ba708e68286121770e9a
```

Ao informar o *checksum* do ficheiro, este mesmo ficheiro não será baixado novamente caso já esteja presente no local de destino e o seu *checksum* for igual ao valor informado.
