# SPE Ansible (course material, Ansible)

Source: 4_Ansible/SPE_Ansible.pptx

## Slide 1: Software Production Engineering
- Software Production Engineering
- Configuration Management

## Slide 2: Introduction
- Introduction
- Key Features
- IaC Two Approaches
- IaC Two Methods
- Ansible: Simplifying Automation and Configuration Management
- Key Features of Ansible
- Ansible Key Components
- Ansible Architecture
- Ansible Installation
- Ansible Example playbooks
- List of a few other popular Configuration Management tools
- Integrate Ansible with Jenkins
- Agenda

## Slide 4: Introduction
- Configuration Management originated in the United States Department of Defense in the 1950s as a technical management discipline for hardware material items and it is now a standard practice in virtually every industry.
- CM is the practice of handling changes systematically so that a system maintains its integrity over time.
- Configuration management is a fundamental practice in modern IT operations that involves systematically handling and maintaining the configuration of software, systems, and infrastructure components.
- It encompasses processes, tools, and techniques aimed at ensuring consistency, accuracy, and control over the configuration of resources throughout their lifecycle.
- This practice is crucial in maintaining stable and reliable IT environments while accommodating changes and updates.

## Slide 5: Introduction
- In the context of Infrastructure as Code (IaC), configuration management plays a pivotal role in automating and standardizing the deployment and management of infrastructure resources.
- IaC refers to the practice of managing and provisioning infrastructure through code and automation rather than manual processes.
- By treating infrastructure as code, organizations can achieve greater agility, scalability, and reliability.
- Configuration management is the process of standardizing resource configurations and enforcing their state across IT infrastructure in an automated manner.

## Slide 6: Introduction
- CM enables OPs to define their infrastructure in code
- Install packages, configure software, start/stop services
- Ensure a state of a machine
- Ensure policies and standards are in place
- Provide history of changes for a system
- Repeatable way of rebuild a system
- Orchestrate a cluster of services together

## Slide 7: Key Features
- Automation of Infrastructure: Infrastructure is consistently set up and configured according to predefined specifications, reducing human error and ensuring repeatability.
- Version Control and Tracking: Infrastructure code is also tracked, allowing teams to revert to previous configurations if issues arise.
- Consistency Across Environments: Infrastructure configurations can be defined in code and applied consistently across different environments, such as development, testing, staging, and production. This eliminates configuration drift and ensures parity between environments.
- Scalability and Reproducibility: Configuration management tools allow organizations to scale infrastructure deployments effortlessly. The same code that provisions resources in a single instance can be used to create identical setups for multiple instances. This reproducibility is critical for managing complex and large-scale systems.

## Slide 8: Key Features
- Change Management: Configuration management facilitates controlled changes to infrastructure. Changes can be tested in a controlled environment before being applied to production. This reduces the risk of downtime and unexpected issues.
- Infrastructure Auditing and Compliance: Configuration management tools provide the capability to audit and assess the state of infrastructure components. This is essential for ensuring compliance with security policies, industry standards, and regulatory requirements.
- Rapid Recovery: In case of failures or incidents, configuration management tools enable rapid recovery by applying pre-defined configurations and restoring services to a known state.

## Slide 9: IaC Two Approaches
- Declarative and Imperative.
- These approaches define how infrastructure is defined, provisioned, and managed using code.
- Declarative Approach (Functional):
- Focus on describing the desired end state of the infrastructure without specifying the exact steps to achieve that state.
- Define what you want the infrastructure to look like, and the IaC tool takes care of determining how to make that happen.
- Giving high-level instructions and letting the system figure out the details.
- Focus on desired outcomes, and abstracts implementation details.

## Slide 10: IaC Two Approaches
- Imperative Approach (Procedural):
- Providing explicit step-by-step instructions on how to achieve the desired infrastructure state.
- Instead of focusing on the outcome, this approach details the exact actions that need to be taken to create, modify, or delete resources.
- Less common in IaC, suitable when you need fine-grained control over the sequence of actions.

## Slide 11: IaC Two Methods
- PUSH and PULL methods are two distinct approaches for managing and propagating changes to infrastructure configurations across environments.
- Determine how updates to the infrastructure code are applied to the actual resources.
- 'Push' Method:
- Initiating changes from a central control point, typically a central IaC server.
- When changes are made to the infrastructure code, they are 'pushed' to the target environment. Example: triggering a deployment or provisioning process that applies the updated code to the target resources.
- Suitable for scenarios where there's a need for centralized control over updates.
- Commonly used in continuous integration and deployment (CI/CD) pipelines.

