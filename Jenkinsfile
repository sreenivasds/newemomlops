pipeline {
    agent any
    
    environment {
        DOCKER_IMAGE = "banking-churn-api:${env.BUILD_ID}"
    }
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        
        stage('Setup Environment') {
            steps {
                sh 'python -m venv venv'
                sh '. venv/bin/activate && pip install -r requirements.txt'
            }
        }
        
        stage('Run Tests') {
            steps {
                sh '. venv/bin/activate && pytest tests/'
            }
        }
        
        stage('Build Docker Image') {
            steps {
                sh "docker build -t ${DOCKER_IMAGE} ."
            }
        }
        
        stage('Deploy') {
            steps {
                echo 'Deploying to staging environment...'
                // sh "docker run -d -p 8000:8000 ${DOCKER_IMAGE}"
            }
        }
    }
    
    post {
        always {
            echo 'Pipeline completed.'
        }
    }
}
