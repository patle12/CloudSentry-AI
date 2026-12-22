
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

        stage('Automated Tests') {
            steps {
                echo 'Running CloudSentry AI automated tests'
                sh 'docker run --rm cloudsentry-ai:jenkins python -m unittest discover -s tests -v'
            }
        }

        stage('Application Health Test') {
            steps {
                echo 'Checking existing CloudSentry API'
                sh 'curl -f http://host.docker.internal:5000/health'
            }
        }

        stage('Deploy Application') {
            steps {
                withCredentials([
                    file(credentialsId: 'gmail-token', variable: 'GMAIL_TOKEN_FILE'),
                    string(credentialsId: 'gmail-sender', variable: 'SENDER_EMAIL'),
                    string(credentialsId: 'gmail-receiver', variable: 'RECEIVER_EMAIL')
                ]) {
                    sh '''
                        set +x

                        docker rm -f cloudsentry-deploy || true

                        docker create \
                          --restart unless-stopped \
                          --name cloudsentry-deploy \
                          -p 5001:5000 \
                          -e SENDER_EMAIL="$SENDER_EMAIL" \
                          -e RECEIVER_EMAIL="$RECEIVER_EMAIL" \
                          -e TOKEN_FILE=/app/token.json \
                          cloudsentry-ai:jenkins

                        docker cp "$GMAIL_TOKEN_FILE" cloudsentry-deploy:/app/token.json

                        docker start cloudsentry-deploy
                    '''
                }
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
