
pipeline {
    agent any

    environment {
        DOCKERHUB_USER = 'prathmesh51'
        IMAGE_NAME = 'devops-monitoring-app'
        CONTAINER_NAME = 'devops-demo'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t $DOCKERHUB_USER/$IMAGE_NAME:$BUILD_NUMBER .
                    docker tag $DOCKERHUB_USER/$IMAGE_NAME:$BUILD_NUMBER \
                        $DOCKERHUB_USER/$IMAGE_NAME:latest
                '''
            }
        }

        stage('Test Container') {
            steps {
                sh '''
                    docker rm -f devops-test || true
                    docker run -d --name devops-test \
                        -p 5001:5000 \
                        $DOCKERHUB_USER/$IMAGE_NAME:$BUILD_NUMBER

                    sleep 5
                    curl -f http://localhost:5001/health
                    docker rm -f devops-test
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DH_USER',
                    passwordVariable: 'DH_TOKEN'
                )]) {
                    sh '''
                        echo "$DH_TOKEN" | docker login \
                            -u "$DH_USER" --password-stdin

                        docker push $DOCKERHUB_USER/$IMAGE_NAME:$BUILD_NUMBER
                        docker push $DOCKERHUB_USER/$IMAGE_NAME:latest

                        docker logout
                    '''
                }
            }
        }

        stage('Deploy on EC2') {
            steps {
                sh '''
                    docker pull $DOCKERHUB_USER/$IMAGE_NAME:$BUILD_NUMBER

                    docker rm -f $CONTAINER_NAME || true

                   docker run -d \
                    --name $CONTAINER_NAME \
                    --restart unless-stopped \
                    --network observability \
                    -e OTEL_EXPORTER_OTLP_ENDPOINT=http://otel-collector:4318 \
                    -e OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf \
                    -p 5000:5000 \
                    $DOCKERHUB_USER/$IMAGE_NAME:$BUILD_NUMBER
                    sleep 5
                    curl -f http://localhost:5000/health
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the Jenkins console output.'
        }
    }
}
