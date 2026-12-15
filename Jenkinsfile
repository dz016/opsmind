// OpsMind CI/CD: GitHub push -> test -> build -> push to Docker Hub -> deploy to Kubernetes via Ansible.
// Jenkins credentials needed:
//   dockerhub-creds (Username with password)  Docker Hub username + access token
//   vault-token (Secret text)             Vault token ("root" in dev mode)
pipeline {
    agent any

    triggers { githubPush() }

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '15'))
    }

    environment {
        // Homebrew Jenkins on macOS does not see Docker/kubectl/ansible without this.
        PATH = "/opt/homebrew/bin:/usr/local/bin:/Applications/Docker.app/Contents/Resources/bin:${env.PATH}"
        DOCKERHUB = credentials('dockerhub-creds')   // gives DOCKERHUB_USR and DOCKERHUB_PSW
        TAG = "${env.BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                script { env.IMAGE = "${env.DOCKERHUB_USR}/opsmind" }
                echo "Building ${env.IMAGE}:${env.TAG}"
            }
        }

        stage('Test (unit + retrieval quality gate)') {
            steps {
                // Builds the "test" stage of the Dockerfile, which runs pytest. Fails the build on any failure.
                sh 'docker build --target test -t opsmind-test:${TAG} .'
            }
        }

        stage('Build image') {
            steps {
                sh 'docker build --target runtime --build-arg APP_VERSION=${TAG} -t ${IMAGE}:${TAG} -t ${IMAGE}:latest .'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                // Separate docker config avoids the macOS keychain error in Jenkins.
                sh '''
                    export DOCKER_CONFIG="$WORKSPACE/.docker-push"
                    mkdir -p "$DOCKER_CONFIG" && echo '{}' > "$DOCKER_CONFIG/config.json"
                    echo "$DOCKERHUB_PSW" | docker login -u "$DOCKERHUB_USR" --password-stdin
                    docker push ${IMAGE}:${TAG}
                    docker push ${IMAGE}:latest
                    docker logout
                '''
            }
        }

        stage('Deploy (Ansible -> Kubernetes)') {
            steps {
                withCredentials([string(credentialsId: 'vault-token', variable: 'VAULT_TOKEN')]) {
                    dir('ansible') {
                        sh 'ansible-playbook deploy.yml -e image=${IMAGE} -e tag=${TAG}'
                    }
                }
            }
        }

        stage('Smoke test') {
            steps {
                sh '''
                    kubectl exec deploy/opsmind -- python -c "import urllib.request,json; \
print(urllib.request.urlopen('http://localhost:8000/info').read().decode())"
                '''
            }
        }
    }

    post {
        success { echo "Deployed ${env.IMAGE}:${env.TAG}. Refresh the app to see the change." }
        failure { echo 'Pipeline failed. Nothing was deployed past the failing stage.' }
        always  { sh 'docker image prune -f || true' }
    }
}
