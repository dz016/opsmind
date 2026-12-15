# SPE Course Overview (course material, Course)

Source: SPE_Course_Overview.pptx

## Slide 1: CSE 816 · M.TECH (CSE) · 4 CREDITS
- CSE 816 · M.TECH (CSE) · 4 CREDITS
- Faculty: Prof. B. Thangaraju
- Software Production Engineering
- A hands-on journey through modern DevOps
- Build · Ship · Monitor · Repeat
- THE TOOLCHAIN YOU'LL MASTER
- Git
- Jenkins
- Docker
- Ansible
- Kubernetes
- Prometheus

## Slide 2: ABOUT THE COURSE
- ABOUT THE COURSE
- Bridging Development and Operations
- Traditional software delivery puts barriers between business, development, testing, and operations teams — causing delays. Agile improved collaboration within development, but did not fully close the Dev–Ops gap. This course introduces DevOps as an integrated, automation-driven approach to achieve continuous integration, deployment, and monitoring across every stage of software production. Starting from ground zero, students gain hands-on experience with the tools, processes, and practices of modern software engineering.
- PREREQUISITE
- No prior background required
- Open to anyone keen on DevOps
- Basic Linux knowledge preferred
- Credits
- Classes
- 100+
- Lab exercises
- Projects
- CSE 816 · Software Production Engineering

## Slide 3: WHAT WE'LL COVER
- WHAT WE'LL COVER
- Course Roadmap
- Six modules — theory and lab woven together, building one continuous pipeline.
- MODULE 1
- DevOps Fundamentals
- Culture, CALMS & the CI/CD lifecycle
- MODULE 2
- Continuous Integration
- Automated builds & pipelines with Jenkins
- MODULE 3
- Docker & Containers
- Package once, run anywhere
- MODULE 4
- Configuration Management
- Infrastructure as Code with Ansible
- MODULE 5
- Kubernetes Orchestration
- Deploy, scale & self-heal containers
- MODULE 6
- Continuous Monitoring
- Observe with Prometheus & Grafana
- CSE 816 · Software Production Engineering

## Slide 4: MODULE 0 · SELF-STUDY
- MODULE 0 · SELF-STUDY
- Version Control with Git & GitHub
- Version Control Basics
- Why VCS; centralized vs distributed
- Git Fundamentals
- Architecture; the three states
- Installation & Config
- git config, SSH keys, GitHub auth
- Core Workflow
- init, add, commit, log, diff, undo
- Branching & Merging
- Branches, merges, conflicts, rebase
- Remote Collaboration
- fetch / pull / push, fork, pull requests
- GitHub & Open Source
- Issues, OSS contribution, portfolio
- Self-study — not formally lectured. A working knowledge of Git & GitHub is essential for all labs and projects.
- CSE 816 · Software Production Engineering

## Slide 5: MODULE 1
- MODULE 1
- DevOps Fundamentals
- Software Engineering Context
- SDLC, phases, team barriers
- Evolution Toward DevOps
- Waterfall → Agile → DevOps, the gap
- DevOps Core Concepts
- Definition, CALMS, the lifecycle loop
- Architecture & Models
- CI / CD / Deployment, maturity models
- Principles & Practices
- Automation, feedback, the Three Ways
- Culture, Barriers & Myths
- Team structures, adoption blockers
- Tooling Landscape
- The toolchain by lifecycle stage
- CSE 816 · Software Production Engineering

## Slide 6: MODULE 2
- MODULE 2
- Continuous Integration with Jenkins
- CI Foundations
- Why CI; build-pipeline anatomy
- Introduction to Jenkins
- Architecture, install, plugins
- Creating & Running Jobs
- Freestyle jobs, triggers, artifacts
- Notifications & Parameters
- Email alerts, parameterized builds
- Security & User Mgmt
- RBAC, Role-Based Strategy plugin
- Jenkins–Git Integration
- Poll SCM, webhooks
- Pipelines as Code
- Jenkinsfile, declarative pipeline
- Scaling Jenkins
- Master–Agent architecture
- CSE 816 · Software Production Engineering

## Slide 7: MODULE 3
- MODULE 3
- Docker & Containers
- Virtualization & Cloud
- VM vs container; IaaS / PaaS / SaaS
- Docker Internals
- Namespaces, cgroups, architecture
- Images & Containers
- Lifecycle, logs, exec, registries
- Building with Dockerfile
- Instructions, caching, multi-stage
- Data & Networking
- Volumes, bind mounts, networks
- Docker Compose
- Services, networks, scaling
- Putting It Together
- Containerize a multi-tier app
- CSE 816 · Software Production Engineering

