from pathlib import Path
from gui import BuildDialog
from PySide6.QtWidgets import QApplication, QWidget, QDialog, QVBoxLayout, QCheckBox, QMainWindow
import PyInstaller.__main__
import sys
import os
import json
import shutil
import time
app = QApplication([])

def main():
    # path = input("Path to source folder (the folder generated when creating a template): ")
    # resources = input("Path to folder holding resources (audio files, json files, etc): ")
    
    dlg = BuildDialog()
    
    if dlg.exec():
        path, resources = dlg.get_output()
        
    else:
        return

    sep = os.pathsep
    df_path = str(Path(__file__).resolve().parent) + "/default_settings.json"
    ppath = str(Path(__file__).resolve().parent.parent.parent)
    path = path.removeprefix(ppath).removeprefix("/")
    if not resources == "":
        resources = resources.removeprefix(ppath).removeprefix("/")

    with open(ppath + "/" + path + "/pyinstaller_paths.mmm", "r", encoding="utf-8") as file:
        paths = json.load(file)
    
    tmp = shutil.copy(paths["py_file"], ppath)
    
    if not resources == "":
        shutil.copytree(ppath + "/" + resources, ppath + "/" + path + "/dist/" + resources, dirs_exist_ok=True)

    time.sleep(1)

    eng_rel = Path(paths["engine_path"]).relative_to(ppath)
    graph_rel = Path(paths["graph_path"]).relative_to(ppath)

    if sys.platform.startswith("linux"):

        # Build with PyInstaller
        if not resources == "":
            PyInstaller.__main__.run([
                "--onefile",
                "--clean",
                f"--distpath={path}/dist",
                f"--add-data={ppath}/{resources}{sep}{resources}",
                f"--add-data={df_path}{sep}data",
                f"--add-bin={paths["graph_path"]}{sep}bin",
                f"--add-bin={paths["engine_path"]}{sep}bin",
                tmp
            ])
        else:
            print("Without resources")
            PyInstaller.__main__.run([
                "--onefile",
                "--clean",
                f"--distpath={path}/dist",
                f"--add-data={df_path}{sep}data",
                f"--add-bin={paths["graph_path"]}{sep}bin",
                f"--add-bin={paths["engine_path"]}{sep}bin",
                tmp
            ])

        
        # Creates an installer script (required for projects that use resources)
        with open(ppath + "/" + path + "/dist/install.sh", "w", encoding="utf-8") as file:
            file.write(f"""
#!/bin/bash

FILENAME={paths["graph"]}
TARGET_DIR="$HOME/.local/share/applications"
TARGET_FILE="$TARGET_DIR/$FILENAME.desktop"

mkdir -p "$TARGET_DIR"

cat << EOF > "$TARGET_FILE"
[Desktop Entry]
Type=Application
Name={paths["graph"]}
Exec=$PWD/MidiKeyboard
Path=$PWD
EOF

chmod +x "$TARGET_FILE"

if command -v update-desktop-database &> /dev/null; then
    update-desktop-database "$TARGET_DIR"
fi
            """)

    elif sys.platform == "darwin":
        if not resources == "":
            PyInstaller.__main__.run([
                            "--onedir",
                            "--clean",
                            "--windowed",
                            "--paths=.pixi/envs/default/lib",
                            f"--add-data={ppath}/{resources}{sep}{resources}",
                            f"--add-data={df_path}{sep}data",
                            f"--add-bin=.pixi/envs/default/lib/*.dylib{sep}.",
                            f"--distpath={path}/dist",
                            f"--add-bin={paths["graph_path"]}{sep}bin",
                            f"--add-bin={paths["engine_path"]}{sep}bin",
                            tmp
                        ])
        else:
            PyInstaller.__main__.run([
                "--onedir",
                "--clean",
                "--windowed",
                "--paths=.pixi/envs/default/lib",
                f"--add-bin=.pixi/envs/default/lib/*.dylib{sep}.",
                f"--distpath={path}/dist",
                f"--add-data={df_path}{sep}data",
                f"--add-bin={paths["graph_path"]}{sep}bin",
                f"--add-bin={paths["engine_path"]}{sep}bin",
                tmp
            ])
    
    
    Path(tmp).unlink()
    Path(ppath + "/" + paths["graph"] +".spec").unlink(missing_ok=True)

    pass

if __name__ == "__main__":
    main()