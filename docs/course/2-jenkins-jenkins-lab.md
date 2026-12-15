# Jenkins Lab (course material, Jenkins)

Source: 2_Jenkins/Jenkins_Lab.pptx

## Slide 1: Software Product Engineering Management
- Software Product Engineering Management
- Jenkins and CI/CD Pipeline Demo

## Slide 3: Jenkins Installation Guide on Ubuntu 22.04 LTS
- Update the System
- sudo apt update
- sudo apt upgrade –y
- Install Java 17
- sudo apt install -y openjdk-17-jdk
- java –version
- Add Jenkins Repository
- Add Jenkins GPG Key: curl -fsSL https://pkg.jenkins.io/debian-stable/jenkins.io-2023.key | sudo tee /usr/share/keyrings/jenkins-keyring.asc > /dev/null
- Add Repository: echo "deb [signed-by=/usr/share/keyrings/jenkins-keyring.asc] https://pkg.jenkins.io/debian-stable binary/" | sudo tee /etc/apt/sources.list.d/jenkins.list > /dev/null
- Update Package List: sudo apt updatePurpose:

## Slide 4: Jenkins Installation Guide on Ubuntu 22.04 LTS
- Install Jenkins
- sudo apt install -y Jenkins
- Start and Enable Jenkins
- Start Jenkins: sudo systemctl start Jenkins
- Enable Jenkins to Start on Boot: sudo systemctl enable Jenkins
- Check Jenkins Status: sudo systemctl status Jenkins
- Access JenkinsSteps:
- Open a Browser and Navigate to: http://<server-ip>:8080
- Retrieve Initial Admin Password: sudo cat /var/lib/jenkins/secrets/initialAdminPassword
- Follow the Setup Wizard: Paste the password.
- Install suggested plugins.
- Create an admin user.
- Complete Jenkins setup and access the dashboard.

## Slide 12: Dashboard – Various Options
- Notes: Lockable resources such as printers, phones, computers, etc. that can be used by builds. If a build requires a resource which is already locked, it will wait for the resource to be free.

## Slide 13: Select New Item
- Notes: Multi-configuration projects, allow you to run the same build with different input parameters. Folders: Jenkins provides the ability to organize jobs into a hierarchical manner with the Folders Plugin. This allows us to manage the jobs much like how we are using files on a file system. Folders can also be used to manage permissions on a per folder basis to ease security administration. If your organization utilizes GitHub Organizations any time a developer creates a new repository with a Jenkinsfile, Jenkins will automatically detect it and create a Multibranch Pipeline project for it.

## Slide 15: Jenkins Plugin Manager – Advanced
- Notes: If you are behind the proxy environment, then you must configure your proxy settings in Jenkins to download and install any plugins.

## Slide 16: Understand How to Create Jobs in Jenkins
- Understand How to Create Jobs in Jenkins

## Slide 18: Jenkins Workspace
- Jenkins home directory:
- ubuntu@ip-172-31-81-117:~$ sudo su - jenkins
- jenkins@ip-172-31-81-117:~$ pwd
- /var/lib/jenkins
- jenkins@ip-172-31-81-117:~$
- Jenkins home directory: /var/lib/jenkins
- It contains the details of the Jenkins server configuration, which is used to configure in the Manage Jenkins. The core configuration files are stored in config.xml.
- It contains two important subdirectories: jobs and workspace.
- Jobs directory contains configuration details of the build job in config.xml file.
- Jenkins builds the given project in the workspace directory. Each project has its own directory in the workspace.

## Slide 21: Example: HelloWorld Python Program
- #! /usr/bin/python3
- # This Python Program will print Hello World...
- print ("Hello World...\n")

## Slide 28: Parameterized Project
- Step1. Create a freestyle project: calculator parameterized
- Step 2. Develop a simple calculator shell program in the default workspace
- Step 3. During execution, you can choose the a, b and choice through Jenkins ‘This project is parameterized’ option

## Slide 29: Enter the First and Second Parameters
- Notes: Boolean: true or false Choice: a pre-defined set of strings from which a user can pick a value Credentials: a pre-defined Jenkins credential File: the full path to a file on the filesystem Multi-line String: same as String, but allows newline characters Password: similar to the Credentials type, but allows us to pass a plain text parameter specific to the job or pipeline Run: an absolute URL to a single run of another job String: any combination of characters and numbers

