
pipeline {
    agent any

    options {
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'CloudSentry AI - GitHub Checkout Successful'
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building CloudSentry AI Docker Image'
                sh 'docker build -t cloudsentry-ai:jenkins .'
            }
        }

        stage('Application Health Test') {
            steps {
                echo 'Checking CloudSentry API Health'
                sh 'curl -f http://host.docker.internal:5000/health'
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying CloudSentry AI'

                sh 'docker rm -f cloudsentry-deploy || true'
                sh 'docker run -d --restart unless-stopped --name cloudsentry-deploy -p 5001:5000 cloudsentry-ai:jenkins'
            }
        }

        stage('Deployment Health Check') {
            steps {
                echo 'Checking deployed application health'

                sh '''
                    for i in $(seq 1 12); do
                        if curl -fsS http://host.docker.internal:5001/health; then
                            echo "Deployment health check passed"
                            exit 0
                        fi

                        echo "Waiting for application... attempt $i/12"
                        sleep 5
                    done

                    echo "Deployment health check failed"
                    docker logs --tail 50 cloudsentry-deploy || true
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'CloudSentry AI Docker Pipeline Completed Successfully!'
        }

        failure {
            echo 'CloudSentry AI Pipeline Failed!'
        }
    }
}
