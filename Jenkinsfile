@'
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timeout(time: 15, unit: 'MINUTES')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Test Flask Application') {
            steps {
                sh '''
                    .venv/bin/python -m py_compile app.py
                    .venv/bin/python -c "from app import app; client = app.test_client(); response = client.get('/health'); assert response.status_code == 200; print(response.get_json())"
                '''
            }
        }

        stage('Prepare Deployment') {
            steps {
                sh '''
                    cp app.py requirements.txt /opt/jenkins-deploy/flask/
                '''
            }
        }

        stage('Deploy Flask') {
            steps {
                sh '''
                    sudo /usr/local/sbin/jenkins-deploy flask
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    curl --fail --silent http://localhost:5000/health
                '''
            }
        }
    }

    post {
        success {
            echo 'Flask CI/CD pipeline completed successfully!'
        }
        failure {
            echo 'Flask CI/CD pipeline failed. Check the console output.'
        }
    }
}
'@ | Set-Content -Path .\Jenkinsfile -Encoding utf8