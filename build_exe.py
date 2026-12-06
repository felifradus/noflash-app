"""
Script de compilación para generar NoFlash.exe (standalone para Windows)
usando PyInstaller. Incluye todos los archivos estáticos, ícono Hextech y módulos.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--onefile",
        "--windowed",
        "--name",
        "NoFlash",
        "--icon",
        str(ROOT / "static" / "app.ico"),
        "--add-data",
        f"{ROOT / 'static'};static",
        "--add-data",
        f"{ROOT / 'app' / 'data'};app/data",
        "--hidden-import",
        "uvicorn.logging",
        "--hidden-import",
        "uvicorn.loops",
        "--hidden-import",
        "uvicorn.loops.auto",
        "--hidden-import",
        "uvicorn.protocols",
        "--hidden-import",
        "uvicorn.protocols.http",
        "--hidden-import",
        "uvicorn.protocols.http.auto",
        "--hidden-import",
        "uvicorn.protocols.websockets",
        "--hidden-import",
        "uvicorn.protocols.websockets.auto",
        "--hidden-import",
        "uvicorn.lifespan",
        "--hidden-import",
        "uvicorn.lifespan.on",
        "--hidden-import",
        "edge_tts",
        "--hidden-import",
        "webview",
        "--hidden-import",
        "speech_recognition",
        "--collect-data",
        "speech_recognition",
        # Excluir librerías pesadas no usadas para bajar el .exe de ~92 MB a ~35-40 MB
        "--exclude-module", "numpy",
        "--exclude-module", "pandas",
        "--exclude-module", "matplotlib",
        "--exclude-module", "scipy",
        "--exclude-module", "PIL",
        "--exclude-module", "tkinter",
        "--exclude-module", "pytest",
        "--exclude-module", "IPython",
        "--exclude-module", "cv2",
        "--exclude-module", "torch",
        "--exclude-module", "sklearn",
        "--exclude-module", "lxml",
        "--exclude-module", "openpyxl",
        "--exclude-module", "moviepy",
        "--exclude-module", "imageio",
        str(ROOT / "desktop_app.py"),
    ]
    print("Compilando NoFlash.exe...")
    subprocess.run(cmd, cwd=str(ROOT), check=True)
    exe_path = ROOT / "dist" / "NoFlash.exe"
    if exe_path.exists():
        size_mb = exe_path.stat().st_size / (1024 * 1024)
        print(f"OK! Generado: {exe_path} ({size_mb:.1f} MB)")
        desktop_exe = Path.home() / "Desktop" / "NoFlash.exe"
        if desktop_exe.exists():
            import shutil
            shutil.copy2(exe_path, desktop_exe)
            print(f"OK! Actualizado también en Escritorio: {desktop_exe}")


if __name__ == "__main__":
    main()
