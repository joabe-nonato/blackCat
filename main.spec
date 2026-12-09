# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.building.datastruct import Tree

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
    ('configuracao', 'configuracao'),
    ('executar', 'executar'),
    ('fila', 'fila'),
    ('modelos', 'modelos'),
],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

a.datas += Tree('configuracao', prefix='configuracao')
a.datas += Tree('executar', prefix='executar')
a.datas += Tree('fila', prefix='fila')
a.datas += Tree('logs', prefix='logs')

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='litleBlackCat',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='main',
)
