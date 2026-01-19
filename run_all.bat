@echo off
echo Menjalankan Ekosistem Microservices FastAPI...

:: 1. Menjalankan Microservice 1 (Port 5051)
start "MS1 - Master DB-A" cmd /k "cd SiteA\MS1 && python ms1.py"

:: 2. Menjalankan Microservice 2 (Port 5052)
start "MS2 - Read Replica" cmd /k "cd SiteA\MS2 && python ms2.py"

:: 3. Menjalankan Microservice 3 (Port 5053)
start "MS3 - DB-B" cmd /k "cd SiteB\MS3 && python ms3.py"

:: 4. Menjalankan Gateway APPX (Port 8000)
start "APPX - Gateway" cmd /k "cd APPX && python appx.py"

echo Semua server sedang dalam proses dijalankan.
echo Akses aplikasi di http://127.0.0.1:8000
pause