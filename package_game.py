#!/usr/bin/env python3
"""
Package the game prototype for distribution.

Creates:
1. Standalone HTML file (self-contained)
2. Optional: Executable wrapper using PyInstaller
"""

import os
import shutil
from datetime import datetime


def create_standalone_html():
    """Create a polished standalone HTML file."""
    print("📦 Packaging game for distribution...")

    if not os.path.exists("game/prototype.html"):
        print("❌ Error: game/prototype.html not found. Run main.py first.")
        return False

    # Read the prototype
    with open("game/prototype.html", 'r') as f:
        html_content = f.read()

    # Create dist directory
    os.makedirs("dist", exist_ok=True)

    # Create standalone version
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"dist/perfect_game_{timestamp}.html"

    with open(output_file, 'w') as f:
        f.write(html_content)

    # Also create a generic version
    with open("dist/perfect_game.html", 'w') as f:
        f.write(html_content)

    print(f"✅ Standalone HTML created:")
    print(f"   - {output_file}")
    print(f"   - dist/perfect_game.html")
    print()
    print("📖 To distribute:")
    print("   1. Open dist/perfect_game.html in a browser to test")
    print("   2. Share the HTML file directly (it's self-contained)")
    print("   3. Host on any web server or GitHub Pages")
    print()

    return True


def create_electron_wrapper():
    """Create instructions for Electron wrapper (optional)."""
    instructions = """
# Creating an Executable with Electron

For a true desktop application, use Electron:

## Setup

1. Install Node.js from https://nodejs.org/

2. Create Electron app:
```bash
mkdir game_electron
cd game_electron
npm init -y
npm install electron --save-dev
```

3. Copy your game:
```bash
cp ../dist/perfect_game.html index.html
```

4. Create main.js:
```javascript
const { app, BrowserWindow } = require('electron');

function createWindow() {
  const win = new BrowserWindow({
    width: 1024,
    height: 768,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true
    }
  });

  win.loadFile('index.html');
}

app.whenReady().then(createWindow);
```

5. Update package.json:
```json
{
  "main": "main.js",
  "scripts": {
    "start": "electron .",
    "build": "electron-builder"
  }
}
```

6. Install electron-builder:
```bash
npm install electron-builder --save-dev
```

7. Build executables:
```bash
npm run build
```

This creates executables for Windows (.exe), macOS (.app), and Linux (.AppImage).
"""

    with open("dist/ELECTRON_INSTRUCTIONS.md", 'w') as f:
        f.write(instructions)

    print("📝 Electron instructions saved to dist/ELECTRON_INSTRUCTIONS.md")


def create_simple_launcher():
    """Create a simple Python launcher for the HTML file."""
    launcher_code = '''#!/usr/bin/env python3
"""
Simple launcher for the Perfect Game.
Opens the game in the default web browser.
"""

import webbrowser
import os
import sys


def main():
    # Find the HTML file
    html_file = "perfect_game.html"

    if not os.path.exists(html_file):
        print("Error: Game file not found!")
        print(f"Expected: {html_file}")
        sys.exit(1)

    # Open in browser
    print("🎮 Launching the Perfect Game...")
    file_url = f"file://{os.path.abspath(html_file)}"
    webbrowser.open(file_url)
    print("✅ Game opened in your browser!")
    print("   (If it doesn't open, manually open perfect_game.html)")


if __name__ == "__main__":
    main()
'''

    with open("dist/launch_game.py", 'w') as f:
        f.write(launcher_code)

    # Make it executable on Unix systems
    try:
        os.chmod("dist/launch_game.py", 0o755)
    except:
        pass

    print("✅ Python launcher created: dist/launch_game.py")
    print()


def create_pyinstaller_spec():
    """Create PyInstaller spec for creating .exe/.app."""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['launch_game.py'],
    pathex=[],
    binaries=[],
    datas=[('perfect_game.html', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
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
    name='PerfectGame',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
'''

    with open("dist/game.spec", 'w') as f:
        f.write(spec_content)

    instructions = """
# Creating Executable with PyInstaller

1. Install PyInstaller:
```bash
pip install pyinstaller
```

2. Build the executable:
```bash
cd dist
pyinstaller game.spec
```

3. Find your executable:
   - Windows: dist/PerfectGame.exe
   - macOS: dist/PerfectGame.app
   - Linux: dist/PerfectGame

4. Distribute the executable!

Note: The executable will be 10-50MB due to Python bundling.
For smaller distribution, just share the HTML file.
"""

    with open("dist/PYINSTALLER_INSTRUCTIONS.md", 'w') as f:
        f.write(instructions)

    print("✅ PyInstaller spec created: dist/game.spec")
    print("📝 Instructions saved to dist/PYINSTALLER_INSTRUCTIONS.md")
    print()


def main():
    """Main packaging function."""
    print("=" * 60)
    print("  GAME PACKAGING TOOL")
    print("=" * 60)
    print()

    # Create standalone HTML
    if not create_standalone_html():
        return

    # Create launcher
    create_simple_launcher()

    # Create distribution instructions
    create_electron_wrapper()
    create_pyinstaller_spec()

    print("=" * 60)
    print("  PACKAGING COMPLETE!")
    print("=" * 60)
    print()
    print("🎉 Your game is ready for distribution!")
    print()
    print("Quick start:")
    print("  1. Open dist/perfect_game.html in a browser")
    print("  2. Or run: python dist/launch_game.py")
    print()
    print("For executable distribution:")
    print("  - See dist/PYINSTALLER_INSTRUCTIONS.md (Python-based)")
    print("  - See dist/ELECTRON_INSTRUCTIONS.md (JavaScript-based)")
    print()


if __name__ == "__main__":
    main()
