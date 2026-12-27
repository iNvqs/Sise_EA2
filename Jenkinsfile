pipeline {
    agent any
    options { disableConcurrentBuilds() }
    environment {
        TF_VAR_aws_endpoint = 'http://floci:4566'
        STATE = '/var/jenkins_home/sise-ea2/terraform.tfstate'
    }
    stages {
        stage('Revision') { steps { sh 'git rev-parse HEAD' } }
        stage('Tests')    { steps { sh 'python3 -m unittest discover -s tests -v' } }
        stage('Paquete')  { steps { sh 'python3 scripts/pack.py' } }
        stage('FLOCI')    { steps { sh 'docker compose up -d --no-recreate --wait floci' } }
        stage('Terraform') {
            steps {
                sh '''
                    mkdir -p "$(dirname "$STATE")"
                    cd terraform
                    if [ -f "$STATE" ]; then cp "$STATE" terraform.tfstate; fi
                    trap 'if [ -f terraform.tfstate ]; then cp terraform.tfstate "$STATE"; fi' EXIT
                    terraform init -input=false
                    terraform validate
                    terraform plan -input=false -out=sise.tfplan
                    terraform apply -input=false sise.tfplan
                '''
            }
        }
        stage('Docker') {
            steps {
                sh '''
                    export IMAGE_TAG="$(git rev-parse --short HEAD)"
                    export API_BASE_URL="$(terraform -chdir=terraform output -raw api_base_url_internal)"
                    docker compose up -d --build --wait frontend
                    docker compose ps
                '''
            }
        }
        stage('Smoke') {
            steps {
                sh 'python3 scripts/smoke.py "$(terraform -chdir=terraform output -raw api_base_url)"'
                sh 'python3 scripts/smoke.py http://frontend:8080/api'
            }
        }
    }
    post {
        success { archiveArtifacts artifacts: 'dist/lambda.zip', fingerprint: true }
    }
}