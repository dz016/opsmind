# SPE Module5 Kubernetes (course material, Kubernetes)

Source: 5_Kubernetes/SPE_Module5_Kubernetes.pptx

## Slide 1: Software Production Engineering
- Software Production Engineering
- Kubernetes

## Slide 2: Module 1: Introduction to Kubernetes
- Module 1: Introduction to Kubernetes
- Introduction of Orchestration Tools
- Key Features of Kubernetes
- Kubernetes Architecture
- Kubernetes Components

## Slide 3: Introduction of Orchestration Tools
- Orchestration tools automate the deployment, scaling, and management of containerized applications.
- The name "Kubernetes" originates from Greek and refers to a concept related to steering, piloting, or navigating a ship or vessel. Its name reflects the idea of guiding and controlling the deployment and scaling of applications in a dynamic and automated manner.
- Kubernetes, commonly abbreviated as K8s (numeronym), is an open-source container orchestration platform for automating the deployment, scaling, and management of containerized applications.
- It was originally developed by Google and is now maintained by the Cloud Native Computing Foundation (CNCF).

## Slide 4: Key Features of Kubernetes
- Kubernetes is a powerful container orchestration platform with a rich set of features that facilitate the deployment, scaling, and management of containerized applications.
- 1. Container Orchestration
- Manages the deployment, scaling, and operation of application containers.
- Provides a unified platform for automating the distribution and orchestration of containerized workloads.
- 2. Auto Scaling
- Automatically adjusts the number of running containers based on application demand.
- Ensures optimal resource utilization and responsiveness to changing workloads.

## Slide 5: Key Features of Kubernetes
- 3. Service Discovery and Load Balancing
- Facilitates communication between microservices by providing a DNS (Domain Name System) for service discovery.
- Distributes network traffic across multiple instances of a service to ensure high availability and efficient use of resources.
- 4. Rolling Updates and Rollbacks
- Supports the seamless deployment of updates to applications without downtime.
- Allows for easy rollback to a previous version in case of issues with the new release.
- 5. Self-healing
- Monitors the health of containers and automatically replaces or reschedules failed containers.
- Enhances application reliability by responding to failures without manual intervention.

## Slide 6: Key Features of Kubernetes
- 6. Declarative Configuration
- Allows users to describe the desired state of their applications and infrastructure.
- Kubernetes works to reconcile the current state with the declared desired state.
- 7. Secrets and Configuration Management
- Manages sensitive information such as API keys, passwords, and configuration parameters securely.
- Enables the separation of configuration data from application code.
- 8. Multi-Cloud and Hybrid Deployments
- Provides a consistent environment across different cloud providers and on-premises data centers.
- Offers flexibility in deploying applications in diverse infrastructures.

## Slide 7: Key Features of Kubernetes
- 9. Portability
- Supports containerized applications using the Docker format, providing portability across different environments.
- Allows developers to build and package applications once and run them anywhere.
- 10. Extensibility
- Offers a modular and extensible architecture through its API.
- Allows the integration of third-party extensions and custom controllers to extend functionality.
- 11. Resource Management
- Manages and allocates computing resources such as CPU and memory to containers.
- Optimizes resource utilization to ensure efficient operation of workloads.

## Slide 8: Key Features of Kubernetes
- 12. Security Policies
- Implements security policies for containers and cluster resources.
- Enables the definition of security contexts, access controls, and network policies.
- 13. Observability and Logging
- Integrates with monitoring tools for observing the health and performance of applications.
- Supports logging and auditing for troubleshooting and analysis.
- Use Cases:
- Microservices Architecture: Ideal for managing microservices-based applications.
- Cloud-Native Applications: Well-suited for building, deploying, and scaling cloud-native applications.
- Hybrid and Multi-Cloud Deployments: Provides flexibility in deploying applications across different cloud providers or on-premises environments.
- Kubernetes has become a cornerstone in the world of container orchestration, playing a crucial role in the development and deployment of modern, scalable, and resilient applications.

## Slide 9: Kubernetes Architecture
- Kubernetes architecture is designed to manage and orchestrate containerized applications across a distributed environment.
- It consists of several components that work together to provide features like automated scaling, self-healing, load balancing, and more.

## Slide 10: Kubernetes Components
- Master Node:
- The control plane of the Kubernetes cluster.
- Manages and coordinates all cluster activities.
- Consists of several components:
- kube-apiserver: Exposes the Kubernetes API and acts as the front-end for the control plane.
- etcd: A distributed key-value store used to store all cluster data and configuration.
- kube-scheduler: Responsible for assigning pods to nodes based on resource requirements and constraints.
- kube-controller-manager: Manages various controller processes that regulate the desired state of the cluster.
- cloud-controller-manager: Integrates the cluster with the cloud provider's services.

## Slide 11: Kubernetes Components
- Worker Nodes (Minions):
- The nodes where containers are deployed and executed.
- Each worker node runs a container runtime (e.g., Docker, containerd) to manage containers.
- Key components on worker nodes include:
- kubelet: Communicates with the control plane and manages containers on the node.
- kube-proxy: Maintains network rules and load balancing for services.
- Pods:
- The smallest deployable unit in Kubernetes.
- A logical group of one or more containers that share networking and storage.
- Pods are scheduled to run on worker nodes.

## Slide 12: Kubernetes Components
- Services:
- Abstraction that exposes a set of pods as a network service.
- Provides a stable IP address and DNS name for accessing pods.
- Supports different types of service like ClusterIP, NodePort, and LoadBalancer.
- ReplicaSets:
- Ensures a specified number of replicas of pods are running at all times.
- Supports scaling up or down based on defined criteria.
- Part of the workload management layer.
- Deployments:
- Higher-level abstraction that manages ReplicaSets.
- Supports declarative updates and rollbacks of applications.
- Enables easy application scaling and self-healing.

## Slide 13: Kubernetes Components
- Namespaces:
- Logical partitions within a cluster, allowing isolation and separation of resources.
- Provides scope for managing multiple teams, projects, or environments within a single cluster.
- ConfigMaps and Secrets:
- Used to manage configuration data and sensitive information like passwords.
- Allow separation of configuration from the application code.
- Volumes and Persistent Volumes (PVs):
- Provide storage solutions for pods.
- Volumes are attached to pods and have the same lifecycle.
- Persistent Volumes are external storage resources that can be dynamically provisioned.

## Slide 14: Kubernetes Components
- Ingress:
- Exposes HTTP and HTTPS routes from outside the cluster to services within.
- Supports features like load balancing, SSL termination, and name-based virtual hosting.
- Network Plugins:
- Responsible for networking between pods across different nodes in the cluster.
- Enables communication and load balancing between pods.
- Container Runtimes:
- Software responsible for running containers within pods.
- Common runtimes include Docker, containerd, and CRI-O.
- The Kubernetes architecture's components collaborate to manage containerized applications efficiently, providing developers with a powerful platform for deploying and scaling applications in a highly automated and reliable manner.

## Slide 15: Hands-on Exercise
- Hands-on Exercise
- Install Docker and Kubernetes locally for practice.
- Installing Minikube in Ubuntu Virtual Machine
- Demonstrating deployment of a Simple Nginx web server on Minikube

## Slide 16: Kubernetes Installation
- Installing Kubernetes is a crucial step towards orchestrating and managing containerized applications effectively.
- This process involves setting up the Kubernetes control plane and worker nodes, establishing the foundation for managing, scaling, and deploying applications seamlessly.
- Choose Installation Method:
- There are various ways to install Kubernetes, catering to different use cases and environments.
- Common methods include using kubeadm, kops, Minikube, k3s, and managed Kubernetes services provided by cloud providers like Google Kubernetes Engine (GKE), Amazon Elastic Kubernetes Service (EKS), and Azure Kubernetes Service (AKS).

## Slide 17: Minikube Installation
- Minikube is a tool designed to set up a single-node Kubernetes cluster on your local machine for development and testing purposes.
- Install a Hypervisor: Minikube requires a virtualization solution to create and manage VMs. Popular choices include VirtualBox, KVM, Hyper-V, and Docker (Docker driver). Install a hypervisor based on your platform.
- Install kubectl: kubectl is the command-line tool used to interact with Kubernetes clusters. Install kubectl on your local machine to manage your Minikube cluster.
- Download Minikube: Download the Minikube binary suitable for your operating system from the official Minikube releases page.
- Add Minikube to Path: Move the Minikube binary to a directory in your PATH, so you can run it from any terminal window.
- Start Minikube: Open a terminal window and run the command minikube start. This will create a new Kubernetes cluster using the default settings.
- Interact with Minikube: Once the cluster is up and running, you can use kubectl commands to interact with it. For example, you can run kubectl get pods to view the pods in your Minikube cluster.

## Slide 18: Benefits of Using Minikube
- Local Development and Testing: Minikube provides an isolated Kubernetes environment on your local machine. It's ideal for developing and testing applications before deploying them to a production cluster.
- Quick Setup: Minikube sets up a Kubernetes cluster with a single command. This streamlines the process of creating a local development environment.
- Learning Kubernetes: Minikube is an excellent tool for beginners who want to learn Kubernetes concepts without the complexity of managing a full cluster.
- Replicates Production Environment: Minikube allows developers to replicate a Kubernetes environment similar to what they'll encounter in production, helping to identify issues early.
- Try New Features: Minikube lets you experiment with new Kubernetes features and configurations without affecting a production environment.

