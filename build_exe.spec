# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for InterviewHelperAI
Builds standalone Windows executable
"""

import sys
from PyInstaller.utils.hooks import collect_submodules, collect_data_files

block_cipher = None

# Collect all required data and modules
datas = [
    ('src', 'src'),
    ('.env.example', '.'),
    ('README.md', '.'),
    ('LICENSE', '.'),
]

# Add data files from installed packages
datas += collect_data_files('PyQt6')
datas += collect_data_files('openai')
datas += collect_data_files('google')
datas += collect_data_files('anthropic')

# Hidden imports
hiddenimports = [
    'PyQt6',
    'PyQt6.QtCore',
    'PyQt6.QtGui',
    'PyQt6.QtWidgets',
    'PyQt6.QtWebEngineWidgets',
    'openai',
    'google.cloud.speech',
    'google.generativeai',
    'anthropic',
    'pyaudio',
    'numpy',
    'scipy',
    'PIL',
    'cv2',
    'mss',
    'pynput',
    'psutil',
    'loguru',
    'dotenv',
]

a = Analysis(
    ['run.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludedimports=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='InterviewHelperAI',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # No console window
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
