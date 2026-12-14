@echo off
py -m unittest discover -s tests -v
if errorlevel 1 exit /b 1
py src\app.py --test
