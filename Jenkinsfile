
pipeline {
    agent any

    tools {
        sonarScanner 'SonarScanner'
    }

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/pksahoo2022/devsecops-secret-scanning.git'
            }
        }

        stage('Gitleaks Secret Scanning') {
            steps {
                echo 'Scanning repository for exposed secrets...'
                sh 'gitleaks detect --source . --verbose'
            }
        }

        stage('SonarQube Analysis') {
            steps {
                echo 'Starting SonarQube analysis...'

                withSonarQubeEnv('SonarQube-EC2') {
                    sh 'sonar-scanner'
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 5, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
                }
            }
        }
    }

    post {
        success {
            echo 'DevSecOps pipeline completed successfully.'
        }

        failure {
            echo 'DevSecOps pipeline failed. Check the stage logs.'
        }

        always {
            echo 'Pipeline execution completed.'
        }
    }
}
