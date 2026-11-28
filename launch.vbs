' CSV Converter Pro - Silent Launcher
' This script runs the app without showing the command prompt

Set oShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
oShell.Run "cmd /c cd /d """ & strPath & """ && python app.py", 0, False
