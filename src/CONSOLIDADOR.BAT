@echo off
echo ================================
echo  EJECUCION CONSOLIDADOR
echo ================================

REM === Obtener usuario de Windows ===
set USERNAME_WIN=%USERNAME%
echo Usuario detectado: %USERNAME_WIN%

REM === Definir ruta del entorno virtual ===
set VENV_PATH=C:\Users\%USERNAME_WIN%\.env
set SCRIPT_DIR=%~dp0
echo Ruta del entorno virtual: %VENV_PATH%
echo Ruta del script: %SCRIPT_DIR%

REM === Definir ejecutable de Python 3.9.12 ===
set PYTHON_EXE=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python39\python.exe

REM === Crear entorno virtual si no existe ===
if not exist "%VENV_PATH%" (
    echo [INFO] Creando entorno virtual en %VENV_PATH% ...
    "%PYTHON_EXE%" -m venv "%VENV_PATH%"
    if errorlevel 1 (
        echo [ERROR] No se pudo crear el entorno virtual.
        pause
        exit /b 1
    )
) else (
    echo [OK] Entorno virtual encontrado.
)

REM === Activar entorno virtual ===
echo [INFO] Activando entorno virtual...
call "%VENV_PATH%\Scripts\activate.bat"
if errorlevel 1 (
    echo [ERROR] No se pudo activar el entorno virtual.
    pause
    exit /b 1
)
echo [OK] Entorno virtual activado.

REM === Actualizar pip ===
echo [INFO] Actualizando pip...
python -m pip install --upgrade pip -i https://artifactory.apps.bancolombia.com/api/pypi/python-org/simple --trusted-host artifactory.apps.bancolombia.com
if errorlevel 1 (
    echo [ERROR] No se pudo actualizar pip.
    pause
    exit /b 1
)
echo [OK] pip actualizado.

REM === Instalar dependencias ===
echo [INFO] Instalando dependencias desde requirements.txt...
pip install -r "%SCRIPT_DIR%requirements.txt" -i https://artifactory.apps.bancolombia.com/api/pypi/python-org/simple --trusted-host artifactory.apps.bancolombia.com
if errorlevel 1 (
    echo [ERROR] No se pudieron instalar las dependencias.
    pause
    exit /b 1
)
echo [OK] Dependencias instaladas.

REM === Ejecutar script principal ===
echo [INFO] Ejecutando script principal...
pushd "\\sbmdebns03\SOX\VP_SERV_CLI\DIR_SERV_FINAN\GCIA_SERV_CONTAB\SECC_CONCI_BANC\01_EUC\MTINT Bancolombia"
python "%SCRIPT_DIR%main.py"
if errorlevel 1 (
    echo [ERROR] El script principal terminó con errores.
    pause
    exit /b 1
)
echo [OK] Script ejecutado correctamente.

echo ================================
echo  FIN DEL SCRIPT - TODO OK
echo ================================
pause
 