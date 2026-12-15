# Ansible Lab Exercises (course material, Ansible)

Source: 4_Ansible/Ansible Lab Exercises.docx

## Q1. Ansible Installation and Verification
- Objective:
- Install Ansible on an Ubuntu system and verify its successful installation.
- Tasks:
- Update the system's package index.
- Install the required package for managing PPAs (software-properties-common).
- Add the official Ansible PPA (Personal Package Archive) to the system's repository.
- Install Ansible using the package manager.
- Verify the Ansible installation by checking its version.
- Expected Outcome:
- Ansible is installed successfully, and the version is displayed along with relevant configuration details when the ansible --version command is executed.

## Q2. Create and Run Custom Ansible Inventory for Host Communication
- Objective:
- Set up an Ansible inventory file to define and manage hosts for communication, and verify the setup using Ansible commands.
- Tasks:
- Create an inventory file named inventory.ini in your Ansible directory (e.g., /home/<user>/ansible/).
- Add a group named [myhosts] in the inventory file and specify the IP addresses or FQDN of the host system along with their SSH user credentials.
- Verify the inventory setup by listing the host using the Ansible command.
- Ping the myhosts group using Ansible to ensure communication between the host VM and defined systems.
- Expected Outcome:
- The inventory file is correctly configured, and all defined hosts are listed successfully.
- Ansible ping command confirms communication between the host VM and the specified systems in the inventory.

## Q3. Create and Run Custom Ansible Inventory for Container as a Client System
- Objective:
- Set up an Ansible inventory file to define and manage a Docker container as a client system, and verify communication from the host system using Ansible commands.
- Tasks:
- Create a Docker Container:
- Launch a Docker container with SSH enabled and ensure it is running.
- Configure Ansible Inventory:
- Create an inventory file named inventory.ini in your Ansible directory (e.g., /home/<user>/ansible/).
- Add a group named [mycontainers] in the inventory file and specify the container's IP address along with the SSH user credentials.
- Verify Inventory Setup:
- Use the Ansible command to list all hosts in the mycontainers group.
- Test Communication:
- Use the Ansible ping module to verify communication between the host system and the container defined in the inventory file.
- Expected Outcome:
- The inventory file correctly identifies the container as a client system.
- The Ansible ping command confirms successful communication from the host system to the container.

## Q4. Writing and Executing Your First Ansible Playbook
- Objective:
- Learn how to create and execute a simple Ansible playbook to communicate with managed hosts and perform basic tasks.
- Tasks:
- Create an Inventory File:
- Write an inventory.ini file to define the hosts. Include:
- localhost with the Python interpreter path.
- A remote system (e.g., 172.17.0.2) with SSH credentials.
- Write a Playbook:
- Create a playbook named playbook.yml with the following tasks:
- Ping all hosts in the myhosts group to verify connectivity.
- Print a message ("Hello world") on the console using the debug module.
- Run the Playbook:
- Execute the playbook using the Ansible command: ansible-playbook -i inventory.ini playbook.yml
- Verify the Output:
- Ensure the playbook:
- Successfully pings all hosts in the inventory.
- Displays the message "Hello world" in the output.
- Expected Outcome:
- The ping task confirms communication with all hosts.
- The debug task displays "Hello world" as specified in the playbook.
- The play recap section shows ok=3, changed=0, and no errors.

## Q5. Creating and Managing File Types with Ansible Playbook
- Objective:
- Learn how to create and manage different types of files and directories in a specific path using Ansible.
- Tasks:
- Inventory Setup:
- Define an inventory file (inventory.ini) with the following:
- Specify the localhost with the correct Python interpreter.
- Add necessary SSH credentials for localhost.
- Write a Playbook:
- Create a playbook named playbook.yml to perform the following tasks:
- Ensure the directory /home/raju/spm/Ansible/q5/temp exists.
- Create a regular file named regular_file.
- Create a subdirectory named opt inside the specified path.
- Create a character device.
- Create a block device.
- Create a symbolic link to the regular_file.
- Create a hard link to the regular_file.
- Create a FIFO file.
- Execution:
- Run the playbook using the following command: ansible-playbook -i inventory.ini playbook.yml
- Verification:
- Verify that the playbook tasks are successfully executed and the expected files and directories are created at /home/raju/spm/Ansible/q5/temp.
- Use the ls -l command to confirm the presence of the created files and links.
- Expected Outcome:
- The playbook creates the specified file types and directory structure under /home/raju/spm/Ansible/q5/temp.
- The play recap confirms that all tasks are completed successfully with ok=8, changed=7, and no errors.

