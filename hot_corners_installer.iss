[Setup]
AppName=Kinetic Hot Corners
AppVersion=1.0
DefaultDirName={autopf}\KineticHotCorners
DefaultGroupName=Kinetic Hot Corners
UninstallDisplayIcon={app}\cursor.ico
Compression=lzma
SolidCompression=yes
OutputDir=userdocs:Inno Setup Outputs
OutputBaseFilename=HotCornersSetup
SetupIconFile="C:\Users\Edwin Joseph\Downloads\HotCornersSetup\cursor.ico"
; Added this to handle the HKCU/Admin warning we discussed
PrivilegesRequired=admin

[Files]
Source: "C:\Users\Edwin Joseph\Downloads\HotCornersSetup\hot_corners.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "C:\Users\Edwin Joseph\Downloads\HotCornersSetup\cursor.ico"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Kinetic Hot Corners"; Filename: "{app}\hot_corners.exe"
Name: "{group}\{cm:UninstallProgram,Kinetic Hot Corners}"; Filename: "{uninstallexe}"

[Tasks]
Name: "startupicon"; Description: "Launch on Windows Startup"; GroupDescription: "Additional options:";

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; \
    ValueType: string; ValueName: "KineticHotCorners"; \
    ValueData: """{app}\hot_corners.exe"""; \
    Tasks: startupicon; Flags: uninsdeletevalue

[Run]
Filename: "{app}\hot_corners.exe"; Description: "Launch Kinetic Hot Corners now"; Flags: nowait postinstall skipifsilent

[Code]
function InitializeUninstall(): Boolean;
var
  ResultCode: Integer;
begin
  // Force kill the app so files aren't locked during uninstallation
  Exec('taskkill.exe', '/f /im hot_corners.exe', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);
  
  // FIX: Changed '=' to ':=' to resolve Internal Error (20)
  Result := True;
end;