## Slide 19: Benefits of Using Minikube
- Compatibility Testing: Developers can test their applications against different versions of Kubernetes to ensure compatibility.
- Resource Management: Minikube allows you to specify resource limits, enabling you to understand how your application behaves under varying conditions.
- Container Runtimes: Minikube supports different container runtimes, allowing you to explore and compare runtime performance.
- Built-in Add-ons: Minikube includes add-ons like dashboard, storage, and ingress controllers that can be enabled for local testing.
- Community and Support: Minikube has a strong community and is well-documented, making it easier to find solutions to common issues. https://minikube.sigs.k8s.io/docs/
- Overall, Minikube is a versatile tool that provides a lightweight Kubernetes environment on your local machine, offering the advantages of Kubernetes without the complexity of setting up a full cluster.

## Slide 21: Minikube Architecture
- User's Local Machine: This is the environment where Minikube is installed, typically a laptop, desktop, or server.
- Minikube VM/Container: Minikube runs a single-node Kubernetes cluster inside a VM or container on the user's local machine. It abstracts the complexities of managing a full-blown multi-node Kubernetes cluster.
- Kubernetes Components:
- Kubernetes API Server: Manages all cluster operations and serves as the entry point for all administrative tasks.
- Kubernetes Scheduler: Assigns workloads to specific nodes based on resource availability.
- Kubernetes Controller Manager: Manages the various controllers that handle routine tasks.
- etcd: A key-value store used for storing all cluster data.
- kubelet: An agent that runs on each node in the cluster, ensuring that containers are running in Pods as expected.
- Node: Minikube typically runs as a single node within the VM/container, where the kubelet and kube-proxy services operate.
- Pods: Pods are the smallest deployable units in Kubernetes, hosting one or more containers. They run the actual applications and services managed by Kubernetes.
- This architecture outlines the primary components and their interactions within a Minikube setup, demonstrating how a single-node Kubernetes cluster operates within a virtualized environment on a local machine.

## Slide 22: Installing Minikube in Ubuntu Virtual Machine
- 1. Install Virtualization Hypervisor: Since you are using a virtual machine, you'll need a virtualization hypervisor inside that VM. You can use Docker as the hypervisor for Minikube within the Ubuntu virtual machine.
- sudo apt update
- sudo apt install docker.io
- 2. Install kubectl: kubectl is the command-line tool for interacting with Kubernetes clusters.
- sudo snap install kubectl --classic
- 3. Install Minikube: You can download the Minikube binary and move it to your `/usr/local/bin` directory.
- curl -Lo minikube https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
- chmod +x minikube
- sudo mv minikube /usr/local/bin/
- 4. Start Minikube: You can start Minikube using the following command. This will start a Minikube cluster inside your Ubuntu virtual machine using Docker as the hypervisor.
- minikube start --driver=docker

## Slide 24: Installing Minikube in Ubuntu Virtual Machine
- To enable all dashboard features run the following command:
- Check Minikube Status: You can check the status of your Minikube cluster using:
- minikube status

## Slide 25: Installing Minikube in Ubuntu Virtual Machine
- Interact with Minikube: You can now use `kubectl` commands to interact with your Minikube cluster from within the Ubuntu virtual machine. For example, you can run:
- kubectl get pods --all-namespaces
- Access Kubernetes Dashboard: To access the Kubernetes dashboard, you can use the following command:
- minikube dashboard

## Slide 26: Installing Minikube in Ubuntu Virtual Machine
- It will open your default browser automatically and display the dashboard:

## Slide 27: Installing Minikube in Ubuntu Virtual Machine
- Stop Minikube: When you're done working with Minikube, you can stop the cluster:
- minikube stop

## Slide 28: Example YAML
- This Kubernetes YAML code defines a Service resource named "example-service."
- This Kubernetes manifest creates a Service named "example-service" of type ClusterIP that forwards traffic from port 80 to the Pods labeled with "app: example" on port 8080 within the cluster.
- apiVersion: v1 - Specifies which Kubernetes API version this resource uses.
- Tells Kubernetes how to interpret this object, Different resources use different API groups
- For Services, v1 is the stable and default API.
- kind: Service: Defines the type of Kubernetes resource being created — in this case, a Service.
- Kubernetes uses kind to route your YAML to the correct controller (Service controller).
- metadata: Contains identifying information about the Service.
- name: example-service - Unique name for the Service within the namespace
- Used for DNS lookup: example-service.default.svc.cluster.local. Clients (Pods) use this name to access the service.
- spec: Defines what the Service does and how it behaves.
- Everything under spec describes the Service’s configuration.
- Notes: apiVersion: v1: Specifies that this YAML file conforms to the Kubernetes API version 1. kind: Service: Declares that the resource being defined is a Service, which is a stable endpoint to expose a set of Pods in a Kubernetes cluster. metadata: Contains metadata for the Service, including its name. name: example-service: Sets the name of the Service to "example-service." spec: Specifies the desired state of the Service. type: ClusterIP: Sets the Service type to ClusterIP, which means the Service will be accessible only within the cluster. ports: Defines the ports that the Service will listen on. port: 80: Specifies that the Service will be exposed on port 80. targetPort: 8080: Directs traffic from the Service's port (80) to the Pods' port 8080. This means that the Service will route incoming traffic on port 80 to the Pods associated with it on port 8080. selector: Specifies the set of Pods that this Service will load balance traffic to. app: example: Indicates that Pods with the label "app" set to "example" will be selected by this Service. This is a way to associate the Service with specific Pods based on their labels.

## Slide 29: Example YAML
- type: ClusterIP: This Service is only reachable inside the cluster.
- Most common service type, Ideal for Pod-to-Pod communication. Does NOT expose to the Internet (safe default)
- Other types: NodePort – exposes on every worker node, LoadBalancer – exposes externally (cloud), ClusterIP – internal only
- ports: List of ports exposed by the Service.
- port: 80 - The port that the Service itself listens on
- Used by other Pods to reach the Service. Example: curl http://example-service:80
- targetPort: 8080 - The port on the target Pod/container where traffic should be sent
- Example: if your app runs on 8080 inside the container, Service port 80 forwards to Pod port 8080.
- Allows you to expose a friendly port (80) while your app listens internally at 8080
- Allows port remapping and Supports multiple port entries
- selector: Finds which Pods the Service should route traffic to.
- Any Pod with a label: app: example -is automatically added as an endpoint to this Service.
- Service → Pod mapping
- Automatic load balancing
- Dynamic: when Pods scale up/down, Service updates automatically
- Notes: apiVersion: v1: Specifies that this YAML file conforms to the Kubernetes API version 1. kind: Service: Declares that the resource being defined is a Service, which is a stable endpoint to expose a set of Pods in a Kubernetes cluster. metadata: Contains metadata for the Service, including its name. name: example-service: Sets the name of the Service to "example-service." spec: Specifies the desired state of the Service. type: ClusterIP: Sets the Service type to ClusterIP, which means the Service will be accessible only within the cluster. ports: Defines the ports that the Service will listen on. port: 80: Specifies that the Service will be exposed on port 80. targetPort: 8080: Directs traffic from the Service's port (80) to the Pods' port 8080. This means that the Service will route incoming traffic on port 80 to the Pods associated with it on port 8080. selector: Specifies the set of Pods that this Service will load balance traffic to. app: example: Indicates that Pods with the label "app" set to "example" will be selected by this Service. This is a way to associate the Service with specific Pods based on their labels.

## Slide 30: Kubernetes Resource – kind field
- In Kubernetes, the kind field specifies the type of Kubernetes resource being defined in a YAML configuration file. There are various kinds of Kubernetes resources, each serving a different purpose in the management of containerized applications. Some common kinds of Kubernetes resources include:
- Pod: Represents a single instance of a running container in Kubernetes. Pods are the smallest deployable units in Kubernetes and can contain one or more containers.
- Deployment: Provides declarative updates to Pods and ReplicaSets, allowing you to define the desired state for a set of identical Pods. Deployments are commonly used for managing application lifecycle and scaling.
- Service: Defines a logical set of Pods and a policy by which to access them. Services enable network connectivity to Pods and facilitate load balancing and service discovery within a Kubernetes cluster.
- Namespace: Provides a way to divide cluster resources between multiple users or projects. Namespaces help organize and isolate resources within a Kubernetes cluster.

## Slide 31: Kubernetes Resource – kind field
- ConfigMap: Stores non-sensitive configuration data in key-value pairs. ConfigMaps allow you to decouple configuration from containerized applications and manage configuration data separately.
- Secret: Similar to ConfigMaps, Secrets store sensitive information such as passwords, API keys, and certificates. Secrets are encoded and encrypted to ensure security.
- PersistentVolume (PV): Represents a piece of storage in the cluster that has been provisioned by an administrator. PVs provide a way for Pods to access persistent storage independently of the underlying infrastructure.
- PersistentVolumeClaim (PVC): Requests storage resources from a PersistentVolume. PVCs allow Pods to dynamically request and use storage volumes based on their storage requirements.
- ServiceAccount: Provides an identity for processes running in a Pod. ServiceAccounts allow Pods to authenticate and interact with other Kubernetes resources, such as accessing Secrets or making API calls.

## Slide 32: Simple Nginx web server on Minikube
- Create a Deployment YAML: Create a file named nginx-deployment.yaml with the following content:

