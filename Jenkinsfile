
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'devops-demo'
        IMAGE_TAG = 'latest'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }

        stage('Test Container') {
            steps {
                sh '''
                    docker rm -f devops-test || true
                    docker run -d --name devops-test \
                      -p 5001:5000 ${IMAGE_NAME}:${IMAGE_TAG}

                    sleep 5
                    curl -f http://localhost:5001/health
                    docker rm -f devops-test
                '''
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline completed successfully!'
        }
        failure {
            echo 'CI Pipeline failed. Check console output.'
        }
    }
}
