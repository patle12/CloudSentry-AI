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