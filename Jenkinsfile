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

    stage('Test') {
      steps {
        echo "===TEST==="
        sh 'python3 -m pytest test_app.py -v --cov=app --cov-report=xml'
      }
    }

    stage('SonarQube Analysis') {
      steps {
        withSonarQubeEnv('SonarQube') {
          sh "${tool('SonarScanner')}/bin/sonar-scanner"
        }
      }
    }

    stage('Quality Gate') {
      steps {
        timeout(time: 2, unit: 'MINUTES') {
          waitForQualityGate abortPipeline: true
        }
      }
    }

    // stage('Docker Build') {
    //   steps {
    //     echo "===Docker Build==="
    //     sh "docker build -t ${REGISTRY}/${APP_NAME}:${BUILD_NUMBER} -t ${REGISTRY}/${APP_NAME}:latest ."
    //   }
    // }

    // stage('Push to Registry') {
    //   steps {
    //     echo "=== Push to Registry==="
    //     sh "docker push ${REGISTRY}/${APP_NAME}:${BUILD_NUMBER}"
    //     sh "docker push ${REGISTRY}/${APP_NAME}:latest"
    //   }
    // }

    stage('Docker Build') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
          sh 'docker build -t ${DOCKER_USER}/${APP_NAME}:${BUILD_NUMBER} -t ${DOCKER_USER}/${APP_NAME}:latest .'
        }
      }
    }

    stage('Push to Dockerhub') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
          sh 'echo $DOCKER_PASS | docker login -u $DOCKER_USER --password-stdin'
          sh "docker push ${DOCKER_USER}/${APP_NAME}:${BUILD_NUMBER}"
          sh "docker push ${DOCKER_USER}/${APP_NAME}:latest"          
        }
      }
    }

    stage('Deploy') {
      steps {
        echo "===DEPLOY==="
        sh "docker rm -f ${APP_NAME} || true"
        withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
          sh "docker run -d --name ${APP_NAME} -p 5002:5002 -e APP_VERSION=${BUILD_NUMBER} ${DOCKER_USER}/${APP_NAME}:${BUILD_NUMBER}"
        }
        sh "sleep 3"
        sh "docker ps --filter name=${APP_NAME} --format 'Container: {{.Names}} | Status: {{.Status}} | Ports: {{.Ports}}'"

        echo "App deployed at http://localhost:5002"

      }
    }
  }
  post {
    success { echo 'Deployment Success!' }
    failure { echo 'Pipeline failed!' }
  }
}
