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
                    ssh $APP_HOST "cd /opt/orderapp && git rev-parse HEAD > ~/last_good && git fetch origin && git reset --hard $GIT_COMMIT && venv/bin/pip install -r requirements.txt && sudo systemctl restart orderapp"
                '''
            }
        }

        stage('Check') {
            steps {
                sh '''
                    ssh $APP_HOST "curl -fsS --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8000/health"
                '''
            }
            post {
                failure {
                    echo 'Health check failed. Rolling back to the previous version.'
                    sh '''
                        ssh $APP_HOST 'cd /opt/orderapp && git reset --hard $(cat ~/last_good) && venv/bin/pip install -r requirements.txt && sudo systemctl reset-failed orderapp && sudo systemctl restart orderapp'
                    '''
                }
            }
        }
    }

    post {
        success { echo 'Deployment completed successfully.' }
        failure { echo 'Pipeline failed. Check the Console Output for details.' }
    }
}