## Slide 40: Job Chaining in Jenkins
- Create 3 Jobs:
- Job1: CPU INFORMATION
- Job2: RAM INFORMATION
- Job3: DISK INFORMATION
- Job2 will start after Job1 build is successful
- Job3 will start after job2 build is successful

## Slide 50: Introduction
- So far, We have seen how to Trigger build remotely and build after other projects are built (chains of Jenkins job).
- Build periodically – You can trigger the jobs periodically with crontab time format.
- In this section, let’s see how to GitHub hook trigger for GitScm polling and Poll SCM.
- First we need to integrate with GitHub repository.
- Next, Install Git Plugin.

## Slide 52: Poll SCM
- Poll Source Code Management (SCM) vs Build Periodically
- Build Periodically: Jenkins builds periodically even if there are no changes in the project.
- Poll SCM: Jenkins builds periodically only if any new changes are made in the project.
- Poll SCM
- * * * * * - for every minute, Jenkins polls periodically the GitHub to check whether any new commits were made.
- If there are any changes pushed since the last build, then Jenkins automatically builds the project.

## Slide 55: Enable Git
- Select Git in the Source Code Management and enter GitHub URL in the given Repository URL option.

## Slide 66: Ngrok Installation
- Ngrok Installation
- sudo tar xvzf ~/Downloads/ngrok-stable-linux-amd64.tgz -C /usr/local/bin
- Sign up in https://ngrok.com/
- Download ngrok from: https://bin.equinox.io/c/4VmDzA7iaHb/ngrok-stable-linux-amd64.tgz
- Then extract ngrok from the terminal: $sudo tar xvzf ~/Downloads/ngrok-stable-linux-amd64.tgz -C /usr/local/bin
- Copy Authtoken from: https://dashboard.ngrok.com/get-started/your-authtoken
- Add Authtoken: $ngrok authtoken <token>
- Execute $ngrok http 8080; copy the public ip address for your local host.

## Slide 68: Webhook Configuration -GitHub
- copy
- Create Webhook from Github repository
- Secret Text

## Slide 69: Webhook Configuration -GitHub
- Copied from ngrok public IP address
- Copy from personal access tokens from webhook configuration - GitHub

## Slide 70: GitHub Server Configuration –Jenkins Dashboard
- ngrok public IP address
- Copy from personal access tokens from webhook configuration - GitHub

## Slide 71: GitSCM Polling
- Jenkins Dashboard
- Secret Text
- Public IP
- GitHub
- Webhook
- Secret Text
- Public IP
- Ngrok
- Public IP
- Secret Text

## Slide 73: Jenkins Email Notification Configuration
- If build failed or the build status changed from failed to success, then Jenkins has a provision to send an email notification to the given recipients.
- Install Email Extension Plugin and Mailer Plugin

## Slide 75: Email Configuration Setup
- Notes: The Simple Mail Transfer Protocol is an internet standard communication protocol for electronic mail transmission.

## Slide 76: Email Configuration Setup
- Password is copied from google app password.
- Notes: Transport Layer Security (TLS) is the successor protocol to Secure Socket Layer (SSL). TLS is an improved version of SSL. It works in much the same way as the SSL, using encryption to protect the transfer of data and information. The two terms are often used interchangeably in the industry although SSL is still widely used. UTF-8 is a variable-width character encoding used for electronic communication. Defined by the Unicode Standard, the name is derived from Unicode Transformation Format – 8-bit.

## Slide 78: Configure Jenkins email notification with gmail
- Configure Jenkins email notification with gmail
- Select
- Select
- Copy and past it in Jenkins email configuration setup

## Slide 83: Understand How to Manage Users in Jenkins
- Understand How to Manage Users in Jenkins

## Slide 84: Role-Based Authentication Strategy
- Used to add a new role-based mechanism to manage users’ permission
- Roles can be assigned to users and user groups
- Global Roles: Admin, Developer, Tester, QA and Anonymous
- Allow to set permission: Agent, Job, Run, View and SCM
- Project/Item roles: Allow additional access control for each project separately in the Project configuration screen and give access control to specific user to access only the specified projects
- Agent roles: Set node-related permissions