## Slide 12: Pull Method
- Target resources periodically checking for updates.
- The resources 'pull' the updated configuration from a configuration management server.
- Associated with the concept of 'self-healing' infrastructure, where resources autonomously ensure they are up-to-date with the latest configurations.
- Suited for dynamic and distributed environments where resources might be spread across different locations.

## Slide 13: Benefits
- With CM, you can empower developers in Infrastructure as code.
- It helps developers to get better understanding of what sort of infrastructure their applications need.
- Increased ability to add new nodes in minutes to keep up with peaks or when system load is heavy.
- Eliminate nearly all manual infrastructure management to significantly reduce management time and costs.
- Ensure maximum system consistency with "infrastructure as code“.
- Improve business agility with model for reuse.

## Slide 14: CM Workflow
- Tasks
- Playbooks
- Playbook 1
- Playbook 2
- Playbook 3
- Playbook 4
- ..Playbook n

## Slide 15: CM Tools Vs Platform
- CM Tools Vs Platform
-  | PLATFORM |  |  |  |  |  | 
- CM Tools | AIX | *BSD | HP-UX | Linux | OS X | Solaris | Windows
- Bcfg2 | No | Yes | No | Yes | No | Yes | No
- STAF | Yes | Yes | Yes | Yes | Yes | Yes | Yes
- Spacewalk | No | No | No | Yes | No | Yes | No
- Salt | Yes | Yes | No | Yes | Yes | Yes | Yes
- Chef | Yes | Yes | Yes | Yes | Yes | Yes | Yes
- CFEngine | Yes | Yes | Yes | Yes | No | Yes | Yes
- Ansible | Yes | Yes | Yes | Yes | Yes | Yes | Yes
- Synctool | Yes | Yes | Yes | Yes | Yes | Yes | Yes
- Rudder | Yes | No | No | Yes | No | No | Yes
- PIKT | Yes | Yes | Yes | Yes | Yes | Yes | No
- Puppet | Yes | Yes | Yes | Yes | Yes | Yes | Yes
- ISconf | Yes | Yes | Yes | Yes | Yes | Yes | No
- OCS | Yes | Yes | Yes | Yes | Yes | Yes | Yes
- Radmind | Yes | Yes | No | Yes | Yes | Yes | Yes
- SmartFrog | No | No | Yes | Yes | Yes | Yes | Yes
- Quattor | No | No | No | Yes | No | Yes | No
- OPSI | No | No | No | Yes | No | No | Yes
- Rex | No | Yes | No | Yes | Yes | Yes | Yes
- cdist | No | Yes | No | Yes | Yes | No | No
- Vagrant | No | No | No | Yes | Yes | No | Yes
- Juju | No | No | No | Yes | No | No | Yes

## Slide 17: Introduction
- Ansible is an open-source automation and configuration management tool that has emerged as a powerful solution for simplifying IT operations, orchestrating workflows, and managing infrastructure as code.
- Developed by Red Hat, Ansible offers a streamlined approach to automating complex tasks, from software provisioning and configuration management to application deployment and orchestration.
- In the Ender’s Game novel, the term "ansible" is used to describe a faster-than-light communication system that allows characters to communicate instantaneously across vast distances in space.
- In the context of the Ansible automation tool, the name reflects the tool's purpose and philosophy.
- Ansible aims to enable efficient and instant communication and coordination among various components of IT infrastructure.

## Slide 18: Key Features
- Agentless Architecture: Doesn't require any additional software to be installed on the target systems.
- Declarative Language: Focuses on the "what" rather than the "how," making configurations more understandable and less error-prone.
- Human-Readable Playbooks: Ansible playbooks are written in YAML, a human-readable and easy-to-learn markup language. This makes it accessible to both developers and operations teams, facilitating collaboration.
- Idempotent Operations: Ansible promotes idempotence, which means applying the same configuration multiple times results in the same outcome. This ensures consistency and prevents unintended changes.

## Slide 19: Key Features
- Wide Range of Modules: Ansible provides a rich library of modules that cover various tasks, from server provisioning and package installation to cloud resource management and network configuration.
- Orchestration Capabilities: Ansible can orchestrate complex tasks and workflows across multiple systems, coordinating actions based on dependencies and conditions.
- Community-Driven: Ansible has a thriving open-source community that contributes to the development of modules, playbooks, and plugins. This results in a growing ecosystem of resources.
- Integration with DevOps Tools: Ansible seamlessly integrates with popular DevOps tools, enabling end-to-end automation pipelines and continuous deployment practices.

## Slide 20: Ansible Key Components
- Ansible consists of several key components and modules that work together to enable automation and configuration management.
- These components collectively facilitate the creation of playbooks and the execution of tasks on managed nodes.

