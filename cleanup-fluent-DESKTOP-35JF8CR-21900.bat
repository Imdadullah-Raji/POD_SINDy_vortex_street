echo off
set LOCALHOST=%COMPUTERNAME%
set KILL_CMD="D:\ANSYS_2025R2\ANSYS Inc\ANSYS Student\v252\fluent/ntbin/win64/winkill.exe"

start "tell.exe" /B "D:\ANSYS_2025R2\ANSYS Inc\ANSYS Student\v252\fluent\ntbin\win64\tell.exe" DESKTOP-35JF8CR 56038 CLEANUP_EXITING
timeout /t 1
"D:\ANSYS_2025R2\ANSYS Inc\ANSYS Student\v252\fluent\ntbin\win64\kill.exe" tell.exe
if /i "%LOCALHOST%"=="DESKTOP-35JF8CR" (%KILL_CMD% 23460) 
if /i "%LOCALHOST%"=="DESKTOP-35JF8CR" (%KILL_CMD% 22704) 
if /i "%LOCALHOST%"=="DESKTOP-35JF8CR" (%KILL_CMD% 10496) 
if /i "%LOCALHOST%"=="DESKTOP-35JF8CR" (%KILL_CMD% 10376) 
if /i "%LOCALHOST%"=="DESKTOP-35JF8CR" (%KILL_CMD% 21900) 
if /i "%LOCALHOST%"=="DESKTOP-35JF8CR" (%KILL_CMD% 2844)
del "D:\ddse\pod_vortex_street\cleanup-fluent-DESKTOP-35JF8CR-21900.bat"