## Slide 86: Demo
- Create two users: Developer and Tester
- Configure Global Security: Enable Role-based Authentication strategy
- Manage and Assign roles:
- Manage roles: Create a Global Roles - add ProjectMember and enable only required access
- Item roles: Create two roles - Developer and Tester. Enable all the options.
- Manage and Assign roles: Add Developer and Tester as ProjectMember
- Item roles: Developer and Tester users should be assigned to Developer and Tester roles, respectively. Set pattern as Prog.* for Developer and Test.* for Tester
- Create two projects: Program1 and TestProject1
- Login as Developer or Tester and view/build/create/delete the Projects

## Slide 90: Manage and Assign Roles
- Handle permissions by creating roles and assigning them to users/groups

## Slide 91: Manage Roles
- Add ProjectMember role in Global roles and enable required permissions
- Add Developer and Tester roles and set pattern as Prog.* for Developer and Test.* for Tester.

## Slide 94: Login as Developer and View the Dashboard
- Developer can view only the jobs started with Prog.*
- Developer can build the available Job.
- Developer can create a new development job, but the job name should starts with Prog.
- Developer cannot see: Tester projects, configure the system and manage plugin.

## Slide 95: Login as Tester and View the Dashboard
- Tester can view only the jobs started with Test.*
- Tester can build the available Job
- Tester can create a new test job, but the job name should starts with Test.
- Tester cannot see: Developer projects, configure the system and manage plugin

## Slide 98: Host Setup
- Host Setup
- From Host:
- #sudo su - jenkins
- #ssh-keygen
- #ls .ssh/; id_rsa id_rsa.pub
- Docker Setup:
- #sudo apt-get install docker.io
- #sudo service docker status
- #sudo docker pull ubuntu
- #sudo docker run --it --name Jenkins_Agent ubuntu /bin/bash
- In the browser: Manage Jenkins -> Manage Credentials -> click global -> click Add Credentials -> for Kind -select ssh username with private key and enter the details.
- ID: Master_Jenkins_Private_key
- Description: Jenkins Master Private Key to Add Multiple Agents
- Username: jenkins
- Private Key -> Enter Directly ->copy and paste id_rsa from the server (/var/lib/jenkins/.ssh/id_rsa)
- Notes: "GnuPG uses public-key cryptography so that users may communicate securely. In a public-key system, each user has a pair of keys consisting of a private key and a public key. A user's private key is kept secret; it need never be revealed. The public key may be given to anyone with whom the user wants to communicate."

## Slide 101: Docker Configuration
- Inside the container:
- #adduser jenkins
- #usermod -aG sudo jenkins
- #apt-get update
- #apt-get install sudo
- #su - jenkins
- ssh server configuration
- #sudo apt-get install openssh-server
- #sudo service ssh restart
- #service ssh status
- #sudo apt install openjdk-11-jdk
- #java --version
- From Host:
- #ssh-copy-id jenkins@172.17.0.2
- To Check Docker container:
- #cat /home/jenkins/.ssh/authorized_keys
- It should be same as: id_rsa.pub in host.

## Slide 102: Copy Authorized Keys From Host to Container
- Copy Authorized Keys From Host to Container
- In the Host: ssh-copy-id jenkins@172.17.0.2
- Check the copied authorized_keys in the container

## Slide 113: Git Clone, Build and Test a Python Script
- pipeline {
- agent any
- stages {
- stage('Clone Git') { /*you can also specify git location */
- steps {
- git 'https://github.com/BThangaraju/Jenkins.git'
- }
- }
- stage('Build Code') {
- steps {
- sh "chmod u+x Prog1.py"
- sh "./Prog1.py"
- }
- }
- stage('Test Code') {
- steps {
- sh "chmod u+x Test.py"
- sh "./Test.py"
- }
- }
- }
- }
- You can execute any commands for example:
- You can compile and execute a.c
- sh “gcc a.c”
- sh “./a.out”

## Slide 116: Dockerfile
- FROM ubuntu:latest
- # Install dos2unix utility
- RUN apt-get update && apt-get install -y dos2unix
- # Set the working directory
- WORKDIR /app
- # Copy the calculator.sh script into the container
- COPY calculator.sh /app/calculator.sh
- # Convert line endings to Unix-style
- RUN dos2unix /app/calculator.sh
- # Ensure the script has execute permissions
- RUN chmod +x /app/calculator.sh
- # Set the default command to execute calculator.sh
- CMD ["bash", "/app/calculator.sh"]