## Slide 21: Ansible Key Components - Modules
- Ansible modules are standalone units of code responsible for performing specific tasks on managed nodes.
- Modules can manage system components, deploy applications, interact with cloud services, and more. There are over a thousand built-in modules that cover a wide range of operations.
- Some common module categories:
- System modules (e.g., user, file, service)
- Package management modules (e.g., yum, apt, pip)
- Cloud modules (e.g., AWS, Azure, GCP)
- Network modules (e.g., ios_command, nxos_command)
- Database modules (e.g., postgresql_user, mysql_db)
- Complete List of Modules: https://docs.ansible.com/ansible/latest/collections/ansible/builtin/index.html#plugins-in-ansible-builtin

## Slide 22: Ansible Key Components
- Playbooks are YAML files that define a series of tasks, along with the desired state and conditions.
- Playbooks combine modules to automate complex workflows and configurations. They provide a structured way to describe the steps required to achieve a specific outcome.
- Tasks are individual actions or operations performed by modules.
- Tasks within a playbook define what needs to be accomplished, such as installing a package, restarting a service, or copying a file.
- Inventories are files that list the hosts (managed nodes) and group them into categories.
- This categorization allows for easier management of resources and targeted execution of tasks on specific groups.
- Roles are a way to organize playbooks and tasks into reusable and shareable components.
- Roles encapsulate related tasks, variables, and files into a directory structure, making it easier to structure and manage automation code.

## Slide 23: Ansible Key Components
- Variables allow you to define dynamic values that can be used across playbooks and tasks. They enhance flexibility and enable parameterization of configurations.
- Templates are used to generate configuration files or other textual content with dynamic variables. Templates facilitate the creation of consistent configuration files tailored to different environments.
- Handlers are tasks that are only executed when triggered by another task. They are often used to perform actions like restarting services after a configuration change.
- Facts are pieces of information about managed nodes that Ansible collects before executing tasks. These facts are automatically gathered and can be used as variables in playbooks.
- Vault is used to encrypt sensitive data such as passwords, API keys, and other secrets. It provides a secure way to store and manage confidential information within playbooks.

## Slide 24: API
- An API (Application Programming Interface) refers to a set of well-defined methods and protocols that allow external applications, tools, or systems to interact with Ansible's components and functionalities.
- The Ansible API enables programmatic access to various aspects of Ansible, allowing users to automate and integrate Ansible into their existing workflows, applications, and processes.
- The Ansible API is exposed through a RESTful interface, which means that requests are made using HTTP methods (such as GET, POST, PUT, DELETE) and responses are returned in a structured format, often in JSON.
- This allows for easy integration with a wide range of programming languages and platforms.

## Slide 25: API
- The Ansible API provides a way for external applications to perform tasks such as:
- Triggering Playbooks: External systems can use the API to start the execution of Ansible playbooks. This is particularly useful for integrating Ansible into Continuous Integration/Continuous Deployment (CI/CD) pipelines.
- Managing Inventories: The API allows for the dynamic manipulation of inventory data. This means that you can update the list of managed nodes and their groupings programmatically.
- Fetching Facts: External applications can retrieve system facts from managed nodes using the API. This can be useful for collecting data about the infrastructure for monitoring or reporting purposes.

## Slide 26: API
- Retrieving Playbook Outputs: The API can be used to obtain output data and results from playbook executions. This information can be utilized for reporting, analysis, and tracking changes made during automation.
- Automation and Orchestration: The API enables orchestration of Ansible tasks alongside tasks performed by other tools and systems, creating complex automation workflows.
- Custom Integrations: Organizations can build custom integrations between Ansible and their existing tools, services, or monitoring systems using the API.
- Using the Ansible API, users can extend Ansible's capabilities beyond its standard command-line interface and graphical user interfaces.
- This flexibility empowers organizations to create tailored automation solutions that fit their specific needs, enhance operational efficiency, and integrate Ansible seamlessly into their existing ecosystem of tools and processes.

## Slide 27: Ansible Architecture
- DB
- Notes: Ansible-cmdb takes the output of Ansible's fact gathering and converts it into a static HTML overview page (and other things) containing system configuration information. It supports multiple types of output (html, csv, sql, etc) and extending information gathered by Ansible with custom data. For each host it also shows the groups, host variables, custom variables and machine-local facts.

## Slide 28: Ansible Installation
- sudo apt update
- sudo apt install ansible
- After the installation is complete, you can verify it by checking the Ansible version:

