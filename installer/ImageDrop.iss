#include "generated.iss"

[Setup]
AppId={{A170F6C4-87DD-4372-B0DB-835DDDB1A513}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppName}
AppComments={#MyProductDescription}
LicenseFile=..\LICENSE
InfoBeforeFile=PrivacyNotice.txt
DefaultDirName={localappdata}\Image Drop
DefaultGroupName=Image Drop
DisableDirPage=yes
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=..\installer-output
OutputBaseFilename=Image-Drop-Setup
SetupIconFile=..\Image-Drop.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
AppMutex=Local\ImageDrop-WatchedFolder
UninstallDisplayIcon={app}\Image Drop.exe
SetupLogging=yes
MinVersion=10.0
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Tasks]
Name: "desktopapp"; Description: "Create an Image Drop desktop shortcut"; GroupDescription: "Desktop shortcuts:"
Name: "desktopdrop"; Description: "Create a Drop Images Here desktop shortcut"; GroupDescription: "Desktop shortcuts:"
Name: "startup"; Description: "Start Image Drop when I sign in"; GroupDescription: "Startup:"; Flags: unchecked

; Remove only program-runtime files from previous builds before copying the
; replacement runtime. User data is stored separately under Pictures\Image Drop
; and is intentionally never included here.
[InstallDelete]
Type: files; Name: "{app}\Image Drop.exe"
Type: filesandordirs; Name: "{app}\_internal"
Type: files; Name: "{app}\Image Drop.exe.update"
Type: files; Name: "{app}\Image Drop.exe.backup"

[Files]
Source: "..\dist\release\Image Drop\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Dirs]
Name: "{code:GetDropFolder}"
Name: "{code:GetFinishedFolder}"
Name: "{code:GetArchiveFolder}"
Name: "{code:GetAttentionFolder}"

[Icons]
Name: "{autodesktop}\Image Drop"; Filename: "{app}\Image Drop.exe"; WorkingDir: "{app}"; IconFilename: "{app}\Image Drop.exe"; IconIndex: 0; Comment: "Image Drop"; Tasks: desktopapp
Name: "{autodesktop}\Drop Images Here"; Filename: "{code:GetDropFolder}"; Comment: "Drop images here for conversion"; Tasks: desktopdrop
Name: "{autostartup}\Image Drop"; Filename: "{app}\Image Drop.exe"; WorkingDir: "{app}"; IconFilename: "{app}\Image Drop.exe"; IconIndex: 0; Comment: "Image Drop"; Tasks: startup
Name: "{group}\Image Drop"; Filename: "{app}\Image Drop.exe"; WorkingDir: "{app}"; IconFilename: "{app}\Image Drop.exe"; IconIndex: 0
Name: "{group}\Uninstall Image Drop"; Filename: "{uninstallexe}"

[Run]
Filename: "{app}\Image Drop.exe"; Description: "Open Image Drop now"; Flags: nowait postinstall skipifsilent

[Code]
procedure ReplaceEnvironmentToken(var Value: string; Token: string; Replacement: string);
begin
  if Replacement <> '' then
    StringChangeEx(Value, Token, Replacement, True);
end;

function GetPicturesFolder(Param: string): string;
var
  Value: string;
begin
  if RegQueryStringValue(
    HKCU,
    'Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders',
    'My Pictures',
    Value
  ) then
  begin
    ReplaceEnvironmentToken(Value, '%USERPROFILE%', ExpandConstant('{%USERPROFILE|}'));
    ReplaceEnvironmentToken(Value, '%OneDrive%', ExpandConstant('{%OneDrive|}'));
    ReplaceEnvironmentToken(Value, '%OneDriveConsumer%', ExpandConstant('{%OneDriveConsumer|}'));
    ReplaceEnvironmentToken(Value, '%OneDriveCommercial%', ExpandConstant('{%OneDriveCommercial|}'));
    Result := Value;
  end
  else
    Result := ExpandConstant('{userprofile}\Pictures');
end;

function GetDataRoot(Param: string): string;
begin
  Result := ExpandConstant('{param:DataRoot|}');
  if Result = '' then
    Result := AddBackslash(GetPicturesFolder('')) + 'Image Drop';
end;

function GetDropFolder(Param: string): string;
begin
  Result := AddBackslash(GetDataRoot('')) + 'Drop Images Here';
end;

function GetFinishedFolder(Param: string): string;
begin
  Result := AddBackslash(GetDataRoot('')) + 'Finished';
end;

function GetArchiveFolder(Param: string): string;
begin
  Result := AddBackslash(GetDataRoot('')) + 'Originals Archive';
end;

function GetAttentionFolder(Param: string): string;
begin
  Result := AddBackslash(GetDataRoot('')) + 'Needs Attention';
end;
