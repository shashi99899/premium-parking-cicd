pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        APP_NAME = 'premium-parking'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            steps {
                sh 'python3 -m py_compile app.py'
                echo 'Python syntax validation passed'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${APP_NAME}:${BUILD_NUMBER} .'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    set -eu

                    IMAGE="${APP_NAME}:${BUILD_NUMBER}"

                    docker rm -f premium-parking-candidate >/dev/null 2>&1 || true

                    docker run -d \
                      --name premium-parking-candidate \
                      -p 5001:5000 \
                      -e APP_VERSION="${BUILD_NUMBER}" \
                      -e ENVIRONMENT=Production \
                      -e GIT_COMMIT="${GIT_COMMIT}" \
                      -e DEPLOYED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
                      "$IMAGE"

                    for i in $(seq 1 20); do
                        if curl -fsS http://127.0.0.1:5001/health; then
                            break
                        fi
                        sleep 2
                    done

                    curl -fsS http://127.0.0.1:5001/health

                    docker rm -f premium-parking-candidate

                    docker rm -f premium-parking >/dev/null 2>&1 || true

                    docker run -d \
                      --restart unless-stopped \
                      --name premium-parking \
                      -p 5000:5000 \
                      -e APP_VERSION="${BUILD_NUMBER}" \
                      -e ENVIRONMENT=Production \
                      -e GIT_COMMIT="${GIT_COMMIT}" \
                      -e DEPLOYED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
                      "$IMAGE"

                    for i in $(seq 1 20); do
                        if curl -fsS http://127.0.0.1:5000/health; then
                            exit 0
                        fi
                        sleep 2
                    done

                    echo "Production health check failed"
                    exit 1
                '''
            }
        }
    }

    post {
        always {
            sh 'docker rm -f premium-parking-candidate >/dev/null 2>&1 || true'
        }
        success {
            echo 'Premium Parking deployment successful!'
        }
        failure {
            echo 'Pipeline failed. Check Jenkins console output.'
        }
    }
}