## Slide 33: nginx-deployment - Explanation
- This YAML file defines a Kubernetes Deployment resource named "nginx-deployment".
- apiVersion: apps/v1: Indicates the Kubernetes API version being used. In this case, it's the "apps/v1" version, which is commonly used for Deployment resources.
- kind: Deployment: Specifies the type of Kubernetes resource being defined. In this case, it's a Deployment, which is used to manage the deployment and scaling of applications.
- metadata: Contains metadata about the Deployment resource, including its name and any additional labels.
- name: nginx-deployment: Provides a name for the Deployment resource, which is "nginx-deployment" in this case. Names must be unique within the namespace.
- spec: Defines the desired state of the Deployment, including the number of replicas, selectors, and template for creating Pods.
- replicas: 3: Specifies that the Deployment should maintain three replicas (instances) of the application Pod.
- selector: Defines how the Deployment selects which Pods to manage.
- matchLabels: Specifies that Pods managed by this Deployment should have the label "app: nginx".
- template: Defines the template for creating Pods managed by the Deployment.
- metadata: Contains labels to apply to the Pods created from this template.
- labels: Specifies that Pods created from this template should have the label "app: nginx".
- spec: Specifies the desired state of the Pod(s) created from this template.
- containers: Specifies the container(s) to run in the Pod.
- name: nginx: Provides a name for the container, which is "nginx" in this case.
- image: nginx:latest: Specifies the Docker image to use for the container. In this example, it uses the latest version of the Nginx image from Docker Hub.
- ports: Specifies the ports to expose on the container.
- containerPort: 80: Indicates that port 80 on the container should be exposed, allowing external traffic to access the Nginx web server running inside the container.
- Overall, this configuration creates a Deployment for running the Nginx web server with three replicas, each exposing port 80 to handle incoming traffic.

## Slide 34: Simple Nginx web server on Minikube
- 2. Apply the Deployment: Open a terminal inside your Ubuntu virtual machine, navigate to the directory where you saved nginx-deployment.yaml, and run:
- kubectl apply -f nginx-deployment.yaml
- 3. Expose the Deployment: To access the Nginx application, expose it as a service. Create a file named nginx-service.yaml with the following content:

## Slide 35: Nginx-service.yaml - Explanation
- This YAML configuration defines a Kubernetes Service resource named "nginx-service".
- apiVersion: v1: Indicates the Kubernetes API version being used. In this case, it's the core/v1 version, which is commonly used for basic Kubernetes resources.
- kind: Service: Specifies the type of Kubernetes resource being defined. In this case, it's a Service, which provides a way to expose applications running in Pods to other services within or outside the Kubernetes cluster.
- metadata: Contains metadata about the Service resource, including its name and any additional labels.
- name: nginx-service: Provides a name for the Service resource, which is "nginx-service" in this case. Names must be unique within the namespace.
- spec: Defines the desired state of the Service, including the selector, ports, and type.
- selector: Specifies how the Service identifies the Pods it should route traffic to.
- app: nginx: Indicates that the Service should route traffic to Pods with the label "app: nginx". This is achieved by matching the label selector defined in the Deployment or ReplicaSet managing the Pods.
- ports: Specifies the ports to expose on the Service.
- protocol: TCP: Indicates that the protocol to be used for the ports is TCP.
- port: 80: Specifies the port on which the Service should listen for incoming traffic.
- targetPort: 80: Specifies the port on the Pods to which traffic should be forwarded. In this case, it's port 80, which is typically the default port for web servers like Nginx.
- type: NodePort: Specifies the type of Service. NodePort exposes the Service on a static port on each node in the cluster. This allows external access to the Service by accessing any node's IP address and the static port assigned to the Service.
- Overall, this configuration creates a Kubernetes Service named "nginx-service" that routes traffic to Pods labeled with "app: nginx" on port 80 using the NodePort type, making the Nginx application accessible externally on all nodes in the cluster.

## Slide 36: Simple Nginx web server on Minikube
- 4. Apply the Service: Apply the service configuration by running:
- kubectl apply -f nginx-service.yaml
- 5. Access the Application: Get the NodePort assigned to the service:
- kubectl get svc nginx-service
- 6. To get the Minikube IP, you can run:
- minikube ip

## Slide 37: Simple Nginx web server on Minikube
- You'll see a "NODEPORT" assigned. Open a web browser and navigate to http://MINIKUBE_IP:NODEPORT. Replace MINIKUBE_IP with the IP of your Minikube virtual machine and NODEPORT with the assigned NodePort.
- In our case: 192.168.49.2:32301

## Slide 38: Simple Nginx web server on Minikube
- You can also check running pods by executing kubectl get pods command
- And kubernetes dashboard also displays the running pods details: $minikube dashboard

## Slide 40: Pod management in Kubernetes
- Pod Lifecycle Management: Understanding the lifecycle of Pods is crucial for managing applications effectively in Kubernetes. Pods can be created, deleted, updated, and transition through different states like Pending, Running, Succeeded, Failed, etc.
- Typically each Pod in Kubernetes contains only one main application container. This design pattern is known as the "single responsibility principle" and is a best practice in Kubernetes architecture. It promotes simplicity, modularity, and scalability.
- However, Kubernetes also allows for the creation of Pods with multiple containers, known as "multi-container Pods". While less common, multi-container Pods can be useful for certain scenarios where multiple tightly-coupled processes need to run together and share the same lifecycle or resources.
- Despite their flexibility, multi-container Pods should be used judiciously and only when necessary, as they can introduce complexity and dependencies between the containers.
- In most cases, it's preferable to design applications in a microservices architecture, where each component runs in its own Pod, communicating with other components via well-defined interfaces such as Kubernetes Services or APIs.
- Init containers are executed before the main containers in a Pod start running. They are typically used for tasks such as initialization, setup, preloading data, etc., ensuring that certain conditions are met before the main application containers start.

## Slide 41: Sidecar Vs init Containers
- Sidecar containers and init containers are both container patterns used in Kubernetes pods, but they serve different purposes and have distinct characteristics. Sidecar containers provide complementary functionality to the main application container, while init containers handle initialization tasks required before the main container starts.
- sidecar Container
- A sidecar container is a secondary container that runs alongside the main application container within the same pod.
- It provides auxiliary functionality or services to the main container, such as logging, monitoring, metrics collection, file synchronization, or proxying.
- Sidecar containers share the same lifecycle as the main container, meaning they are started and stopped together.
- Sidecar containers typically interact with the main container via inter-process communication mechanisms like shared volumes, environment variables, or network ports.
- Example: A logging sidecar container that collects logs from the main application container and forwards them to a centralized logging system.
- init Container
- An init container is a specialized container that runs before the main application container within the same pod.
- It performs initialization tasks required for the main container to start successfully, such as downloading dependencies, setting up configuration files, or initializing databases.
- Init containers run to completion before the main container starts, and Kubernetes ensures that all init containers complete successfully before starting the main container.
- Init containers are often used for bootstrapping or preparatory tasks that are necessary for the main container but should not be part of its regular runtime environment.
- Example: An init container that retrieves application configuration files from a remote source and writes them to a shared volume before the main application container starts.

## Slide 42: BusyBox
- BusyBox is a lightweight and versatile Unix-like operating system distribution that combines several commonly used command-line utilities into a single executable. It is designed for embedded systems and environments with limited resources, making it an ideal choice for containerized applications in Kubernetes and other container orchestration platforms.
- Single Executable: BusyBox is implemented as a single executable file (busybox). It contains several stripped-down versions of common Unix utilities, such as sh, ls, cp, grep, awk, sed, cat, find, and many others.
- Resource Efficiency: BusyBox is designed to be lightweight and efficient, with a small memory and disk footprint. It achieves this by combining multiple functionalities into a single binary, reducing the overall size of the system.
- Container Usage: In containerized environments like Kubernetes, BusyBox is often used as a minimalistic base image for building container images. Its small size and wide range of utilities make it a popular choice for creating lightweight and portable containers.
- Init Container: BusyBox is commonly used as an init container in Kubernetes pods. Init containers are executed before the main containers in a pod and are typically used for pre-initialization tasks, such as setting up configuration files, downloading dependencies, or performing data migrations.
- Debugging and Troubleshooting: BusyBox provides a set of essential command-line tools that are useful for debugging and troubleshooting containerized applications. It allows developers and administrators to inspect and interact with containers and the underlying environment directly from within the container.
- Overall, BusyBox is a versatile and efficient tool that plays a crucial role in the world of containerization, particularly in resource-constrained environments like embedded systems and cloud-native platforms. Its simplicity, small size, and wide range of utilities make it an indispensable component for building and managing containerized applications.

## Slide 43: Create a Pod with Multiple Containers
- apiVersion: v1
- kind: Pod
- metadata:
- name: multi-container-pod
- spec:
- containers:
- - name: main-container
- image: nginx:latest
- ports:
- - containerPort: 80
- - name: sidecar-container
- image: busybox:latest
- command: ['sh', '-c', 'while true; do echo "Sidecar Container is running..."; sleep 10; done']
- multi-container-pod.yaml
- Apply the yaml file: kubectl apply -f multi-container-pod.yaml
- Explore Pod Lifecycle by Deleting and Recreating Pods
- Delete the Pod: kubectl delete pod multi-container-pod
- Recreate the Pod: kubectl apply -f multi-container-pod.yaml
- To access the busybox container: kubectl exec -it multi-container-pod -c sidecar-container -- sh

## Slide 44: Use init Containers for Initialization Tasks
- apiVersion: v1
- kind: Pod
- metadata:
- name: init-container-pod
- spec:
- initContainers:
- - name: init-setup
- image: busybox:latest
- command: ['sh', '-c', 'echo "Initializing..."; sleep 10']
- containers:
- - name: main-container
- image: nginx:latest
- ports:
- - containerPort: 80
- init-container-pod.yaml
- Apply the YAML file:
- kubectl apply -f init-container-pod.yaml

## Slide 45: init Container
- apiVersion: v1
- kind: Pod
- metadata:
- name: init-container-demo
- spec:
- initContainers:
- - name: db-init
- image: database-initializer:latest
- # Command or script to initialize the database
- command: ["./initialize-database.sh"]
- containers:
- - name: main-app
- image: main-application:latest
- # Environment variables, volumes, and ports for the main application
- An init container to initialize a database before starting the main application:
- In this example, the db-init init container runs a script to initialize the database before the main-app container starts.
- Once the init container completes successfully, the main-app container begins execution with the database fully initialized and ready for use.

