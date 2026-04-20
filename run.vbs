Dim objShell, objFSO, strScriptPath, result
Set objShell = WScript.CreateObject("WScript.Shell")
Set objFSO = WScript.CreateObject("Scripting.FileSystemObject")

strScriptPath = objShell.CurrentDirectory & "\search_app.py"

' Check if Python is installed
On Error Resume Next
result = objShell.Run("python --version", 0, True)
If Err.Number <> 0 Then
    MsgBox "ERROR: Python is not installed or not in PATH!" & vbCrLf & vbCrLf & "Please install Python from: https://www.python.org/downloads/", vbCritical, "Python Not Found"
    WScript.Quit 1
End If
On Error GoTo 0

' Check if script exists
If Not objFSO.FileExists(strScriptPath) Then
    MsgBox "ERROR: search_app.py not found!" & vbCrLf & "Path: " & strScriptPath, vbCritical, "File Not Found"
    WScript.Quit 1
End If

' Run the app
objShell.Run "python """ & strScriptPath & """", 1, False
