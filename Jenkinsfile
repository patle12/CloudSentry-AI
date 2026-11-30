pipeline {
    agent any

    options {
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'CloudSentry AI - GitHub Checkout Successful'
                sh 'pwd'
                sh 'ls -la'
            }
        }

        stage('Build') {
            steps {
                echo 'CloudSentry AI Build Stage Started'
                echo 'Preparing application for build'
            }
        }

        stage('Test') {
            steps {
                echo 'CloudSentry AI Test Stage Started'
                echo 'Basic pipeline test successful'
            }
        }
    }

    post {
        success {
            echo 'CloudSentry AI Pipeline Completed Successfully!'
        }

        failure {
            echo 'CloudSentry AI Pipeline Failed!'
        }
    }
}