## Slide 46: Service Discovery and Load Balancing
- Create Different Types of Services: ClusterIP, NodePort, and LoadBalancer
- Create a ClusterIP Service
- apiVersion: v1
- kind: Service
- metadata:
- name: clusterip-service
- spec:
- selector:
- app: your-app-label
- ports:
- - protocol: TCP
- port: 80
- targetPort: 8080
- Create a NodePort Service
- apiVersion: v1
- kind: Service
- metadata:
- name: nodeport-service
- spec:
- selector:
- app: your-app-label
- ports:
- - protocol: TCP
- port: 80
- targetPort: 8080
- type: NodePort
- Create a LoadBalancer Service
- apiVersion: v1
- kind: Service
- metadata:
- name: loadbalancer-service
- spec:
- selector:
- app: your-app-label
- ports:
- - protocol: TCP
- port: 80
- targetPort: 8080
- type: LoadBalancer
- nginx-clusterip service will have a ClusterIP that is only accessible within the cluster.
- nginx-nodeport service will expose the nginx deployment on a static port on each node's IP address.
- nginx-loadbalancer service will provision a load balancer with an external IP address (specific to cloud providers) to route traffic to the nginx deployment.

## Slide 47: Stateful Applications
- Stateful applications are software applications that maintain state or data between different sessions or transactions.
- In other words, these applications rely on persistent data storage to preserve information across restarts, failures, or updates.
- Unlike stateless applications, which treat each request or transaction independently and do not rely on stored state, stateful applications store data that persists beyond the lifetime of any individual request. Examples of stateful applications include:
- 1. Databases: Applications like MySQL, PostgreSQL, MongoDB, and Redis store data persistently and manage complex data structures.
- 2. Message Queues: Systems like Apache Kafka, RabbitMQ, and ActiveMQ store and distribute messages across different nodes in a system, ensuring reliable message delivery and processing.
- 3. Caching Systems: Tools like Memcached and Redis store frequently accessed data in memory for fast retrieval, often serving as a caching layer for web applications.
- 4. Distributed Filesystems: Platforms like Hadoop Distributed File System (HDFS), GlusterFS, and Ceph provide distributed storage solutions that can scale across multiple nodes and handle large volumes of data.
- These applications often require specialized deployment and management techniques to handle issues such as data persistence, scaling, high availability, and data consistency.

## Slide 48: Headless Service
- A headless service in Kubernetes is a type of service that does not allocate a cluster IP to the pods it serves. Instead, it is used to create DNS records for individual pods. When you create a headless service, Kubernetes does not assign a cluster IP to it, and it does not perform any load balancing or proxying for incoming requests.
- The primary purpose of a headless service is to enable direct communication with individual pods by creating DNS records for each pod's IP address. Each pod managed by the headless service gets its own DNS record based on its name and the service's domain name. This allows applications to discover and communicate with individual pods directly without going through a load balancer or proxy.
- Headless services are commonly used in conjunction with StatefulSets to manage stateful applications. StatefulSets automatically create DNS records for their pods, allowing other applications within the cluster to discover and communicate with the pods directly by using their DNS names. This is particularly useful for stateful applications that require stable network identities and direct communication between pods.

## Slide 49: Configure PV and PVC
- Create a PersistentVolume (PV)
- apiVersion: v1
- kind: PersistentVolume
- metadata:
- name: data-volume-pv
- spec:
- capacity:
- storage: 1Gi
- volumeMode: Filesystem
- accessModes:
- - ReadWriteOnce
- persistentVolumeReclaimPolicy: Retain
- storageClassName: standard
- hostPath:
- path: /path/to/host/directory
- data-volume-pv.yaml
- This YAML file defines a PersistentVolume (PV) named data-volume-pv.
- It specifies the capacity of the volume (1GiB), access mode (ReadWriteOnce), storage class (standard), and host path where the data will be stored (/path/to/host/directory).
- PVs are cluster-wide resources that exist independently of any individual pod, and they are provisioned by an administrator.
- The PV defined here will be dynamically provisioned and made available for use by PersistentVolumeClaims (PVCs).

## Slide 50: PVC
- Define a PVC to request storage
- apiVersion: v1
- kind: PersistentVolumeClaim
- metadata:
- name: data-volume-pvc
- spec:
- accessModes:
- - ReadWriteOnce
- resources:
- requests:
- storage: 1Gi
- This YAML file defines a PersistentVolumeClaim (PVC) named data-volume-pvc.
- It specifies the access mode (ReadWriteOnce) and requested storage capacity (1GiB).
- PVCs are requests for storage made by pods and are used to dynamically provision PVs.
- The PVC defined here requests a volume with specific characteristics (access mode and storage capacity) and binds to the corresponding PV.
- data-volume-pvc.yaml
- ReadWriteOnce (RWO): The volume can be mounted as read-write by a single node in the cluster. This mode is typically used for volumes that can only be mounted by one node at a time, such as a local disk or a cloud disk that is attached to a specific node.
- ReadOnlyMany (ROX): The volume can be mounted as read-only by multiple nodes simultaneously. This mode is suitable for scenarios where multiple pods need read-only access to the same data, such as for sharing configuration files.
- ReadWriteMany (RWX): The volume can be mounted as read-write by multiple nodes simultaneously. This mode is less common and is typically supported only by certain types of storage solutions, such as network file systems (NFS).

## Slide 51: Deploy Applications
- apiVersion: apps/v1
- kind: StatefulSet
- metadata:
- name: database-statefulset
- spec:
- serviceName: database-service
- replicas: 3
- selector:
- matchLabels:
- app: database
- template:
- metadata:
- labels:
- app: database
- spec:
- containers:
- - name: database-container
- image: mysql:latest
- volumeMounts:
- - name: data-volume
- mountPath: /data
- volumeClaimTemplates:
- - metadata:
- name: data-volume
- spec:
- accessModes: [ "ReadWriteOnce" ]
- resources:
- requests:
- storage: 1Gi
- database-statefulset.yaml
- This YAML file defines a StatefulSet named database-statefulset that manages a set of pods running a MySQL database. It specifies the desired state for the StatefulSet, including the number of replicas (3) and pod template.
- The pod template contains a container named database-container running the MySQL image (mysql:latest). It mounts a volume (data-volume) into the container at the path /data.
- The StatefulSet also defines a volumeClaimTemplates section, which automatically creates PVCs based on the specified template when pods are created. In this case, the PVC template ensures that each pod gets its own volume with the desired storage characteristics (accessModes: [ "ReadWriteOnce" ], requests: storage: 1Gi).
- The data-volume-pv.yaml and data-volume-pvc.yaml files define the storage resources (PV and PVC) that will be used by the MySQL pods managed by the database-statefulset.yaml StatefulSet.
- The StatefulSet ensures that each pod gets its own volume based on the PVC template specified.

## Slide 52: Demo
- create data-volume-pv.yaml, data-volume-pvc.yaml and database-statefulset.yaml files
- 2. Execute: kubectl apply -f data-volume-pv.yaml/data-volume-pvc.yaml/ database-statefulset.yaml
- 3. Verify Deployment: After deploying the StatefulSet, verify that the Pods are running and that the PersistentVolumes and PersistentVolumeClaims have been successfully bound: kubectl get pods,statefulsets,pvc,pv

## Slide 53: Networking
- Network Policies
- What it does: Network Policies in Kubernetes are a set of rules that define how pods are allowed to communicate with each other and with other network endpoints. These policies can control traffic based on various factors such as pod labels, namespaces, IP addresses, and ports.
- Why it's important: Network Policies provide a way to enforce security and segmentation within a Kubernetes cluster. By defining rules for network traffic, administrators can restrict access to sensitive services, prevent unauthorized communication between pods, and isolate workloads to enhance security and compliance.
- Key features:
- Control ingress and egress traffic: Network Policies allow you to define rules for incoming and outgoing traffic to pods.
- Granular control: Policies can be applied at the namespace level, providing granular control over network traffic within different parts of the cluster.
- Segmentation: Network Policies enable segmentation of applications and services within the cluster, allowing for isolation and compartmentalization of workloads.
- Enhanced security: By restricting communication between pods and enforcing least privilege access, Network Policies help improve the overall security posture of the Kubernetes cluster.

## Slide 54: Networking - Ingress
- What it does: Ingress in Kubernetes is an API object that manages external access to services within the cluster. It acts as an entry point for HTTP and HTTPS traffic, routing requests to the appropriate services based on hostnames and paths defined in the Ingress resource.
- Why it's important: Ingress simplifies the management of external access to applications running in Kubernetes. Instead of exposing each service individually, Ingress allows you to consolidate routing rules and traffic management in a single resource. This makes it easier to manage and scale applications while providing flexibility in handling different types of traffic.
- Key features:
- HTTP and HTTPS routing: Ingress supports routing of both HTTP and HTTPS traffic, allowing you to expose web applications securely.
- Host-based routing: Ingress enables routing based on the hostname specified in the incoming request, allowing you to host multiple applications on the same cluster with different domain names.
- Path-based routing: Ingress can route traffic based on the path specified in the URL, enabling you to host multiple services on the same domain with different paths.
- Load balancing: Ingress controllers typically provide built-in support for load balancing, distributing traffic across multiple pods to ensure high availability and scalability of applications.