## Slide 8: MODULE 4
- MODULE 4
- Configuration Management with Ansible
- CM Foundations & IaC
- Push / pull models, idempotency
- Introduction to Ansible
- Agentless architecture, setup
- Inventories & Ad-hoc
- Hosts, modules, ad-hoc commands
- Playbooks
- Plays, tasks, common modules
- Variables & Templates
- Facts, Jinja2, handlers, loops
- Roles & Reuse
- Role structure, Ansible Galaxy
- Security & Errors
- Vault, error handling, debugging
- Integration
- Ansible with Jenkins in CI/CD
- CSE 816 · Software Production Engineering

## Slide 9: MODULE 5
- MODULE 5
- Kubernetes & Cloud-Native Orchestration
- Orchestration Foundations
- Why Kubernetes; the ecosystem
- Architecture
- Control plane, nodes, Minikube
- Core Objects
- Pods, ReplicaSets, Deployments
- Pod Patterns
- Init & sidecar containers
- Networking & Services
- ClusterIP / NodePort / LB, Ingress
- Configuration & Storage
- ConfigMaps, Secrets, PV / PVC
- Workload Management
- Quotas, autoscaling, rollouts, HA
- Operations
- kubectl, troubleshooting
- CSE 816 · Software Production Engineering

## Slide 10: MODULE 6
- MODULE 6
- Continuous Monitoring with Prometheus & Grafana
- Monitoring Foundations
- Metrics, logs, observability
- Introduction to Prometheus
- Pull model, architecture, install
- Metrics & Data Model
- Counter, gauge, histogram; exporters
- Querying with PromQL
- Selectors, functions, rate
- Visualization with Grafana
- Dashboards, panels, templating
- Alerting
- Rules, Alertmanager, notifications
- Stack & Use Cases
- Monitoring Docker & Kubernetes
- CSE 816 · Software Production Engineering

## Slide 11: MODULES 1–3 · CLASSES 1–16
- MODULES 1–3 · CLASSES 1–16
- Class Plan — Pre-Midterm
- CSE 816 · Software Production Engineering
- # | Date | Module | Topic | Lab
- 1 | 03-Aug | M1 Fundamentals | Course intro, syllabus & evaluation · SDLC, Dev–Ops gap | 
- 2 | 05-Aug | M1 Fundamentals | Waterfall→Agile→DevOps, CALMS, lifecycle loop | 
- 3 | 10-Aug | M1 Fundamentals | Architecture, CI/CD distinctions, Three Ways, toolchain | 
- 4 | 12-Aug | M2 Jenkins | CI foundations, pipeline anatomy · Jenkins intro & install | 
- 5 | 17-Aug | M2 Jenkins | Freestyle jobs, build steps, triggers, artifacts | Lab
- 6 | 19-Aug | M2 Jenkins | Email notifications, parameterized jobs · RBAC | Lab
- 7 | 24-Aug | M2 Jenkins | Jenkins–Git integration, Poll SCM, webhooks | Lab
- 8 | 26-Aug | M2 Jenkins | Jenkinsfile pipeline, credentials · Master–Agent | Lab
- 9 | 31-Aug | M3 Docker | Virtualization, VM vs container · Docker internals | 
- 10 | 02-Sep | M3 Docker | Images & containers — lifecycle, logs, registries | Lab
- 11 | 07-Sep | M3 Docker | Dockerfile — instructions, caching, multi-stage | Lab
- 12 | 09-Sep | M3 Docker | Dockerfile best practices · volumes & bind mounts | Lab
- 13 | 16-Sep | M3 Docker | Networking — drivers, container-to-container comms | Lab
- 14 | 21-Sep | M3 Docker | Docker Compose — services, networks, scaling | Lab
- 15 | 23-Sep | M3 Docker | Containerize app · Compose multi-tier (mini-project bridge) | Lab
- 16 | 28-Sep | Revision | Pre-midterm revision + MCQ practice · Mini-Project assigned | 

## Slide 12: MINI-PROJECT · 10 MARKS
- MINI-PROJECT · 10 MARKS
- Containerized CI Pipeline
- Build a Calculator REST API (Spring Boot + Maven) and wrap it in a complete, automated pipeline using the pre-midterm toolchain.
- Git & GitHub
- Branching, PRs, clean history
- Jenkins CI/CD
- Build → test → image → deploy
- Docker
- Multi-stage Dockerfile
- Docker Compose
- Multi-container deployment
- Individual project · Assigned Class 16 (28-Sep) · Worked during mid-term break · Reviewed Class 17 (26-Oct)

