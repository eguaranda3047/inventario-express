pipeline {
    agent any

    options {
        timestamps()
    }

    stages {
        stage('Validación del código') {
            steps {
                echo 'Validando estructura y sintaxis de Python...'
                bat 'python --version'
                bat 'python -m compileall -q src tests'
            }
        }

        stage('Instalación de dependencias') {
            steps {
                echo 'Instalando dependencias de la aplicación...'
                bat 'python -m pip install --upgrade pip'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Ejecución de pruebas') {
            steps {
                echo 'Resultado de las pruebas automatizadas'
                bat 'python -m unittest discover -s tests -v'
            }
        }

        stage('Construcción del proyecto') {
            steps {
                echo 'Preparando y compilando el proyecto...'
                bat 'python -m compileall -q src'
                bat 'if not exist dist mkdir dist'
                bat 'copy src\\app.py dist\\app.py'
            }
        }

       stage('Construcción de imagen Docker') {
    steps {
        echo 'Construyendo la imagen Docker...'

        bat '"C:\\Users\\user\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t inventario-express:1.0 .'
    }
}
        stage('Despliegue simulado') {
            steps {
                echo 'Despliegue realizado correctamente en ambiente de pruebas'
                bat 'echo Aplicacion: Inventario Express > deployment.txt'
                bat 'echo Imagen: inventario-express:1.0 >> deployment.txt'
                bat 'echo Ambiente: pruebas >> deployment.txt'
                archiveArtifacts artifacts: 'deployment.txt', fingerprint: true
            }
        }
    }

    post {
        success {
            echo 'Pipeline finalizado correctamente.'
        }
        failure {
            echo 'El pipeline fallo. Revisar la etapa marcada en rojo en Jenkins.'
        }
    }
}