## Slide 55: Networking
- Explore Network Policies to Restrict Communication between Pods
- Create a Network Policy:
- Define a Network Policy to restrict communication between Pods
- apiVersion: networking.k8s.io/v1
- kind: NetworkPolicy
- metadata:
- name: example-network-policy
- spec:
- podSelector:
- matchLabels:
- app: your-app-label
- ingress:
- - from:
- - podSelector:
- matchLabels:
- role: db
- Define an Ingress Resource:
- Define an Ingress resource to expose HTTP and HTTPS routes
- apiVersion: networking.k8s.io/v1
- kind: Ingress
- metadata:
- name: example-ingress
- spec:
- rules:
- - host: example.com
- http:
- paths:
- - path: /foo
- pathType: Prefix
- backend:
- service:
- name: foo-service
- port:
- number: 80
- Apply the Network Policy to enforce the communication restrictions:
- kubectl apply -f network_policy.yaml
- This NetworkPolicy allows inbound traffic to Pods labeled with app: your-app-label only from Pods labeled with role: db. It restricts incoming network traffic to the specified Pods based on the defined criteria.
- Apply the Ingress resource to expose the HTTP and HTTPS routes: kubectl apply -f ingress.yaml
- This Ingress configuration directs HTTP traffic with the host example.com and the path prefix /foo to the backend service named foo-service on port 80..
- Notes: To demonstrate the Networking demo to students, you can follow these steps: Prepare Environment: Ensure that you have a Kubernetes cluster set up and running. You can use a local cluster like Minikube or a cloud-based solution like Google Kubernetes Engine (GKE) or Amazon Elastic Kubernetes Service (EKS). Explain Concepts: Start by explaining the concepts of Network Policies and Ingress in Kubernetes. Briefly describe what each concept does and why they are important for managing network traffic within a Kubernetes cluster. Create and Apply Network Policy: Walk through the creation of a Network Policy YAML file, explaining each section and parameter. Show how the Network Policy restricts communication between Pods based on labels. Apply the Network Policy to the cluster using the kubectl apply -f network_policy.yaml command. Test Network Policy: Deploy some sample Pods or services to the cluster that should be affected by the Network Policy. Demonstrate how communication between Pods is restricted according to the rules defined in the Network Policy. For example, show that Pods with the label app: your-app-label can only receive traffic from Pods with the label role: db. Create and Apply Ingress Resource: Similarly, walk through the creation of an Ingress resource YAML file, explaining each section and parameter. Show how the Ingress resource defines rules for routing HTTP and HTTPS traffic to services within the cluster. Apply the Ingress resource to the cluster using the kubectl apply -f ingress.yaml command. Test Ingress: Deploy some sample services to the cluster and demonstrate how traffic can be routed to them using the rules defined in the Ingress resource. For example, show that HTTP requests to example.com/foo are routed to the foo-service running on port 80.

## Slide 56: ConfigMaps
- Use ConfigMaps to Store Configuration Data and Inject them into Pods
- apiVersion: v1
- kind: ConfigMap
- metadata:
- name: example-configmap
- data:
- app_config.yml: |
- server:
- port: "8080"
- debug: "true"
- database:
- host: "mysql.example.com"
- port: "3306"
- username: "user"
- password: "password123"
- Inject ConfigMap into Pod:
- Define a Pod that uses the ConfigMap
- Create a ConfigMap:
- apiVersion: v1
- kind: Pod
- metadata:
- name: example-pod
- spec:
- containers:
- - name: app-container
- image: your-app-image
- volumeMounts:
- - name: config-volume
- mountPath: /etc/config
- volumes:
- - name: config-volume
- configMap:
- name: example-configmap
- items:
- - key: app_config.yml
- path: app_config.yml
- Filename: configmap.yaml (or any other descriptive filename)
- Command to apply the ConfigMap:
- kubectl apply -f configmap.yaml
- Filename: pod_with_configmap.yaml
- Command to apply the Pod with ConfigMap
- kubectl apply -f pod_with_configmap.yaml
- When you mount the ConfigMap as a volume in the pod_with_configmap.yaml file, Kubernetes creates the file app_config.yml within the specified mount path /etc/config inside the Pod. The content of this file will be populated with the value associated with the key app_config.yml from the ConfigMap.

## Slide 57: Explanation
- It defines a Kubernetes ConfigMap named example-configmap. A ConfigMap is a Kubernetes resource used to store non-sensitive configuration data in key-value pairs, which can then be injected into Pods as environment variables or mounted as files.
- data: Specifies the data stored in the ConfigMap. In this example, there is one key-value pair:
- app_config.yml: The key representing the filename or configuration key. The value is a YAML-formatted configuration file containing settings for the application.
- This ConfigMap contains configuration data for an application, including server settings (port and debug mode) and database connection details (host, port, username, and password).
- This data can be mounted as a file or exposed as environment variables within Pods, allowing the application to access these configuration settings dynamically at runtime.
- It defines a Kubernetes Pod named example-pod that mounts a ConfigMap as a volume.
- volumeMounts: Specifies the volumes to be mounted into the container.
- name: Specifies the name of the volume. In this example, it's config-volume.
- mountPath: Specifies the path within the container where the volume will be mounted. In this case, it's /etc/config.
- volumes: Specifies the volumes to be used by the Pod.
- name: Specifies the name of the volume. In this example, it's config-volume.
- configMap: Specifies that the volume is a ConfigMap volume.
- name: Specifies the name of the ConfigMap containing the configuration data. In this case, it's example-configmap.
- items: Specifies the key-value pairs from the ConfigMap to be mounted as files. In this example, there is one item:
- key: Specifies the key within the ConfigMap. In this case, it's app_config.yml.
- path: Specifies the path where the key-value pair will be mounted inside the Pod. In this case, it's app_config.yml within the /etc/config directory.
- This Pod mounts the example-configmap ConfigMap as a volume named config-volume. It then mounts the app_config.yml key from the ConfigMap to the /etc/config/app_config.yml path inside the container.
- This allows the application running in the container to access the configuration data stored in the ConfigMap as a file.

## Slide 58: Secrets
- Store Sensitive Information like Passwords and API Keys using Secrets
- apiVersion: v1
- kind: Secret
- metadata:
- name: example-secret
- type: Opaque
- data:
- username: <base64-encoded-username>
- password: <base64-encoded-password>
- api_key: <base64-encoded-api-key>
- Create a Secret
- apiVersion: v1
- kind: Pod
- metadata:
- name: secret-pod
- spec:
- containers:
- - name: app-container
- image: your-app-image
- env:
- - name: USERNAME
- valueFrom:
- secretKeyRef:
- name: example-secret
- key: username
- - name: PASSWORD
- valueFrom:
- secretKeyRef:
- name: example-secret
- key: password
- - name: API_KEY
- valueFrom:
- secretKeyRef:
- name: example-secret
- key: api_key
- Inject Secret into Pod:
- Define a Pod that uses the Secret
- Filename: secret.yaml
- Command to apply the Secret:
- kubectl apply -f secret.yaml
- Filename: pod_with_secret.yaml
- Command to apply the Pod with Secret:
- kubectl apply -f pod_with_secret.yaml
- secret.yaml: This file defines a Kubernetes Secret named example-secret.
- The Secret contains sensitive data such as usernames, passwords, and API keys, which are base64-encoded for security.
- The type of Secret is specified as Opaque, which means it contains arbitrary binary data.
- Each piece of sensitive data is stored as a key-value pair within the Secret.
- pod_with_secret.yaml: This file defines a Kubernetes Pod named secret-pod.
- The Pod contains an application container named app-container running an image specified by your-app-image.
- Environment variables are injected into the container using values from the example-secret Secret.
- The env field specifies environment variables:
- USERNAME: Value is fetched from the example-secret Secret's username key (same as PASSWORD and API_KEY).
- When this Pod is created in the Kubernetes cluster, Kubernetes will automatically inject the values of the specified keys from the example-secret Secret as environment variables into the running container. This allows the application within the container to access sensitive data without directly exposing it in the Pod's configuration.

## Slide 59: Explanation
- It defines a Kubernetes Pod named secret-pod that uses secrets to inject sensitive information as environment variables into a container.
- env: Specifies the environment variables to be set in the container. Each environment variable is defined with a name and a valueFrom field.
- name: Specifies the name of the environment variable.
- valueFrom: Specifies the source of the value for the environment variable. In this case, it's a secretKeyRef.
- name: Specifies the name of the Secret containing the sensitive information. In this example, it's example-secret.
- key: Specifies the key within the Secret where the value for the environment variable is stored. In this example, there are three keys: username, password, and api_key.
- This Pod retrieves sensitive information (username, password, and API key) from a Kubernetes Secret named example-secret and sets them as environment variables (USERNAME, PASSWORD, and API_KEY, respectively) in the app-container.
- This allows the application running in the container to access these sensitive values securely at runtime.
- It defines a Kubernetes Secret named example-secret that stores sensitive information such as usernames, passwords, and API keys in a base64-encoded format.
- apiVersion: Specifies the version of the Kubernetes API being used. In this case, it's v1, indicating the core Kubernetes API version.
- kind: Indicates the kind of resource being defined. Here, it's Secret, representing a secret resource.
- metadata: Contains metadata about the Secret, such as its name (example-secret).
- type: Specifies the type of the Secret. In this case, it's Opaque, which is the default type and indicates that the Secret contains arbitrary data.
- data: Specifies the sensitive data stored in the Secret. Each key-value pair represents a piece of sensitive information:
- username: The key representing the username. The value is base64-encoded.
- password: The key representing the password. The value is base64-encoded.
- api_key: The key representing the API key. The value is base64-encoded.
- Before using this Secret, you need to replace <base64-encoded-username>, <base64-encoded-password>, and <base64-encoded-api-key> with the actual base64-encoded values of your username, password, and API key, respectively.
- You can encode these values using tools like echo -n 'your-username' | base64 for Unix-like systems or online base64 encoding tools.

