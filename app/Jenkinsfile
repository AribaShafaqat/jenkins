pipeline {
  agent any
  options { timestamps() }
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Build Image') {
      steps {
        sh 'docker build --pull --no-cache -t demo-flask:latest .'
      }
    }
    stage('Deploy Container') {
      steps {
        sh 'docker stop demo-flask || true'
        sh 'docker rm demo-flask || true'
        sh 'docker run -d --name demo-flask -p 5000:5000 demo-flask:latest'
      }
    }
  }
}