## Slide 117: calculator.sh
- # !/bin/bash
- # A simple calculator shell program
- echo "1. Addition"
- echo "2. Subtraction"
- echo "3. Multiplication"
- echo "4. Division"
- echo -n "Enter First Number: "
- read a
- echo -n "Enter Second Number: "
- read b
- echo -n "Enter the Choice: "
- read ch
- case $ch in
- 1) res=`expr $a + $b`
- ;;
- 2) res=`expr $a - $b`
- ;;
- 3) res=`expr $a \* $b`
- ;;
- 4) res=`expr $a / $b`
- ;;
- esac
- echo "Result : $res“

## Slide 118: Ansible
- sudo vim /etc/ansible/ansible.cfg
- Ansible Installation:
- Installing Ansible on a Linux system is a straightforward process. Execute the following command.
- • sudo apt update
- • sudo apt install Ansible
- After the installation is complete, you can verify it by checking the Ansible version:

## Slide 120: Integrate with Jenkins
- Docker Hub Credentials
- Ansible Credentials

## Slide 121: deploy.yml
- ---
- - name: Pull Docker Image from Docker Hub
- hosts: localhost
- remote_user: raju
- become: false
- tasks:
- - name: Pull Docker Image
- docker_image:
- name: "iiitb/calculator"
- source: pull
- register: docker_pull_result
- - name: Display Docker Pull Result
- debug:
- var: docker_pull_result
- - name: Start Docker service
- service:
- name: docker
- state: started
- - name: Running container
- shell: docker run -it -d --name calculator iiitb/calculator
- This Ansible playbook performs several tasks related to Docker:
- Pull Docker Image from Docker Hub: The playbook starts by defining a task to pull a Docker image from Docker Hub. The specified image is "iiitb/calculator.“ The result of the Docker image pull operation is stored in the variable docker_pull_result for later reference.
- Display Docker Pull Result: This task utilizes the Ansible debug module to display the result of the Docker image pull operation. It helps provide insights into whether the image was successfully pulled or if there were any errors.
- Start Docker Service: The playbook includes a task to ensure that the Docker service on the localhost is in the "started" state. This ensures that Docker is running and ready to manage containers.
- Run Docker Container: The final task runs a Docker container named "calculator" based on the previously pulled image ("iiitb/calculator"). The container is started in detached mode (-d), ensuring it runs in the background.
- Overall, this Ansible playbook automates the process of pulling a Docker image, displays the result of the pull operation, ensures the Docker service is running, and starts a Docker container based on the pulled image. It is designed to be executed on the localhost with the specified remote user "raju."

## Slide 122: inventory
- localhost ansible_user=raju ansible_ssh_pass=raju
- The Ansible Inventory file contains information about a single host, "localhost," and includes specific connection details using Ansible variables.
- localhost: This is the name or IP address of the host that Ansible will manage. In this case, it is set to "localhost," indicating that Ansible will be interacting with the local machine.
- ansible_user=raju: This variable specifies the remote user that Ansible should use when connecting to the host. In this example, the remote user is set to "raju." Ansible will use this username to establish the SSH connection to the specified host.
- ansible_ssh_pass=raju: This variable sets the SSH password for the specified remote user ("raju"). It is used for authentication when connecting to the host. However, note that specifying passwords directly in the inventory file is not recommended for security reasons. It's preferable to use SSH keys for authentication.

## Slide 123: jenkinsfile
- pipeline {
- agent any
- environment {
- DOCKER_IMAGE_NAME = 'calculator'
- GITHUB_REPO_URL = 'https://github.com/BThangaraju/calculator.git'
- }
- }
- This Jenkinsfile is a Declarative Pipeline script for Jenkins, which orchestrates the build and deployment process.
- The pipeline block initiates the pipeline definition, indicating that the pipeline can run on any available agent (Jenkins executor).
- The environment block defines environment variables used throughout the pipeline. DOCKER_IMAGE_NAME is set to 'calculator,' and GITHUB_REPO_URL is set to the GitHub repository URL.
- The stages block contains individual stages of the pipeline. Each stage represents a phase in the build and deployment process.

