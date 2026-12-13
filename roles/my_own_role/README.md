# my_own_role

Роль-обёртка над модулем `my_own_namespace.yandex_cloud_elk.my_own_module`.
Создаёт текстовый файл с заданным содержимым. Все параметры модуля вынесены в defaults роли, поэтому роль можно использовать без явного указания переменных.

## Требования

- Коллекция `my_own_namespace.yandex_cloud_elk` (модуль `my_own_module`)

## Переменные роли

| Переменная | Значение по умолчанию | Описание |
|---|---|---|
| `my_own_module_path` | `/tmp/my_own_file.txt` | Путь к создаваемому файлу на удалённом хосте |
| `my_own_module_content` | `Default content from role` | Содержимое, записываемое в файл |

## Зависимости

Нет.

## Пример playbook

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

## Идемпотентность

Роль идемпотентна: повторный запуск с теми же параметрами не приводит к изменениям (changed: false), если файл уже существует с нужным содержимым.

## Лицензия
GPL-2.0-or-later

Автор
@mhfhfmn