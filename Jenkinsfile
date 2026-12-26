pipeline {
  agent { label 'agent-3' }

  environment {
    REGISTRY = 'localhost:5001'
    APP_NAME = 'sample-flask-app'
  }

  stages {
    stage('Build') {
      steps {
        echo "===BUILD STAGE==="
        sh 'python3 --version'
      }
    }

    stage('Docker Build') {
      steps {
        echo "===Docker Build==="
        sh "docker build -t ${REGISTRY}/${APP_NAME}:${BUILD_NUMBER} -t ${REGISTRY}/${APP_NAME}:latest ."
      }
    }

    stage('Push to Registry') {
      steps {
        echo "=== Push to Registry==="
        sh "docker push ${REGISTRY}:${APP_NAME}:${BUILD_NUMBER}"
        sh "docker push ${REGISTRY}:${APP_NAME}:latest"
      }
    }

    stage('Deploy') {
      steps {
        echo "===DEPLOY==="
        sh "docker rm -f ${APP_NAME} || true"
        sh "docker run -d --name ${APP_NAME} -p 5002:5002 -e APP_VERSION=${BUILD_NUMBER} ${REGISTRY}/${APP_NAME}:${BUILD_NUMBER}"
        sh "sleep 3"
        sh "docker ps --filter name=${APP_NAME} --format 'Container: {{.Names}} | Status: {{.Status}} | Ports: {{.Ports}}'"

        echo "App deployed at http://localhost:5002"

      }
    }

    post {
      success { echo 'Deployment Success!' }
      failure { echo 'Pipeline failed!' }
    }
  }
}