## Slide 29: Inventory
- Create a file named inventory.ini in your ansible (/home/raju/ansible) directory
- Add a new [myhosts] group to the inventory.ini file and specify the IP address or fully qualified domain name (FQDN) of each host system.
- Verify your inventory by executing: ansible-inventory -i inventory.ini --list

## Slide 31: Introduction
- Ping the myhosts group in your inventory: ansible myhosts -m ping -i inventory.ini
- Notes: The ping module will test if you have valid credentials for connecting to the nodes defined in your inventory file, in addition to testing if Ansible is able to run Python scripts on the remote server. A pong reply back means Ansible is ready to run commands and playbooks on that node.

## Slide 32: What is ini?
- The "ini" in inventory.ini refers to the fact that the file is written in the INI (Initialization) file format.
- INI files are simple and widely used configuration file formats with a basic structure of sections and key-value pairs.
- Sections: In an INI file, hosts are typically organized into sections. Each section starts with a header enclosed in square brackets (‘[]’). The default section is ‘[all]’, which includes all hosts defined in the inventory.
- Key-Value Pairs: Inside each section, you define hosts and associated variables using key-value pairs. Common variables include ansible_host (IP address or hostname), ansible_user (remote user), and others.

## Slide 33: Playbook
- Create a file named playbook.yml
- Run your playbook: ansible-playbook -i inventory.ini playbook.yml
- To Check playbook syntax: ansible-playbook --syntax-check playbook.yml

## Slide 38: Playbook Examples
- $ansible-playbook playbook_06.yml -i inventory.ini --extra-vars "ansible_sudo_pass=raju"

## Slide 39: Container Web Server Creation
- Run a Container: Start a container to create an isolated environment.
- Install OpenSSH Server: Install the OpenSSH server within the container.
- Modify SSH Configuration File: Navigate to the /etc/ssh/sshd_config file within the container. Locate line number 33 and change the entry from "#PermitRootLogin prohibit-password" to "PermitRootLogin yes" within the sshd_config file.
- Start SSH Service: Activate the SSH service within the container.
- Verify Communication: Ensure proper communication between the host and the container.
- Copy SSH Public Key: Transfer the SSH public key from the host to the container.
- Install Python: Install Python within the container and execute the command 'apt update' to update the package.
- Run Playbook from Host: Execute the Ansible playbook from the host to configure the container.
- Check Browser Content: Access the container's IP address through a web browser and verify the displayed content.

## Slide 40: Container Web Server Creation
- $ansible-playbook -i inventory.ini sample.yml
- Inventory.ini
- Sample.yml

## Slide 44: Templates
- In Ansible, templates are used to dynamically generate configuration files by incorporating variables and expressions. Here's an example of using templates in an Ansible playbook:
- Let's assume you have a template file named template.conf.j2:
- Ansible playbook (playbook.yml) that uses this template
- The vars section defines a variable named name with the value “Software Production Engineering"
- The tasks section contains a task named "Create Configuration File from Template" that uses the template module.
- The template module is used to render the Jinja2 template (template.conf.j2) and create the configuration file (./config.conf) on the target machine.
- The src parameter specifies the path to the template file.
- The dest parameter specifies the path and filename for the generated configuration file.

## Slide 45: Templates
- After execution, the content of the generated config.conf file will be:
- Jinja2 is a modern and designer-friendly templating engine for Python programming language. It is widely used in web development frameworks such as Flask and Django, as well as in configuration management tools like Ansible. Key features of Jinja2 templates include:
- Template Syntax: Jinja2 uses a syntax that is similar to Python, making it easy for developers familiar with Python to use and understand. It includes template tags, expressions, and control structures.
- Dynamic Content: With Jinja2, you can embed dynamic content within templates. Variables, expressions, and control statements allow you to create templates that adapt to different data.
- Conditionals and Loops: Jinja2 supports conditional statements (if, elif, else) and loop structures (for, while), enabling you to create templates that handle different scenarios and iterate over data.
- {{ ... }} denotes expressions that will be replaced with actual values.
- {% ... %} denotes control structures, such as conditional statements.

## Slide 46: Playbook with Conditionals
- The vars section defines a variable named is_production_environment with the value true.
- The tasks section contains three tasks:
- The first task uses the debug module to display a message based on the value of is_production_environment. It uses a Jinja2 expression with the if-else construct.
- The second task installs production packages if is_production_environment is true. The when condition is used to selectively execute the task.
- The third task installs development packages if is_production_environment is not true.

