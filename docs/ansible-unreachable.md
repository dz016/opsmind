# Ansible host unreachable or SSH failure

An Ansible playbook fails with `UNREACHABLE!`, "Failed to connect to the host via ssh", or "Permission denied (publickey)".

## Diagnose
1. Test connectivity: `ansible all -i inventory.ini -m ping`
2. Run with verbose output: `ansible-playbook site.yml -vvv`
3. Try SSH manually with the same user and key: `ssh -i ~/.ssh/id_rsa user@host`

## Fixes
- Wrong user or key: set `ansible_user` and `ansible_ssh_private_key_file` in the inventory.
- Host key prompt blocks automation: connect once manually, or set `host_key_checking = False` in ansible.cfg (labs only).
- For the local machine use `ansible_connection=local` instead of SSH.
- "python not found" on the target: set `ansible_python_interpreter`.