## Slide 13: MODULES 4–6 · CLASSES 17–28
- MODULES 4–6 · CLASSES 17–28
- Class Plan — Post-Midterm
- CSE 816 · Software Production Engineering
- Mid-Term Exams 12–17 Oct · Mid-Term Break 19–25 Oct · End-Term Exams 7–12 Dec
- # | Date | Module | Topic | Lab
- 17 | 26-Oct | M4 Ansible | Mini-project review · CM/IaC, idempotency, install | Lab
- 18 | 28-Oct | M4 Ansible | Inventories, ad-hoc · playbooks & modules | Lab
- 19 | 02-Nov | M4 Ansible | Variables, facts, Jinja2, handlers, loops | Lab
- 20 | 04-Nov | M4 Ansible | Roles, Vault · Jenkins–Ansible · Capstone kickoff | Lab
- 21 | 11-Nov | M5 Kubernetes | Orchestration, architecture, Minikube, kubectl | Lab
- 22 | 16-Nov | M5 Kubernetes | Pods, ReplicaSets, Deployments, namespaces | Lab
- 23 | 18-Nov | M5 Kubernetes | Pod patterns · Services, Ingress | Lab
- 24 | 23-Nov | M5 Kubernetes | ConfigMaps & Secrets, volumes, PV/PVC, StatefulSets | Lab
- 25 | 25-Nov | M5 Kubernetes | Autoscaling, rollouts, HA · deploy multi-tier app | Lab
- 26 | 30-Nov | M6 Monitoring | Monitoring foundations · Prometheus, exporters | Lab
- 27 | 02-Dec | M6 Monitoring | PromQL · Grafana · Alertmanager · e2e monitoring | Lab
- 28 | 04-Dec | Revision | End-term revision + MCQ · Capstone briefing (makeup) | 

## Slide 14: CAPSTONE / FINAL PROJECT · 25 MARKS
- CAPSTONE / FINAL PROJECT · 25 MARKS
- End-to-End DevOps Pipeline
- Team of two. Take an application of your choice through the entire toolchain — and add at least one cutting-edge extension.
- Git
- →
- Jenkins
- →
- Docker
- →
- Ansible
- →
- Kubernetes
- →
- Prometheus
- →
- Grafana
- Team of 2 · Kicked off Class 20 (04-Nov) · Local clusters (Minikube/kind/K3s) · Demoed during End-Term Exams

## Slide 15: HANDS-ON INTENSITY
- HANDS-ON INTENSITY
- 100+ Guided Lab Exercises
- A highly hands-on, industry-focused experience — every tool practised in the classroom.
- Git & GitHub
- guided exercises
- Jenkins
- guided exercises
- Docker
- guided exercises
- Ansible
- guided exercises
- Kubernetes
- guided exercises
- Prometheus
- guided exercises
- CSE 816 · Software Production Engineering

## Slide 16: WHY IT MATTERS
- WHY IT MATTERS
- Why This Course Is Crucial
- Cutting-Edge Technology
- Work with the latest industry tools and stay at the forefront of IT's evolution.
- Industry Relevance
- DevOps is a fundamental approach in today's IT landscape — keeping you competitive.
- Internship & Placements
- The skills you gain strengthen internships and boost placement interviews.
- CSE 816 · Software Production Engineering

## Slide 17: SET YOURSELF UP TO SUCCEED
- SET YOURSELF UP TO SUCCEED
- Guidelines for Success
- Persistence pays off
- Don't lose heart when tool setup or configuration gets tricky.
- Embrace self-learning
- A significant part of this journey is self-directed exploration.
- Focus on the essentials
- CI/CD, Docker, Compose, Ansible, Kubernetes, Prometheus.
- Attend every class
- Theory and lab run together — attendance is indispensable.
- Read the official docs
- Make the tools' documentation your habit and reference.
- Aim high in projects
- Challenge yourself with an ambitious, modern capstone.
- CSE 816 · Software Production Engineering

## Slide 18: ASSESSMENT
- ASSESSMENT
- Grading & Marks Distribution
- Mid Term
- Mini Project
- End Term
- Final Project
- Attendance
- Total: 100 marks. Mid-Term & End-Term are each 40 multiple-choice questions × 2 marks, with −1 negative marking per wrong answer.
- Relative grading per IIITB IQAC — A/A− (top 20–25%), B+/B/B− (next 45–55%), C+/C (next 20–25%), D/F (bottom 5–10%).
- CSE 816 · Software Production Engineering

## Slide 19: Let's Build Something Great
- Let's Build Something Great
- Every expert was once a beginner. Bring your curiosity — questions and ideas are always welcome.
- Prof. B. Thangaraju
- CSE 816 — Software Production Engineering