## Q6. Container Web Server Creation with Ansible
- Objective: Create and configure a container-based web server using Ansible and validate its functionality through a browser.
- Steps to Complete:
- Run a Container: Start a new container to create an isolated environment for the web server.
- Install OpenSSH Server: Set up an OpenSSH server within the container.
- Modify SSH Configuration: Update the SSH configuration in the container to allow root login by editing the sshd_config file and enabling PermitRootLogin yes.
- Start SSH Service: Restart the SSH service and verify its status.
- Establish Communication: Ensure SSH communication between the host and the container.
- Set Up Keys: Generate and copy the SSH public key from the host to the container.
- Install Python: Install Python in the container to enable Ansible execution.
- Create the Inventory File: Write an inventory file (inventory.ini) specifying container details, including IP, SSH credentials, and Python interpreter path.
- Write the Ansible Playbook: Develop a playbook (playbook.yml) to:
- Install Apache2.
- Add custom content to the web server.
- Start the Apache2 service.
- Run the Playbook: Execute the playbook from the host to automate the web server setup.
- Validate the Setup: Access the container's IP through a web browser and verify the displayed content.
- Expected Outcome:Upon accessing the container's IP, the browser should display the message:"Congratulations, your webserver is working..."

## Q7. Demonstrate Variable Types in Ansible
- Objective: Write an Ansible playbook to demonstrate the use of different variable types, including string, numerical, list, dictionary, and boolean variables.
- Instructions:
- Create a playbook named playbook.yml.
- Define the following variable types in the playbook:
- String Variable
- Numerical Variable
- List Variable
- Dictionary Variable
- Boolean Variable
- Use the debug module to display the values of these variables.
- Execute the playbook and observe the output.
- Expected Outcome:The playbook should display all the variable values in the output, demonstrating the use of different variable types in Ansible.

## Q8. Using Ansible Templates
- Create an Ansible playbook that:
- Generates a dynamic configuration file using a Jinja2 template.
- The template should include placeholders for application name, environment, version, and database configurations (host, port, name, user, password).
- Variables for these placeholders should be defined within the playbook.
- Perform the following:
- Create a directory named configurations in the user's home directory on the target host.
- Use the template module to generate the configuration file in the configurations directory.
- Display the contents of the generated configuration file.
- Verify:
- Ensure the configuration file is created with the correct values.
- Confirm the playbook runs successfully without errors.
- Expected Output: A configuration file with all placeholders replaced by the respective values defined in the playbook.

## Q9. Demonstrate Ansible Numerical Loop with Directory Creation
- Create an Ansible playbook that demonstrates the use of a numerical loop. The playbook should create five directories named demo_dir_1 to demo_dir_5 in the given directory using a loop construct.
- Verify the directories are created successfully after running the playbook.

## Q10. Demonstrate Conditionals in Ansible
- Write an Ansible playbook to:
- Check the OS family of the target system.
- Install the vim package if the OS is Debian-based.
- Display a message confirming the installation on Debian systems.
- Print a message skipping the installation for non-Debian systems.
- Execute the playbook on your localhost and verify the conditional behavior based on your OS.

## Q11. Exploring Ansible Facts
- Objective: Learn how to gather and display system information using Ansible facts.
- Task Instructions:
- Create an Inventory File:
- Write an inventory.ini file that lists all the hosts (e.g., localhost) you want to target.
- Write a Playbook:
- Create an Ansible playbook to:
- Gather system facts for the target hosts.
- Display the following system details:
- Operating System Name and Version
- Kernel Version
- Memory Information
- CPU Count
- Hostname
- IP Address
- Execute the Playbook: ansible-playbook -i inventory.ini playbook.yml
- Verify the Output: Check the console output to ensure the gathered facts are displayed correctly.
- Expected Outcome: The playbook should successfully gather and display the required system information for the target hosts.

## Q12. Disk Space Monitoring with Ansible
- Create a playbook to monitor disk usage on a local system.
- Use a shell command to check the disk usage of a specific partition.
- Register the output of the command to a variable.
- Implement a conditional task to display a warning message if the disk usage exceeds 80%.
- Execute the playbook and verify the warning message when the disk usage crosses the threshold.

