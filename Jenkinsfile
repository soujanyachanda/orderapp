pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    environment {
        APP_HOST = 'ubuntu@172.31.5.27'
    }

    stages {
        stage('Test') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r requirements.txt
                    venv/bin/pytest
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    ssh $APP_HOST "cd /opt/orderapp && git pull --ff-only && venv/bin/pip install -r requirements.txt && sudo systemctl restart orderapp"
                '''
            }
        }

        stage('Check') {
            steps {
                sh '''
                    ssh $APP_HOST "curl -fsS --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8000/health"
                '''
            }
        }
    }

    post {
        success { echo 'Deployment completed successfully.' }
        failure { echo 'Pipeline failed. Check the Console Output for details.' }
    }
}