## Slide 60: Namespace Creation
- To create a namespace named example: kubectl create namespace example
- (OR)
- Create using namespace.yaml file:
- apiVersion: v1
- kind: Namespace
- metadata:
- name: example
- kubectl apply -f namespace.yaml
- To add the nginx webserver to this example namespace:
- apiVersion: apps/v1
- kind: Deployment
- metadata:
- name: nginx-deployment
- namespace: example
- # Specify the target namespace spec:
- replicas: 3
- selector:
- matchLabels:
- app: nginx
- template:
- metadata:
- labels:
- app: nginx
- spec:
- containers:
- - name: nginx
- image: nginx:latest
- ports:
- - containerPort: 80
- nginx-deployment.yaml
- apiVersion: v1
- kind: Service
- metadata:
- name: nginx-service
- namespace: example
- spec:
- selector:
- app: nginx
- type: NodePort
- ports:
- - protocol: TCP
- port: 80
- targetPort: 80
- nginx-service.yaml
- Namespace is a logical partitioning mechanism that allows you to divide cluster resources into virtual clusters.
- Namespaces are used to organize and isolate objects within a Kubernetes cluster, such as pods, services, deployments, and replication controllers.

## Slide 61: kubectl top pods/nodes
- 1. You can try manually installing the Metrics Server using the provided YAML manifests. Download the manifests from the official repository and apply them: kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
- 2. Restart Minikube: In some cases, restarting Minikube can resolve issues with addon installation and configuration:
- minikube start --addons=metrics-server
- 3. Verify Metrics Server Pod: After Minikube has started, verify that the Metrics Server pod is running in the kube-system namespace:
- kubectl get pods -n kube-system | grep metrics-server
- metrics-server-6d94bc8694-ll4gk 0/1 Running 2 (25s ago) 2m41s
- metrics-server-7c66d45ddc-njqrm 0/1 Pending 0 10s
- 4. kubectl top pods
- NAME CPU(cores) MEMORY(bytes)
- multi-container-pod 1m 3Mi
- my-app-pod 0m 3Mi
- nginx-deployment-7c79c4bf97-gpqvw 0m 2Mi
- 5. kubectl top nodes
- NAME CPU(cores) CPU% MEMORY(bytes) MEMORY%
- minikube 377m 18% 1085Mi 27%

## Slide 62: Resource Quotas
- What it does: Resource Quotas in Kubernetes are a way to limit the amount of compute resources (CPU, memory, storage) that can be consumed by objects in a namespace. These quotas define the maximum amount of resources that can be requested or used by Pods, Deployments, Services, etc., within a namespace.
- Why it's important: Resource Quotas are important for managing resource usage within a Kubernetes cluster for several reasons:
- Resource Isolation: By setting limits on resource usage, Resource Quotas help prevent individual workloads from monopolizing cluster resources and affecting the performance of other workloads.
- Cost Management: Resource Quotas help control costs by ensuring that resource usage is kept within predefined limits. This prevents unexpected spikes in resource consumption that could lead to higher cloud bills or resource exhaustion.
- Fairness and Multi-tenancy: In multi-tenant environments, Resource Quotas ensure fair resource allocation among different teams or applications sharing the same cluster. This prevents one team's workload from impacting the performance of others.
- Cluster Stability: Resource Quotas help maintain cluster stability by preventing resource contention and ensuring that there are enough resources available for critical system components and services.
- CPU: Kubernetes uses CPU units called "millicores" or "millicpu". One millicore is equivalent to 1/1000th of a CPU core. For example, if you specify 100m for CPU, it means 100 millicores, which is equivalent to 0.1 CPU core.
- if you have a single CPU core available, and you allocate 100m CPU resources to a container, it can use up to 10% of that CPU core. If you have multiple CPU cores available, the container can use up to 10% of each CPU core, up to a maximum of 100 millicores.
- Memory: Kubernetes uses memory units such as "bytes", "Ki", "Mi", "Gi", "Ti", etc., to represent memory sizes. For example, you can specify 1Gi for 1 Gibibyte (1024 Mebibytes) of memory.

## Slide 63: Resource Quotas
- In Kubernetes, you can specify hard resource limits using Resource Quota objects. Hard limits define the maximum allowed resource usage exceeded.
- apiVersion: v1
- kind: ResourceQuota
- metadata:
- name: example-resource-quota
- spec:
- hard:
- limits.cpu: "4"
- limits.memory: 8Gi
- limits.pods: "10"
- hard: Specifies hard resource limits, which are enforced by Kubernetes. If any resource usage exceeds the hard limit, Kubernetes will prevent further resource allocation.
- This helps you proactively manage resource usage and prevent resource contention and outages.
- kubectl apply -f resource-quota.yaml -n default
- kubectl get resourcequota example-resource-quota -n default
- NAME AGE REQUEST LIMIT
- example-resource-quota 27s cpu: 0/4, memory: 0/8Gi, pods: 9/10

## Slide 64: Resource Quotas (Complete List)
- apiVersion: v1
- kind: ResourceQuota
- metadata:
- name: example-resource-quota
- spec:
- hard:
- limits.cpu: "4"
- limits.memory: 8Gi
- limits.pods: "10"
- limits.replicationcontrollers: "5"
- limits.services: "10"
- limits.persistentvolumeclaims: "5"
- limits.configmaps: "5"
- limits.secrets: "5"
- limits.podsrequests.cpu: "2"
- limits.podsrequests.memory: 4Gi
- limits.requests.storage: 10Gi
- limits.services.nodeports: "5"
- limits.services.loadbalancers: "5"
- limits.services.ingresses: "5"
- limits.replicasets: "5"
- limits.deployments: "5"
- limits.statefulsets: "5"
- limits.daemonsets: "5"
- limits.jobs: "5"
- limits.cpu: Specifies the maximum CPU cores that can be requested.
- limits.memory: Specifies the maximum memory that can be requested.
- limits.pods: Specifies the maximum number of pods that can be created.
- limits.replicationcontrollers: Specifies the maximum number of replication controllers.
- limits.services: Specifies the maximum number of services.
- limits.persistentvolumeclaims: Specifies the maximum number of persistent volume claims.
- limits.configmaps: Specifies the maximum number of configmaps.
- limits.secrets: Specifies the maximum number of secrets.
- limits.podsrequests.cpu: Specifies the maximum CPU cores that can be requested per pod.
- limits.podsrequests.memory: Specifies the maximum memory that can be requested per pod.
- limits.requests.storage: Specifies the maximum storage that can be requested.
- limits.services.nodeports: Specifies the maximum number of NodePort services.
- limits.services.loadbalancers: Specifies the maximum number of LoadBalancer services.
- limits.services.ingresses: Specifies the maximum number of Ingress resources.
- limits.replicasets: Specifies the maximum number of replica sets.
- limits.deployments: Specifies the maximum number of deployments.
- limits.statefulsets: Specifies the maximum number of stateful sets.
- limits.daemonsets: Specifies the maximum number of daemon sets.
- limits.jobs: Specifies the maximum number of jobs.
- These limits ensure that resources are not over-provisioned within the namespace, helping to prevent resource exhaustion and ensure fair resource allocation across different workloads.

## Slide 65: Resource Limits
- What it does: Resource Limits in Kubernetes allow you to specify the maximum amount of CPU and memory that a container can use. These limits are enforced by the Kubernetes scheduler and runtime, ensuring that containers do not exceed their allocated resources.
- Why it's important: Resource Limits are important for managing resource usage within a Kubernetes cluster for several reasons:
- Performance Isolation: By setting resource limits, you can prevent individual containers from consuming excessive resources and affecting the performance of other containers running on the same node.
- Preventing Resource Starvation: Resource Limits help prevent containers from monopolizing node resources, ensuring that there are enough resources available for other containers and system processes.
- Predictable Behavior: Resource Limits help ensure predictable behavior of applications by preventing sudden spikes in resource usage that could lead to degraded performance or out-of-memory errors.
- Capacity Planning: Resource Limits provide valuable information for capacity planning and resource allocation decisions, helping administrators allocate resources more efficiently and optimize cluster utilization.
- In summary, Resource Quotas and Limits are essential mechanisms for managing resource usage within a Kubernetes cluster.
- They help ensure fair resource allocation, prevent resource contention, and maintain cluster stability, thereby enabling efficient and reliable operation of containerized workloads.

## Slide 66: Resource Limits
- Resource limits in Kubernetes allow you to specify constraints on the amount of CPU, memory, and other resources that can be used by pods and containers within a namespace.
- apiVersion: v1
- kind: LimitRange
- metadata:
- name: example-limit-range
- spec:
- limits:
- - type: Container
- max:
- cpu: "2"
- memory: 4Gi
- min:
- cpu: "100m"
- memory: 100Mi
- default:
- cpu: "500m"
- memory: 256Mi
- defaultRequest:
- cpu: "200m"
- memory: 128Mi
- type: Container: Specifies that the limits apply to containers within pods.
- (Other types are: Pod, PersistentVolume, PersistentVolumeClaim and Namespace)
- max: Specifies the maximum resource limits that can be set for containers.
- min: Specifies the minimum resource limits that can be set for containers.
- default: Specifies the default resource limits for containers if not explicitly set.
- defaultRequest: Specifies the default resource requests for containers if not explicitly set.
- With these limitations specified, Kubernetes enforces resource constraints on pods and containers within the namespace:
- The maximum CPU limit for a container is set to 2 CPU cores (cpu: "2"), and the maximum memory limit is set to 4Gi (memory: 4Gi).
- The minimum CPU limit for a container is set to 100 milli CPU (cpu: "100m"), and the minimum memory limit is set to 100Mi (memory: 100Mi).
- The default CPU limit for a container is set to 500 milli CPU (cpu: "500m"), and the default memory limit is set to 256Mi (memory: 256Mi).
- The default CPU request for a container is set to 200 milli CPU (cpu: "200m"), and the default memory request is set to 128Mi (memory: 128Mi).
- These limitations ensure that resource usage remains within predefined bounds, helping to prevent resource contention, performance degradation, and out-of-memory errors within the namespace.

