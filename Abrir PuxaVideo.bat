@echo off
rem Abre o PuxaVideo sem janela preta (alternativa ao atalho).
cd /d "%~dp0"
start "" pythonw "%~dp0puxavideo.pyw"
