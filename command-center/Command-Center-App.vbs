' Command Center als App: startet den Server unsichtbar (falls er nicht laeuft) und oeffnet ein App-Fenster.
Set sh = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
dir = fso.GetParentFolderName(WScript.ScriptFullName)
sh.CurrentDirectory = dir
url = "http://127.0.0.1:8765"

Function Laeuft()
  On Error Resume Next
  Set h = CreateObject("MSXML2.ServerXMLHTTP")
  h.setTimeouts 500, 500, 500, 500
  h.open "GET", url, False
  h.send
  Laeuft = (Err.Number = 0)
  On Error GoTo 0
End Function

If Not Laeuft() Then
  sh.Run "cmd /c pyw server.py || pythonw server.py || py server.py", 0, False
  For i = 1 To 20
    WScript.Sleep 500
    If Laeuft() Then Exit For
  Next
End If

edge = sh.ExpandEnvironmentStrings("%ProgramFiles(x86)%") & "\Microsoft\Edge\Application\msedge.exe"
If Not fso.FileExists(edge) Then edge = sh.ExpandEnvironmentStrings("%ProgramFiles%") & "\Microsoft\Edge\Application\msedge.exe"
chrome = sh.ExpandEnvironmentStrings("%ProgramFiles%") & "\Google\Chrome\Application\chrome.exe"
If fso.FileExists(edge) Then
  sh.Run """" & edge & """ --app=" & url, 1, False
ElseIf fso.FileExists(chrome) Then
  sh.Run """" & chrome & """ --app=" & url, 1, False
Else
  sh.Run url, 1, False
End If
