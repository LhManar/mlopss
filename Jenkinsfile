// Le pipeline est décrit dans un fichier versionné.
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage('Installer') {
            steps {
                // Appeler directement les programmes de l'environnement virtuel.
                sh 'python3 -m venv venv'
                sh 'venv/bin/pip install -r requirements.txt -r requirements-dev.txt'
            }
        }

        stage('Entrainer') {
            steps {
                sh 'venv/bin/python entrainer_ci.py'
            }
        }

        stage('Tests') {
            steps {
                sh 'venv/bin/pytest test_ci.py -v --junitxml=rapport.xml'
            }
            post {
                always {
                    junit 'rapport.xml'
                }
            }
        }

        stage('Image Docker') {
            steps {
                sh 'docker build -t churn-api:$BUILD_NUMBER .'
            }
        }

        stage('Publier sur GHCR') {
            when { branch 'develop' }
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'github-pat',
                    usernameVariable: 'GH_USER',
                    passwordVariable: 'GH_TOKEN'
                )]) {
                    sh '''
                        set +x
                        printf '%s\\n' "$GH_TOKEN" | docker login ghcr.io -u "$GH_USER" --password-stdin
                        IMAGE="ghcr.io/$(printf '%s' "$GH_USER" | tr '[:upper:]' '[:lower:]')/churn-api:jenkins-$BUILD_NUMBER"
                        docker tag "churn-api:$BUILD_NUMBER" "$IMAGE"
                        docker push "$IMAGE"
                    '''
                }
            }
            post {
                always {
                    sh 'docker logout ghcr.io'
                }
            }
        }
    }

    post {
        success { echo 'Pipeline terminé avec succès' }
        failure { echo "Pipeline en échec. Ouvrez le journal de l'étape en rouge." }
    }
}
