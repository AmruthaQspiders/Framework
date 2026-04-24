// ============================================================
//  USE THIS: Pipeline script from SCM
//  Fix: Uses 'py' launcher (Windows Python Launcher) which
//       works even when 'python' is not in Jenkins PATH
// ============================================================

pipeline {
    agent any

    environment {
        VENV_DIR     = '.venv'
        REPORTS_DIR  = 'reports'
        TEST_DIR     = 'tests'
        HTML_REPORT  = 'reports\\test_report.html'
        JUNIT_REPORT = 'reports\\junit_report.xml'
    }

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    stages {

        stage('Checkout') {
            steps {
                echo '>>> Checking out source code from SCM...'
                checkout scm
            }
        }

        stage('Verify Python') {
            steps {
                echo '>>> Checking Python installation...'
                bat '''
                    @echo off
                    where py >nul 2>&1 && (
                        echo [INFO] Using Windows Python Launcher
                        py --version
                    ) || (
                        echo [ERROR] Python not found in PATH!
                        echo Please install Python and add it to system PATH
                        exit /b 1
                    )
                '''
            }
        }

        stage('Setup Python venv') {
            steps {
                echo '>>> Creating virtual environment...'
                bat '''
                    @echo off
                    py -m venv .venv
                    call .venv\\Scripts\\activate.bat
                    py -m pip install --upgrade pip
                    echo [OK] venv created and pip upgraded
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                echo '>>> Installing dependencies...'
                bat '''
                    @echo off
                    call .venv\\Scripts\\activate.bat
                    pip install -r requirements.txt
                    pip install pytest pytest-html
                    echo [OK] Dependencies installed
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo '>>> Running pytest...'
                bat '''
                    @echo off
                    call .venv\\Scripts\\activate.bat
                    if not exist reports mkdir reports
                    pytest tests ^
                        --html=reports\\test_report.html ^
                        --self-contained-html ^
                        --junitxml=reports\\junit_report.xml ^
                        -v ^
                        --tb=short
                '''
            }
        }

        stage('Publish Reports') {
            steps {
                junit allowEmptyResults: true, testResults: 'reports/junit_report.xml'
                publishHTML(target: [
                    allowMissing         : false,
                    alwaysLinkToLastBuild: true,
                    keepAll              : true,
                    reportDir            : 'reports',
                    reportFiles          : 'test_report.html',
                    reportName           : 'Pytest HTML Report'
                ])
            }
        }
    }

    post {
        always {
            echo '>>> Archiving reports...'
            archiveArtifacts artifacts: 'reports/**/*', allowEmptyArchive: true
            echo '>>> Cleaning up venv...'
            bat 'if exist .venv rmdir /s /q .venv'
        }
        success  { echo '✅ All tests passed!' }
        failure  { echo '❌ Some tests failed. Check the HTML report.' }
        unstable { echo '⚠️  Build unstable — check results.' }
    }
}
