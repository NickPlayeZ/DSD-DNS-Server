# -*- mode: python -*-

import sys

a = Analysis(['DSD-DNS-Server.py'],
             pathex=[],
             binaries=[],
             datas=[],
             hiddenimports=['dnslib', 'requests'],
             hookspath=[],
             runtime_hooks=[],
             excludes=[],
             noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz,
          a.scripts,
          a.binaries,
          a.datas,
          [],
          name='dsd-dns-server',
          debug=False,
          bootloader_ignore_signals=False,
          strip=False,
          upx=True,
          runtime_tmpdir=None,
          console=True,
          icon='dsd.ico' if sys.platform == 'win32' else None)
