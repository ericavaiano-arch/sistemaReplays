# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec para Soccer Replay (Windows x64).
Gera: dist/SoccerReplay/SoccerReplay.exe  (modo --onedir)

Para buildar:
    pip install pyinstaller imageio[ffmpeg]
    pyinstaller soccer_replay.spec
"""

import os
import sys
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

block_cipher = None

# Coleta certificados do certifi (necessário para TLS no Windows)
import certifi
certifi_cacert = certifi.where()

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[],
    datas=[
        (certifi_cacert, "certifi"),
        (".env.example", "."),
    ],
    hiddenimports=[
        # OpenCV
        "cv2",
        "cv2.cv2",
        # boto3 / botocore
        "boto3",
        "botocore",
        "botocore.httpsession",
        "botocore.retryhandler",
        "botocore.translate",
        "s3transfer",
        "s3transfer.tasks",
        "s3transfer.upload",
        # dotenv
        "dotenv",
        # imageio / ffmpeg
        "imageio",
        "imageio.plugins",
        "imageio.plugins.ffmpeg",
        # Outros
        "urllib3",
        "certifi",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "tkinter",
        "matplotlib",
        "numpy.distutils",
        "test",
        "unittest",
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="SoccerReplay",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,          # app de terminal — mantém janela do console
    icon=None,
    version=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="SoccerReplay",
)
