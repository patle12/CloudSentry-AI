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

                sh 'curl -f http://host.docker.internal:5001/health'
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