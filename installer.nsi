; NSIS Installer Script for InterviewHelperAI
; Install this with: choco install nsis

!include "MUI2.nsh"
!include "x64.nsh"

; Define version (passed from CI/CD or hardcoded)
!ifndef VERSION
  !define VERSION "1.0.0"
!endif

; Basic settings
Name "InterviewHelperAI"
OutFile "InterviewHelperAI-installer-${VERSION}.exe"
InstallDir "$PROGRAMFILES\InterviewHelperAI"
InstallDirRegKey HKCU "Software\InterviewHelperAI" ""

; MUI Settings
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"

; Installer sections
Section "Install"
  SetOutPath "$INSTDIR"
  
  ; Copy executable and files
  File "dist\InterviewHelperAI.exe"
  File ".env.example"
  File "README.md"
  File "GETTING_STARTED.md"
  File "LICENSE"
  
  ; Create start menu shortcuts
  CreateDirectory "$SMPROGRAMS\InterviewHelperAI"
  CreateShortcut "$SMPROGRAMS\InterviewHelperAI\InterviewHelperAI.lnk" "$INSTDIR\InterviewHelperAI.exe"
  CreateShortcut "$SMPROGRAMS\InterviewHelperAI\Uninstall.lnk" "$INSTDIR\uninstall.exe"
  
  ; Create desktop shortcut (optional)
  CreateShortcut "$DESKTOP\InterviewHelperAI.lnk" "$INSTDIR\InterviewHelperAI.exe"
  
  ; Write registry for uninstall
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\InterviewHelperAI" "DisplayName" "InterviewHelperAI"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\InterviewHelperAI" "UninstallString" "$INSTDIR\uninstall.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\InterviewHelperAI" "DisplayVersion" "${VERSION}"
  
  ; Create uninstaller
  WriteUninstaller "$INSTDIR\uninstall.exe"
SectionEnd

; Uninstaller
Section "Uninstall"
  Delete "$INSTDIR\InterviewHelperAI.exe"
  Delete "$INSTDIR\.env.example"
  Delete "$INSTDIR\README.md"
  Delete "$INSTDIR\GETTING_STARTED.md"
  Delete "$INSTDIR\LICENSE"
  Delete "$INSTDIR\uninstall.exe"
  RMDir "$INSTDIR"
  
  Delete "$SMPROGRAMS\InterviewHelperAI\InterviewHelperAI.lnk"
  Delete "$SMPROGRAMS\InterviewHelperAI\Uninstall.lnk"
  RMDir "$SMPROGRAMS\InterviewHelperAI"
  
  Delete "$DESKTOP\InterviewHelperAI.lnk"
  
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\InterviewHelperAI"
SectionEnd