## Slide 47: Handlers
- Handlers are a way to trigger actions based on changes made during a playbook run.
- Handlers are typically used to restart services or perform other tasks only if changes occurred that require such actions.
- The tasks section contains a task that ensures a configuration file (config_template.conf) is present on the target machine. If the file is copied, it triggers a notification to the handler named "Restart My App Service.“
- The handlers section defines the handler named "Restart My App Service." This handler uses the service module to restart the "myapp" service if it is triggered.
- In this example, the handler is triggered only if the configuration file is copied, and it restarts the "myapp" service. Handlers are executed at the end of the playbook run after all tasks have been processed. If multiple tasks trigger the same handler, it is only run once.
- Handlers provide a way to react to changes in the system and perform specific actions. Customize the playbook and handler according to your specific requirements.

## Slide 48: Facts
- gather_facts parameter in a playbook controls whether Ansible should collect information about the target hosts before executing tasks.
- When gather_facts is set to true, Ansible collects system information (facts) from the target hosts and makes this information available as variables for use in the playbook.
- This playbook will print the complete list of Ansible facts gathered from the target system.
- The output will include information about the operating system, hardware, network, and other details about the system.

## Slide 49: Facts
- Ansible, facts represent information about the target system gathered during the initial connection.
- These facts are then available for use in playbook.
- We can use facts to conditionally execute tasks based on the characteristics of the target system.

## Slide 50: Roles
- Roles provide a way to organize and reuse tasks, handlers, and other files in a structured manner.
- Roles can be included in playbooks to keep your playbook structure clean and modular.
- Example:
- Create a directory structure of “/home/raju/ansible/example/" includes a "roles" directory containing a "common" role with tasks and handlers organized in their respective subdirectories, along with a "playbook.yml" file.
- Inside the roles/common/tasks/main.yml file, define the tasks for the role.
- In the roles/common/handlers/main.yml file, define handlers needed by the role.
- Create a Playbook as playbook.yml file, use the roles.
- This playbook will include the common role, which, in turn, will execute the tasks and handlers defined in the roles/common/tasks/main.yml and roles/common/handlers/main.yml files.
- We can add more roles, organize tasks, and reuse them across different playbooks for improved maintainability and scalability.

## Slide 51: NTP
- NTP stands for Network Time Protocol. It is a networking protocol used to synchronize the clocks of computers and other devices on a network.
- The primary purpose of NTP is to ensure that the clocks on different systems are synchronized to a common time, reducing clock discrepancies and providing accurate time information across a network.
- NTP uses a set of algorithms and protocols to calculate and adjust the time differences between devices.
- The protocol is designed to handle network delays and jitter, ensuring accurate time synchronization even in the presence of variable network conditions.
- Accurate time synchronization is essential for various applications, including distributed computing, financial transactions, log management, and security protocols that rely on precise timing.
- NTP is widely used in computer networks and the Internet to maintain synchronized clocks across a diverse range of devices and systems.

## Slide 54: Vault
- Ansible Vault is used to encrypt the password in your inventory file.
- Create an encrypted variable file using ansible-vault create: ansible-vault create my_vault.yml
- Inside the editor, define your password. For example: ansible_ssh_pass: mypassword
- Save and close the editor.
- Update the inventory file to reference the encrypted variable file:
- [myhosts]
- localhost ansible_ssh_user=user ansible_ssh_pass=@my_vault.yml
- When running the playbook, use the --ask-vault-pass option to provide the vault password:
- ansible-playbook --inventory=inventory.ini --ask-vault-pass playbook.yml
- Now the password is stored in an encrypted variable file, and you need to provide the vault password during playbook execution.

## Slide 55: Register
- register keyword is used to capture the output of a task and store it in a variable.
- You can then use this variable in subsequent tasks.
- The first task uses the command module to execute the echo command and capture its output using register: command_output.
- The second task uses the debug module to display the captured output stored in the command_output variable.

## Slide 56: Ignore_errors
- ignore_errors keyword allows you to continue with the playbook execution even if a task fails. This can be useful in scenarios where a task might fail, but you want the playbook to continue running.
- The first task attempts to remove a non-existent file using the command module, and ignore_errors: yes is used to continue with the playbook execution even if the command fails.
- The second task uses the debug module to display a message. This task will run regardless of whether the previous task succeeded or failed.

## Slide 57: Ignore_errors
- ignore_errors keyword allows you to continue with the playbook execution even if a task fails. This can be useful in scenarios where a task might fail, but you want the playbook to continue running.
- The first task attempts to remove a non-existent file using the command module, and ignore_errors: yes is used to continue with the playbook execution even if the command fails.
- The second task uses the debug module to display a message. This task will run regardless of whether the previous task succeeded or failed.

## Slide 58: loop
- The numbers variable is defined as a list of numbers.
- The task uses the debug module to calculate and display the square of each number.
- The loop keyword iterates over the list.
