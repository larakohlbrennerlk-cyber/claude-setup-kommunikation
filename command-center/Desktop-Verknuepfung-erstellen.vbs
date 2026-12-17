' Legt auf dem Desktop die Verknuepfung "Command Center" an. Einmal doppelklicken.
Set sh = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
dir = fso.GetParentFolderName(WScript.ScriptFullName)
edge = sh.ExpandEnvironmentStrings("%ProgramFiles(x86)%") & "\Microsoft\Edge\Application\msedge.exe"
If Not fso.FileExists(edge) Then edge = sh.ExpandEnvironmentStrings("%ProgramFiles%") & "\Microsoft\Edge\Application\msedge.exe"
Set l = sh.CreateShortcut(sh.SpecialFolders("Desktop") & "\Command Center.lnk")
l.TargetPath = "wscript.exe"
l.Arguments = """" & dir & "\Command-Center-App.vbs"""
l.WorkingDirectory = dir
If fso.FileExists(edge) Then l.IconLocation = edge & ",0"
l.Description = "Command Center"
l.Save
MsgBox "Fertig: Auf dem Desktop liegt jetzt ""Command Center"". Dort doppelklicken zum Starten.", 64, "Command Center"