## Q13. Disk Space Monitoring with Email Alert
- Objective: Create an Ansible playbook to monitor disk space on the localhost. If the disk usage exceeds 80%, send an automated email alert with the current disk usage details.
- Tasks to Perform:
- Write an Ansible playbook with the following functionality:
- Check available disk space using the df command.
- Register the output and evaluate whether the disk usage exceeds 80%.
- If the usage exceeds the threshold, send an email alert using the mail module with:
- SMTP server details.
- Recipient email.
- Warning message containing the disk usage percentage.
- Execute the playbook and test the email alert functionality by modifying disk space to exceed 80% (e.g., by adding dummy files).
- Expected Outcome: The playbook should detect the disk space usage. If usage is above 80%, an email alert with disk usage details should be sent to the specified recipient.

## Q14. Demonstrate ignore_errors in Ansible
- Objective: Create a playbook to demonstrate the use of ignore_errors in Ansible to allow the playbook to continue execution even after a task failure.
- Tasks:
- Attempt to remove a non-existent file and ensure the playbook ignores the error.
- Display a debug message indicating the continuation of the playbook execution.
- Create a directory named example_directory in the /home/raju/spm/Ansible/q14 path.
- Expected Outcome: The playbook should:
- Ignore the error when trying to remove the non-existent file.
- Display the debug message.
- Successfully create the specified directory.

## Q15. Implement Ansible Roles
- Objective: Demonstrate the use of Ansible roles to organize tasks and handlers for managing a service.
- Instructions:
- Create an Ansible role named common to perform the following:
- Install the ntp package.
- Ensure the ntp service is started and enabled.
- Restart the service if required.
- Use the provided directory structure for the role:
- roles/common/tasks/main.yml
- roles/common/handlers/main.yml
- Write a playbook playbook.yml to apply the role on the target host(s).
- Create an inventory file inventory.ini to define the host(s).
- Execute the playbook and verify the following:
- The ntp package is installed.
- The ntp service is running and enabled.
- The handler restarts the service when necessary.

## Q16. Demonstrating Vault Usage with Ansible
- Objective: Securely manage sensitive data using Ansible Vault and demonstrate its usage in a playbook.
- Instructions:
- Create an inventory file with a group named local and include localhost under it.
- Use Ansible Vault to create a secrets.yml file containing a variable for a secret password.
- Write a playbook that:
- Targets the local group.
- Uses the encrypted secrets.yml file for variables.
- Displays the secret password using a debug task.
- Run the playbook with Ansible Vault, ensuring no warnings appear.
- Expected Outcome: The playbook successfully decrypts and displays the secret password without warnings.
- MiniProject:
- 17. Automating Build-Test-Deploy Pipeline Using Ansible
- Objective: Set up an automated CI/CD pipeline using Ansible, where:
- A C program is compiled in the dev container.
- The compiled binary is tested in the test container.
- The tested binary is deployed and executed in the deploy container.

## Task 1: Set Up the Lab Environment
- Install Ansible and Docker on the host machine.
- Create three Docker containers: dev, test, and deploy.
- Enable SSH access in each container.
- Retrieve and note down the IP addresses of the containers.

## Task 2: Create the Ansible Inventory File
- Create inventory.ini to define the target containers.
- Specify the IP addresses, SSH users, and Python interpreter paths.

## Task 3: Write the Ansible Playbook
- Define playbook sections for build, test, and deploy.
- Implement the following:
- Install required packages in the dev container.
- Copy and compile the C source code in the dev container.
- Fetch the compiled binary from the dev container.
- Copy the compiled binary to the test container.
- Copy and execute a test script in the test container.
- Display the test results.
- Copy the tested binary to the deploy container.
- Run the binary in the deploy container and display output.

## Task 4: Write the C Program
- Create hello_world.c inside a specific directory.
- Write a basic "Hello World" program.

## Task 5: Write the Test Script
- Create test_hello_world.sh inside the same directory.
- Implement a test script that runs the compiled binary and verifies the output.

## Task 6: Run the Ansible Playbook
- Execute the playbook using the command: ansible-playbook -i inventory.ini playbook.yml
- Observe the output and verify that the playbook runs successfully.
- Expected Results
- The dev container successfully compiles hello_world.c and generates an executable.
- The test container executes the binary and verifies output correctness.
- The test script prints validation messages for different test cases.
- The deploy container receives the tested binary and runs it successfully.
- The final output displays "Hello World !!!" in the deploy container. Verify Screenshot of successful execution (ansible-playbook output).
