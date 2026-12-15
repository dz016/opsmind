# Ansible concepts

Concept notes for the course (Module 4): architecture, roles, templates, handlers, loops and error handling.

## Agentless architecture: benefits
Ansible is **agentless**: it connects to managed nodes over **SSH** (WinRM for Windows) and runs modules with Python there. Nothing has to be installed or kept running on the targets. Benefits: **less overhead** (no agent daemons using CPU/memory), **smaller security risk** (no extra open ports or agent software to patch, uses existing SSH keys), and easier setup. Only the control node needs Ansible.

## Inventory, playbooks, tasks, modules
- **Inventory**: the list of managed hosts and groups (`inventory.ini` or YAML).
- **Playbook**: a YAML file with one or more plays; each play maps hosts to tasks.
- **Task**: one call to a **module** (apt, yum, copy, template, service, user, file, command, shell).
- Run: `ansible-playbook -i inventory.ini site.yml`. Ad hoc: `ansible all -m ping`.
Ansible is idempotent: running a playbook again only changes what is not already in the desired state.

## Roles: reusable components (e.g. for web servers)
**Roles** are the reusable, shareable units of Ansible. A role bundles tasks, handlers, templates, files, variables and defaults in a standard folder structure, so the same role (e.g. `webserver` installing and configuring Apache/Nginx) can be reused across playbooks and projects. Create one with `ansible-galaxy init webserver`.
```
roles/webserver/
  tasks/main.yml  handlers/main.yml  templates/  files/  vars/main.yml  defaults/main.yml  meta/main.yml
```
Use it in a playbook: `roles: [webserver]`. Share roles on Ansible Galaxy.

## Templates (Jinja2): build config files from host variables
The **template module with Jinja2 templates** (`.j2` files) **dynamically builds configuration files** from variables and facts, so each host gets its own values (hostname, port, IP).
```yaml
- template:
    src: httpd.conf.j2
    dest: /etc/httpd/conf/httpd.conf
```
Inside the template: `Listen {{ http_port }}`, `ServerName {{ ansible_hostname }}`, `{% for u in users %}...{% endfor %}`. The `copy` module, by contrast, copies a file unchanged.

## Handlers: restart a service only when config changes
A **handler** is a task that runs **only when notified by a task that reported "changed"**, once at the end of the play. Classic use: **restart Apache only if its configuration file changes**.
```yaml
tasks:
  - name: Deploy Apache config
    template: {src: httpd.conf.j2, dest: /etc/httpd/conf/httpd.conf}
    notify: Restart Apache
handlers:
  - name: Restart Apache
    service: {name: httpd, state: restarted}
```
If the file is already correct, the task is "ok" (not changed) and Apache is not restarted.

## Loops: loop, with_items, with_sequence
- `loop:` / `with_items:` repeat a task over a list (install several packages, create listed users).
- **`with_sequence`** generates a **sequence of numbers**, e.g. to **create multiple numbered users** or directories: 
```yaml
- user: {name: "user{{ item }}", state: present}
  with_sequence: start=1 end=5
```
This creates user1 ... user5. Format and stride are supported: `with_sequence: start=0 end=20 stride=5 format=web%02d`.

## Error handling: ignore_errors, failed_when, block/rescue
By default a failing task stops the play for that host, and the playbook exits non-zero, which **fails a Jenkins build** that runs it.
- **`ignore_errors: yes`** on a specific task lets the playbook **continue even if that task fails** (the error is still shown).
- `failed_when:` defines your own failure condition; `changed_when:` controls the "changed" status.
- `block` / `rescue` / `always` work like try/catch/finally.
```yaml
- name: Optional cleanup
  command: /opt/app/cleanup.sh
  ignore_errors: yes
```

## Variables and facts
Variables come from the inventory, `group_vars/`, `host_vars/`, `vars:` in plays, `-e` on the command line, and roles. **Facts** are gathered automatically from each host (`ansible_hostname`, `ansible_os_family`, IPs) and can be used in tasks and templates. `when:` runs a task conditionally, e.g. `when: ansible_os_family == "Debian"`.

## Ansible Vault
`ansible-vault encrypt secrets.yml` encrypts variable files (passwords, keys) so they can be committed safely; run with `--ask-vault-pass` or `--vault-password-file`.
