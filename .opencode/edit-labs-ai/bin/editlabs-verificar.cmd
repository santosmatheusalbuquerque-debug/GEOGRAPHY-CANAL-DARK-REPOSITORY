@echo off
rem Atalho do Windows para o lancador (script bash): usa o Git Bash que o Claude Code ja exige.
setlocal
set "BASH_EXE=%ProgramFiles%\Git\bin\bash.exe"
if not exist "%BASH_EXE%" set "BASH_EXE=%ProgramFiles(x86)%\Git\bin\bash.exe"
if not exist "%BASH_EXE%" set "BASH_EXE=bash"
set "AQUI=%~dp0"
"%BASH_EXE%" "%AQUI:\=/%editlabs-verificar" %*
exit /b %ERRORLEVEL%