## Slide 67: Delete Resource Quota and Limit
- To Delete Resource Quota and Resource Limit:
- kubectl delete resourcequota example-resource-quota -n default
- kubectl delete limitrange example-limit-range -n default
- kubectl describe limitrange example-limit-range -n default
- Error from server (NotFound): limitranges "example-limit-range" not found

## Slide 68: K8s Resource Quota Vs Limits
- Kubernetes Resource Quota and Resource Limits are both mechanisms used for managing resource allocation within a Kubernetes cluster
- Resource Quota
- Purpose: A Resource Quota defines constraints on the amount of resources that can be consumed within a namespace.
- Scope: Applies at the namespace level.
- Usage: It ensures that a namespace does not consume more resources than the specified limits.
- Granularity: Can be specified for various resource types such as CPU, memory, and number of Pods.
- Example: You can set a Resource Quota to limit the total number of Pods, amount of CPU, and memory usage within a namespace.
- Resource Limits
- Purpose: Resource Limits specify the maximum amount of resources that can be allocated to individual Pods or containers within a namespace.
- Scope: Applies at the Pod or container level.
- Usage: It ensures that Pods or containers do not exceed the specified resource limits, preventing them from monopolizing cluster resources.
- Granularity: Can be specified for CPU and memory resources.
- Example: You can set resource limits on a Pod to restrict its CPU usage to a certain number of millicores and its memory usage to a specific amount.
- While Resource Quotas control the overall resource usage at the namespace level, Resource Limits provide finer-grained control over resource allocation for individual Pods or containers within that namespace.
- Both mechanisms help in efficient resource management and ensuring fair resource allocation within a Kubernetes cluster.

## Slide 69: Horizontal Scaling
- Horizontal scaling and vertical scaling are two approaches to increasing the capacity of an application or system, but they differ in their implementation and implications.
- Definition: Horizontal scaling, also known as scaling out, involves adding more instances of the application or system to handle increased load. Each instance operates independently and shares the incoming workload. Load balancers distribute incoming requests across these instances.
- Implementation:
- In Kubernetes, horizontal scaling is achieved by increasing the number of replicas of a deployment, replicaset, or statefulset.
- Kubernetes Horizontal Pod Autoscaler (HPA) automatically adjusts the number of replicas based on metrics such as CPU utilization or custom metrics.
- Pros:
- Improved scalability: Horizontal scaling allows the application to handle increased load by distributing it across multiple instances.
- High availability: Multiple instances provide redundancy, ensuring that the application remains available even if one or more instances fail.
- Cost-effective: Horizontal scaling can be more cost-effective than vertical scaling, as it typically involves adding more smaller instances rather than upgrading to larger, more expensive hardware.
- Cons:
- State management: Horizontal scaling may require additional considerations for managing shared state, such as distributed caching or database sharding.
- Network overhead: Communication between instances may introduce network overhead, especially if the application relies heavily on inter-instance communication.

## Slide 70: Vertical Scaling
- Definition: Vertical scaling, also known as scaling up, involves increasing the resources (such as CPU, memory, or storage) of individual instances of the application or system. This is typically done by upgrading the hardware or instance type.
- Implementation:
- In Kubernetes, vertical scaling can be achieved by resizing the resources allocated to individual Pods using resource requests and limits.
- Manually upgrading the underlying infrastructure, such as increasing the CPU or memory of virtual machines or physical servers.
- Pros:
- Simplicity: Vertical scaling may be simpler to implement initially, as it involves modifying the configuration of existing instances rather than adding new ones.
- State management: Vertical scaling may be easier to manage for applications with shared state, as all instances share the same resources.
- Cons:
- Limited scalability: Vertical scaling has limits imposed by the capacity of the underlying hardware or instance type. Once these limits are reached, further scaling may not be possible without significant cost or disruption.
- Single point of failure: A single instance failure can impact the availability of the entire application, as there may be no redundant instances to handle the workload.
- Cost: Vertical scaling can be more expensive than horizontal scaling, especially if it requires upgrading to larger, more expensive hardware.
- Conclusion:
- Both horizontal and vertical scaling have their advantages and disadvantages, and the choice between them depends on factors such as the nature of the application, scalability requirements, budget constraints, and operational considerations.
- In general, horizontal scaling is preferred for cloud-native applications deployed in Kubernetes, as it offers better scalability, availability, and cost-effectiveness compared to vertical scaling. However, vertical scaling may still be suitable for certain use cases, such as legacy applications or those with specialized hardware requirements.

## Slide 71: Autoscaler
- Define Horizontal Pod Autoscaler: Create a Horizontal Pod Autoscaler YAML file specifying the scaling behavior:
- apiVersion: autoscaling/v1
- kind: HorizontalPodAutoscaler
- metadata:
- name: example-autoscaler
- spec:
- scaleTargetRef:
- apiVersion: apps/v1
- kind: Deployment
- name: example-deployment
- minReplicas: 1
- maxReplicas: 10
- targetCPUUtilizationPercentage: 50
- Apply the Horizontal Pod Autoscaler to the cluster:
- kubectl apply -f autoscaler.yaml
- It defines a Horizontal Pod Autoscaler (HPA) named example-autoscaler, which automatically scales the number of Pods in a Deployment based on CPU utilization.
- spec: Defines the specifications for the HorizontalPodAutoscaler.
- scaleTargetRef: Specifies the Deployment to scale. It identifies the target resource for scaling.
- apiVersion: Specifies the API version of the target resource. In this example, it's apps/v1.
- kind: Specifies the kind of the target resource. In this example, it's Deployment.
- name: Specifies the name of the Deployment to scale. In this example, it's example-deployment.
- minReplicas: Specifies the minimum number of Pods to maintain. The HPA will never scale below this number. In this example, it's set to 1.
- maxReplicas: Specifies the maximum number of Pods to scale up to. The HPA will not scale beyond this number. In this example, it's set to 10.
- targetCPUUtilizationPercentage: Specifies the target average CPU utilization across all Pods controlled by the Deployment, as a percentage. When the average CPU utilization exceeds this value, the HPA will scale up the number of Pods. In this example, it's set to 50.
- This Horizontal Pod Autoscaler ensures that the number of Pods in the Deployment example-deployment is dynamically adjusted based on CPU utilization, scaling up or down to maintain the target CPU utilization percentage within the specified range.

## Slide 72: Autoscaler
- Apply the HorizontalPodAutoscaler to the desired namespace using the kubectl apply command:
- kubectl apply -f autoscaler.yaml –n default/example
- Test the HorizontalPodAutoscaler: you can monitor the number of replicas of the deployment specified in the scaleTargetRef. As the CPU utilization of the pods exceeds the target CPU utilization percentage specified in the HorizontalPodAutoscaler, Kubernetes will automatically scale up the number of replicas up to the maximum specified replicas. Conversely, if the CPU utilization decreases, Kubernetes will scale down the number of replicas accordingly.
- You can monitor the pod replicas using the following command: kubectl get hpa example-autoscaler -n example

## Slide 73: Scaling Strategies in K8s for Resource Optimization
- How HPA Works
- Metrics Collection:
- The HPA uses the Metrics Server to monitor the resource usage (e.g., CPU, memory).
- Custom metrics can also be configured using external monitoring solutions (e.g., Prometheus).
- 2. Scaling Decision:
- HPA uses a target utilization percentage to decide whether to scale up or down.
- Formula used for scaling:
- 3. Automatic Adjustment:
- If the load increases, the HPA creates additional pods to handle the demand.
- If the load decreases, the HPA reduces the number of pods to save resources.

## Slide 74: Scaling Strategies in K8s for Resource Optimization
- Example of Scaling
- 1. Initial State:
- CPU Target: 50%
- Current Pods: 2
- Actual CPU Usage: 40%
- No scaling occurs as the current usage is below the target.
- 2. Scaling Up:
- Actual CPU Usage: 90%
- Desired Pods:
- HPA increases the pod count to 4.
- 3. Scaling Down:
- Actual CPU Usage: 30%
- Desired Pods:
- HPA decreases the pod count to 2.

## Slide 75: Rollbacks
- A rollback is the process of reverting changes made to a system, application, or infrastructure to a previous state or version.
- In the context of software deployment, a rollback typically refers to undoing a deployment or update and restoring the application or system to its previous working state. Rollbacks are important for several reasons:
- Restoring Stability: If a deployment introduces bugs, errors, or performance issues, a rollback allows you to quickly restore stability by reverting to a known good state.
- Minimizing Downtime: Rollbacks help minimize downtime by quickly addressing issues that impact the availability or functionality of the application or system.
- Mitigating Risk: Deployments always carry a certain level of risk. Rollbacks provide a safety net by allowing you to quickly recover from failed deployments or unexpected issues, mitigating the risk of prolonged downtime or data loss.
- Ensuring Reliability: Rollbacks are essential for maintaining the reliability and integrity of the application or system. They provide a mechanism for recovering from failures and ensuring that users have access to a consistent and reliable experience.
- Supporting Continuous Delivery: In a continuous delivery or continuous deployment pipeline, rollbacks are an integral part of the deployment process. They allow you to rapidly iterate on deployments while maintaining the ability to quickly revert changes if needed.
- Facilitating Experimentation: Rollbacks encourage experimentation and innovation by providing a safety net for trying out new features, configurations, or updates. Knowing that you can quickly rollback changes reduces the fear of failure and encourages teams to experiment and learn.

