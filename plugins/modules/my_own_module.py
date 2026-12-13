#!/usr/bin/python

# Copyright: (c) 2024, Your Name <you@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Creates a text file with given content on the remote host

version_added: "1.0.0"

description:
    - This module creates a text file at the specified path with the specified content.
    - If the file already exists with the same content, no changes are made (idempotent).

options:
    path:
        description: Path to the file to create on the remote host.
        required: true
        type: str
    content:
        description: Content to write into the file.
        required: true
        type: str

extends_documentation_fragment:
    - my_own_namespace.yandex_cloud_elk.my_doc_fragment_name

author:
    - Your Name (@yourGitHubHandle)
'''

EXAMPLES = r'''
- name: Create a file with content
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/example.txt
    content: "Hello, world!"

- name: Create a file with content (check mode)
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/example.txt
    content: "Hello, world!"
  check_mode: true
'''

RETURN = r'''
path:
    description: Path to the file.
    type: str
    returned: always
    sample: /tmp/example.txt
content:
    description: Content written to the file.
    type: str
    returned: always
    sample: "Hello, world!"
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True),
    )

    result = dict(
        changed=False,
        path='',
        content='',
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']

    result['path'] = path
    result['content'] = content

    file_exists = os.path.exists(path)
    current_content = None
    if file_exists:
        try:
            with open(path, 'r') as f:
                current_content = f.read()
        except Exception as e:
            module.fail_json(msg=f"Failed to read file {path}: {e}", **result)

    need_change = (not file_exists) or (current_content != content)

    if module.check_mode:
        result['changed'] = need_change
        module.exit_json(**result)

    if need_change:
        try:
            dir_name = os.path.dirname(path)
            if dir_name and not os.path.exists(dir_name):
                os.makedirs(dir_name)
            with open(path, 'w') as f:
                f.write(content)
            result['changed'] = True
        except Exception as e:
            module.fail_json(msg=f"Failed to write file {path}: {e}", **result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()