## Slide 124: jenkinsfile
- stages {
- stage('Checkout') {
- steps {
- script {
- // Checkout the code from the GitHub repository
- git branch: 'main', url: "${GITHUB_REPO_URL}"
- }
- }
- }
- The first stage is 'Checkout,' which uses the Git plugin to clone the code from the specified GitHub repository (GITHUB_REPO_URL) and branch ('main').

## Slide 125: jenkinsfile
- stage('Build Docker Image') {
- steps {
- script {
- // Build Docker image
- docker.build("${DOCKER_IMAGE_NAME}", '.')
- }
- }
- }
- The second stage is 'Build Docker Image,' where a Docker image named 'calculator' is built from the code in the current directory ('.').

## Slide 126: jenkinsfile
- stage('Push Docker Images') {
- steps {
- script{
- docker.withRegistry('', 'DockerHubCred') {
- sh 'docker tag calculator iiitb/calculator:latest'
- sh 'docker push iiitb/calculator'
- }
- }
- }
- }
- The third stage is 'Push Docker Images,' responsible for tagging the built Docker image and pushing it to a Docker registry (in this case, Docker Hub). It utilizes Docker credentials ('DockerHubCred') for authentication.

## Slide 127: jenkinsfile
- stage('Run Ansible Playbook') {
- steps {
- script {
- ansiblePlaybook(
- playbook: 'deploy.yml',
- inventory: 'inventory'
- )
- }
- }
- }
- The final stage, 'Run Ansible Playbook,' executes an Ansible playbook ('deploy.yml') using an inventory file ('inventory').

## Slide 128: Running Application
- docker exec -it calculator ./calculator.sh

## Slide 129: Automating CI/CD with Jenkins, Docker, Kubernetes, and Ansible
- Objective: Create a CI/CD pipeline using Jenkins to automate the deployment of a Python-based calculator microservice. The pipeline will handle incremental changes to the application, using Docker for containerization, Kubernetes for orchestration, and Ansible for post-deployment configuration.
- Key Tasks in the Lab
- Clone the GitHub Repository: Clone the repository to understand the project structure: git clone https://github.com/BThangaraju/calculator-microservice.git
- cd calculator-microservice
- Set Up the Jenkins Pipeline:
- Create a Jenkins pipeline job to automate the process.
- Use the Jenkinsfile provided in the repository to configure the pipeline stages:
- Checkout: Pulls the latest code from the GitHub repository.
- Build: Builds a Docker image for the calculator microservice.
- Test: Runs tests inside the container to validate the microservice.
- Push to Docker Hub: Pushes the built Docker image to Docker Hub for sharing.
- Pull from Docker Hub: Downloads the image in the production environment.
- Deploy to Kubernetes: Deploys the microservice to a Kubernetes cluster.
- Ansible Post-Configuration: Uses Ansible to configure and verify the deployed application.

## Slide 130: Automating CI/CD with Jenkins, Docker, Kubernetes, and Ansible
- Set Up Ansible for Post-Deployment Tasks:
- Use Ansible to verify Kubernetes deployments, perform additional configurations, and ensure the application is running as expected.
- Example Ansible tasks:
- Retrieve pod status using kubectl get pods.
- Configure environment-specific variables.
- Perform cleanup tasks post-deployment.
- Test the CI/CD Pipeline:
- Trigger the pipeline from Jenkins.
- Make small incremental changes to the codebase, push them to GitHub, and observe how the pipeline handles the changes seamlessly.
- Validate the outputs of each stage in Jenkins to ensure the pipeline is functioning correctly.
- 5. Verify Deployment:
- Use kubectl commands to check the Kubernetes deployment:
- kubectl get pods
- kubectl get svc
- Access the application via the service URL provided by Kubernetes:
- curl http://<service-url>/add?a=5&b=3

## Slide 131: Automating CI/CD with Jenkins, Docker, Kubernetes, and Ansible
- 6. Lab Goals:
- Understand how to use Jenkins for automating CI/CD pipelines.
- Learn how Docker, Kubernetes, and Ansible work together in a DevOps workflow.
- Automate the deployment of incremental changes using Ansible and Jenkins.
- Outcome: By the end of this lab, you will have a fully automated CI/CD pipeline capable of handling incremental changes, using industry-standard tools like Jenkins, Docker, Kubernetes, and Ansible.