## Slide 76: Rollbacks
- Rollbacks are a critical aspect of software deployment and management, providing a safety net for dealing with unexpected issues and ensuring the reliability and stability of applications and systems. They empower teams to iterate quickly, experiment with new ideas, and deliver high-quality software with confidence.
- Best Practices for Rollbacks:
- Automate Rollback Triggers: Implement automated rollback triggers based on criteria such as failed health checks, increased error rates, or degraded performance.
- Test Rollbacks: Test rollback procedures in a staging environment to ensure they work as expected before implementing them in production.
- Rollback Plan: Develop a rollback plan that includes steps for identifying issues, triggering rollbacks, and communicating changes to stakeholders.
- Monitoring and Alerts: Implement monitoring and alerting systems to detect anomalies and trigger rollbacks automatically when necessary.
- Rollback Reviews: Conduct post-rollback reviews to identify root causes of issues and prevent similar incidents in the future.

## Slide 77: Rollbacks
- Implement rollback mechanisms using kubectl
- Enable History Tracking: Ensure that history tracking is enabled for your Deployments in Kubernetes. This allows Kubernetes to keep track of previous revisions of your Deployment objects.
- Perform a Deployment: Deploy your application using kubectl apply or kubectl create commands.
- Check Deployment Revisions: View the revisions of your Deployment to identify the revision you want to rollback to: kubectl rollout history deployment myapp.
- This command will display a list of revisions along with their revision numbers and the date/time they were created.
- 4. Rollback to Previous Revision: Rollback to a previous revision using the revision number obtained from the rollout history command: kubectl rollout undo deployment myapp --to-revision=<revision_number>
- Replace <revision_number> with the specific revision number you want to rollback to. This command will revert the Deployment to the specified revision, effectively rolling back any changes made since that revision.
- For example: Rollback to the previous revision (e.g., revision 2): kubectl rollout undo deployment myapp --to-revision=2

## Slide 78: Scale and Rollout
- spec:
- replicas: 3
- selector:
- matchLabels:
- app: nginx
- template:
- metadata:
- labels:
- app: nginx
- spec:
- containers:
- - name: nginx
- image: nginx:1.19
- ports:
- - containerPort: 80
- Scale the Application Horizontally by Increasing the Number of Replicas
- To scale the deployment, you can use the following command:
- kubectl scale deployment webapp-deployment --replicas=5
- Update the Application to a New Version Using Rolling Updates
- Create a new version of the application:
- For demonstration purposes, let's say we're updating the image from nginx:latest to nginx:1.19.
- Update the Deployment: Modify the nginx-deployment.yaml file to point to the new image version.
- Update the changes:
- kubectl apply -f nginx-deployment.yaml –record
- The --record flag is used to record the command in the deployment's rollout history.
- Check the status of the rollout:
- kubectl rollout status deployment nginx-deployment
- This will update the application to the new version using rolling updates, ensuring zero downtime during the deployment process.

## Slide 79: Failover Mechanism
- In Kubernetes, failover refers to the process of automatically recovering from failures or disruptions in the system without requiring manual intervention.
- Kubernetes provides several mechanisms to handle failover and ensure high availability of applications:
- ReplicaSets and Deployments: ReplicaSets and Deployments are Kubernetes resources that manage the desired number of pod replicas for an application. If a pod fails or becomes unresponsive, the ReplicaSet or Deployment controller automatically restarts the pod to maintain the desired replica count. This ensures that the application continues to run even in the event of pod failures.
- Pod Health Checks: Kubernetes supports health checks, such as readiness and liveness probes, that monitor the health of individual pods. If a pod fails its liveness probe (indicating that it's unhealthy) or readiness probe (indicating that it's not ready to serve traffic), Kubernetes will automatically restart the pod or stop sending traffic to it, respectively.
- Service Discovery and Load Balancing: Kubernetes Services provide a stable endpoint for accessing a set of pods, enabling automatic load balancing and failover. If one pod becomes unavailable, Kubernetes automatically reroutes traffic to healthy pods, ensuring continuous availability of the application.

## Slide 80: Failover Mechanism
- 4. Node Failures: Kubernetes automatically detects and handles node failures by rescheduling pods onto healthy nodes in the cluster. This ensures that applications continue to run even if one or more nodes become unavailable.
- 5. Stateful Applications: For stateful applications, Kubernetes provides StatefulSets, which ensure stable, unique network identifiers and persistent storage for each pod. StatefulSets support ordered pod creation, scaling, and deletion, allowing for predictable failover behavior and data integrity.
- 6. Horizontal Pod Autoscaler (HPA): HPA automatically adjusts the number of pod replicas based on resource utilization metrics such as CPU or memory usage. If an application experiences increased load, HPA scales up the number of replicas to handle the additional traffic, ensuring that the application remains responsive and available.
- By leveraging these built-in mechanisms, Kubernetes provides robust failover capabilities that ensure high availability and reliability of applications without requiring manual intervention.
- These mechanisms detect and respond to failures automatically, minimizing downtime and ensuring continuous operation of applications in dynamic and distributed environments.
- Demo:
- watch -n 1 "kubectl get pods --all-namespaces | grep nginx“ –in one window
- kubectl delete pod <nginx-deployment-7c79c4bf97-t9s8s> – in another window
- You can see the pod is deleted and k8s will create automatically a new pod and maintain the same number or replicas.

## Slide 81: Helm for Managing Kubernetes App
- Helm is a package manager for Kubernetes that helps you manage, install, and upgrade complex Kubernetes applications. It uses charts, which are packages of pre-configured Kubernetes resources, to streamline the deployment process.
- Key Features of Helm:
- Charts: Helm charts are templates that define the structure of Kubernetes resources needed to run an application.
- Versioning: Helm allows you to manage different versions of your application using versioned charts and releases.
- Dependencies: Helm supports dependency management, allowing you to specify dependencies between charts.
- Values: Helm allows you to customize the configuration of your application using values files.
- Hooks: Helm supports hooks that allow you to execute custom actions during the installation, upgrade, or deletion of a chart.
- Practice Rolling Updates with Helm Charts:
- Rolling Updates: Rolling updates are a deployment strategy where new versions of an application are gradually rolled out to replace older versions, ensuring zero downtime and minimal disruption to users.
- Using Helm for Rolling Updates:
- Helm supports rolling updates out of the box. When you upgrade a Helm release with a new chart version, Helm performs a rolling update by default.
- Helm follows Kubernetes best practices for rolling updates, such as gradually replacing pods and monitoring the health of the deployment during the update process.

## Slide 83: Comprehensive List of Common kubectl Commands
- Management Commands:
- kubectl create: Create a resource from a file, directory, or stdin: kubectl create -f <filename.yaml>
- kubectl apply: Apply a configuration to a resource by filename, directory, or stdin: kubectl apply -f <filename.yaml>
- kubectl get: Display one or many resources: kubectl get pods
- kubectl describe: Show detailed information about a resource: kubectl describe pod <pod-name>
- kubectl edit: Edit a resource on the server: kubectl edit deployment <deployment-name>
- kubectl delete: Delete resources by filenames, or by resources and label selector: kubectl delete pod <pod-name>
- kubectl exec: Execute a command in a container: kubectl exec -it <pod-name> -- <command>
- kubectl logs: Print the logs for a container in a pod: kubectl logs <pod-name>
- kubectl port-forward: Forward one or more local ports to a pod: kubectl port-forward <pod-name> <local-port>:<pod-port>
- kubectl proxy: Run a proxy to the Kubernetes API server: kubectl proxy

## Slide 84: Comprehensive List of Common kubectl Commands
- Management Commands:
- kubectl cp: Copy files and directories to and from containers: kubectl cp <file-spec-src> <file-spec-dest>
- kubectl rollout: Manage the rollout of a resource: kubectl rollout status deployment/<deployment-name>
- kubectl scale: Change the size of a resource: kubectl scale deployment <deployment-name> --replicas=<replica-count>
- kubectl patch: Update field(s) of a resource using strategic merge patch: kubectl patch <resource-type> <resource-name> -p '{"spec":{"key":"value"}}'
- kubectl annotate: Update the annotations on a resource: kubectl annotate <resource-type> <resource-name> <annotation-key>=<annotation-value>
- kubectl label: Update the labels on a resource: kubectl label <resource-type> <resource-name> <label-key>=<label-value>
- kubectl top: Display Resource (CPU/Memory/Storage) usage: kubectl top pods
- kubectl auth: Inspect authorization: kubectl auth can-i <verb> <resource> [options]
- kubectl cluster-info: Display cluster info: kubectl cluster-info
- kubectl config: Modify kubeconfig files: kubectl config get-contexts
- kubectl version: Print the client and server version information: kubectl version

## Slide 85: Comprehensive List of Common kubectl Commands
- Discovery Commands:
- kubectl api-resources: Print the supported API resources on the server: kubectl api-resources
- kubectl api-versions: Print the supported API versions on the server: kubectl api-versions
- kubectl explain: Provide documentation for resources: kubectl explain <resource>
- Debugging and Troubleshooting Commands:
- kubectl describe: Show detailed information about a resource: kubectl describe pod <pod-name>
- kubectl logs: Print the logs for a container in a pod: kubectl logs <pod-name>
- kubectl exec: Execute a command in a container: kubectl exec -it <pod-name> -- <command>
- kubectl get events: Display events: kubectl get events
- kubectl describe pod: Show detailed information about a pod: kubectl describe pod <pod-name>
- kubectl describe node: Show detailed information about a node: kubectl describe node <node-name>
- kubectl completion: Output shell completion code for the specified shell (bash, zsh, fish, powershell): kubectl completion bash
- You can explore further by using kubectl --help or referring to the Kubernetes documentation (https://kubernetes.io/docs/reference/kubectl/) for detailed usage information.
