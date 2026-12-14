// Integración continua del proyecto SaludDigital_2026 (Jenkins en Windows)
pipeline {
    agent any

    triggers {
        // Revisa GitHub cada 2 minutos y construye cuando hay commits nuevos
        pollSCM('H/2 * * * *')
    }

    environment {
        // Python del entorno virtual del proyecto (Jenkins corre en la misma PC)
        PYTHON = 'C:\\Users\\JOSE\\Desktop\\Topicos Inteligencia de Negocios\\Evaluavion\\SaludDigital_2026\\.venv\\Scripts\\python.exe'
        // Base de MongoDB aparte, para que las pruebas no toquen la base del proyecto
        MONGO_DB = 'SaludDigital_2026_ci'
        PYTHONUTF8 = '1'
        // Jenkins corre como la cuenta SYSTEM de Windows: Jupyter no puede restringir el archivo
        // de conexión del kernel a ese "usuario" (WinError 1332), así que se omite ese paso
        JUPYTER_ALLOW_INSECURE_WRITES = '1'
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage('Entorno') {
            steps { bat '"%PYTHON%" main.py --entorno' }
        }
        stage('Fases 1-2: estructura y esquema') {
            steps { bat '"%PYTHON%" main.py --fase 1 --fase 2' }
        }
        stage('Fase 3: datos simulados') {
            steps { bat '"%PYTHON%" main.py --fase 3' }
        }
        stage('Fase 4: ETL') {
            steps { bat '"%PYTHON%" main.py --fase 4' }
        }
        stage('Fase 5: MongoDB') {
            steps { bat '"%PYTHON%" main.py --fase 5' }
        }
        stage('Fase 6: reportes') {
            steps { bat '"%PYTHON%" main.py --fase 6' }
        }
        stage('Validación') {
            steps { bat '"%PYTHON%" main.py --validar' }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'reports/*.png, database/pacientes_clean.csv', fingerprint: true
        }
    }
}
