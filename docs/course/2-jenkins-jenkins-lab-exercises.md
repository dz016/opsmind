# Jenkins Lab Exercises (course material, Jenkins)

Source: 2_Jenkins/Jenkins Lab Exercises.docx

## Overview
- List of Jenkins Lab Exercises
- Install and Set Up Jenkins
- Install Jenkins with customized plugins.
- Create an admin user and log in to the Jenkins Dashboard.
- Explore the Jenkins interface and configuration options.
- Freestyle Project and Workspace Exploration
- Create a simple freestyle project and build it manually.
- Check and understand the Jobs and Workspace directories in the /var/lib/jenkins path.
- Parameterized Job with Calculator Script
- Write a simple calculator shell script that performs basic arithmetic operations (add, subtract, multiply, divide).
- Pass parameters to the calculator script through a parameterized Jenkins job and display the results in the build console.
- Remote Job Execution
- Create a simple job and configure it to be built remotely using CLI.
- Trigger the build remotely and observe the results.
- Job Chaining for Resource Monitoring
- Create three jobs:
- Job 1: Fetch system CPU details.
- Job 2: Fetch system memory details.
- Job 3: Fetch disk usage details.
- Use job chaining to execute them sequentially.
- Integrate Git with Jenkins
- Write a simple HelloWorld.py program in Python.
- Integrate Jenkins with your GitHub repository and create a job to fetch the code and build it.
- Build Triggers: Periodic Builds
- Use the HelloWorld.py program and configure a periodic build trigger to execute the job every 5 minutes.
- Build Triggers: Poll SCM
- Configure the same HelloWorld.py job to execute based on SCM polling, checking for code changes every minute.
- GitHub Webhook Trigger
- Set up a GitHub Webhook to trigger the HelloWorld.py job on every push event.

## Overview (continued)
- Email Notifications
- Configure email notifications to alert the team for:
- Job build failures.
- When a job transitions from failure back to success.
- Role-Based Access Control
- Create two users in Jenkins:
- Developer: Can execute only Prog.* jobs.
- Test Engineer: Can execute only Test.* jobs.
- Implement and configure a role-based authentication strategy to enforce these rules.
- Jenkins Distributed Architecture
- Configure a Docker container as a Jenkins agent.
- Implement Jenkins distributed architecture and run builds on the agent node.
- End-to-End Pipeline with Docker and Ansible
- Use the calculator shell script as the application.
- Implement a Jenkins pipeline with the following stages:
- Fetch from GitHub: Clone the GitHub repository.
- Build: Compile and test the calculator program.
- Test: Run unit tests on the calculator program.
- Docker Image: Create a Docker image using a Dockerfile.
- Push to Docker Hub: Push the Docker image to Docker Hub.
- Pull from Docker Hub: Use Ansible to pull the Docker image from Docker Hub.
- Deploy: Use Ansible to deploy the application to the localhost.
- Mini-Project Problem Statement: CI/CD Pipeline for a Calculator Microservice Application with GitHub Webhook Trigger
- Objective: Build and automate the deployment of a Calculator Microservice application using Jenkins. The pipeline should handle the complete CI/CD process, including fetching the code from GitHub, building the Docker image, running tests, deploying to Kubernetes, and notifying the team about the build status.
- Problem Statement: Design and implement a fully automated CI/CD pipeline for the Calculator Microservice application using Jenkins. The pipeline should integrate with GitHub for source code management, Docker for containerization, Ansible for deployment automation, and Kubernetes for application hosting. The pipeline must also support triggering builds automatically through a GitHub Webhook whenever changes are pushed to the repository.

## Overview (continued) (continued)
- Requirements
- GitHub Integration: Clone the Calculator Microservice application from the GitHub repository using the URL:https://github.com/BThangaraju/calculator-microservice.git.
- Build Stage: Use the docker/Dockerfile to build a Docker image for the application. Tag the Docker image as <user name>/calculator-microservice:latest.
- Test Stage: Run unit tests for the Calculator Microservice using pytest inside a Docker container. Ensure that the tests are executed from the /tests directory.
- Push to Docker Hub: Push the built Docker image to Docker Hub using the provided credentials (DockerHubCred).
- Pull from Docker Hub: Use an Ansible playbook (playbook_pull.yml) to pull the Docker image from Docker Hub to the local host.
- Deploy to Kubernetes: Deploy the Calculator Microservice application to a Kubernetes cluster using the provided Kubernetes manifests:
- kubernetes/deployment.yml
- kubernetes/service.yml
- Ensure the deployment and service are validated.
- Post-Configuration: Use Ansible to configure the deployed application and clean up any unnecessary Docker containers and images:
- Remove stopped Docker containers.
- Remove dangling Docker images.
- Test the Application Endpoint: Verify the deployment by accessing the application's endpoint:
- Use the command:
- curl "http://<kubernetes-cluster-ip>:30007/add?a=10&b=20".
- The endpoint should return the correct result of the addition operation.
- GitHub Webhook Trigger: Configure a GitHub webhook to trigger the pipeline automatically on every push event to the repository.

## Overview (continued) (continued) (continued)
- Email Notifications: Configure email notifications to alert the team:
- On build success: Send a "SUCCESS" email with job and build details.
- On build failure: Send a "FAILURE" email with job and build details.
- Workspace Cleanup: Ensure the Jenkins workspace is cleaned up after every build using the cleanWs() function.
- Evaluation Criteria
- Functionality: Does the pipeline execute all the stages successfully (Checkout, Build, Test, Push, Deploy)? Is the application accessible via the Kubernetes service endpoint?
- Automation: Does the pipeline trigger automatically via the GitHub webhook?
- Testing: Are unit tests executed, and do they pass?
- Deployment: Is the application correctly deployed to the Kubernetes cluster?
- Cleanup: Are unnecessary Docker containers and images removed?
- Notifications: Are email notifications sent on build success and failure with correct details?
- By completing this mini-project, you will have a fully automated CI/CD pipeline for a containerized microservice application that demonstrates integration with GitHub, Docker, Ansible, and Kubernetes. This project showcases real-world DevOps practices, including automated builds, testing, deployment, and monitoring.
