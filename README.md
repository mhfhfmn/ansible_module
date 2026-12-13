# Коллекция Ansible с собственным модулем `my_own_module` и ролью `my_own_role`.

Модуль создаёт текстовый файл на удалённом хосте по указанному пути с заданным содержимым. Модуль идемпотентен: если файл уже существует и его содержимое совпадает с параметром `content`, изменений не производится (`changed: false`). Поддерживается режим проверки (`check_mode`).

## Состав коллекции

| Тип | Имя | Описание |
|---|---|---|
| Модуль | `my_own_module` | Создаёт файл с заданным содержимым |
| Роль | `my_own_role` | Обёртка над модулем с defaults для всех параметров |

## Требования

- Ansible Core >= 2.16
- Python 3.9+ на управляемом хосте

## Установка

### Из tar.gz архива

`ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz`

### Из исходников

```
git clone https://github.com/mhfhfmn/ansible_module.git my_own_collection
cd my_own_collection
ansible-galaxy collection build
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
```

## Использование модуля

```
- name: Create file with content
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/example.txt
    content: "Hello, world!"

```

## Параметры модуля

| Параметр | Тип | Обязательный | Описание |
|----------|-----|--------------|----------|
| `path` | str | да | Путь к создаваемому файлу на удалённом хосте |
| `content` | str | да | Содержимое, записываемое в файл |

## Возвращаемые значения

| Ключ | Тип | Описание |
|------|-----|----------|
| `path` | str | Путь к файлу |
| `content` | str | Записанное содержимое |
| `changed` | bool | Были ли произведены изменения |

## Использование роли

```
- name: Use my_own_role
  hosts: localhost
  connection: local
  gather_facts: false
  tasks:
    - name: Include role my_own_role
      ansible.builtin.include_role:
        name: my_own_namespace.yandex_cloud_elk.my_own_role
      vars:
        my_own_module_path: /tmp/my_own_role_file.txt
        my_own_module_content: "Content set via playbook vars"

```

## Параметры роли (defaults)

| Переменная | Значение по умолчанию | Описание |
|------------|-----------------------|----------|
| my_own_module_path | /tmp/my_own_file.txt | Путь к создаваемому файлу |
| my_own_module_content | Default content from role | Содержимое файла |

## Лицензия

GPL-2.0-or-later

## Автор
@mhfhfmn

Documentation for the collection.
