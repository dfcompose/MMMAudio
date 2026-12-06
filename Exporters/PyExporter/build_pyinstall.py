from pathlib import Path
import PyInstaller.__main__
import sys
import os
import json
import shutil
import time

def main():
    # graph = input("What is the name of the python file (.py extension can be excluded): ").split(".")[0] + ".py"
    path = input("Path to source folder (the folder generated when creating a template): ")
    resources = input("Path to folder holding resources (audio files, json files, etc): ")
    
    sep = os.pathsep
    ppath = str(Path(__file__).resolve().parent.parent.parent)
    with open(ppath + "/" + path + "/pyinstaller_paths.mmm", "r", encoding="utf-8") as file:
        paths = json.load(file)

    

    tmp = shutil.copy(paths["py_file"], ppath)
    shutil.copytree(ppath + "/" + resources, ppath + "/" + path + "/dist/" + resources)

    time.sleep(1)

    eng_rel = Path(paths["engine_path"]).relative_to(ppath)
    graph_rel = Path(paths["graph_path"]).relative_to(ppath)

    if sys.platform.startswith("linux"):
        PyInstaller.__main__.run([
            "--onefile",
            "--clean",
            f"--distpath={path}/dist",
            f"--add-data={ppath}/{resources}{sep}{resources}",
            f"--add-bin={paths["graph_path"]}{sep}bin",
            f"--add-bin={paths["engine_path"]}{sep}bin",
            tmp
        ])
    elif sys.platform == "darwin":
        PyInstaller.__main__.run([
            "--onedir",
            "--clean",
            "--windowed",
            "--paths=.pixi/envs/default/lib",
            f"--add-bin=.pixi/envs/default/lib/*.dylib{sep}.",
            f"--distpath={path}/dist",
            f"--add-bin={paths["graph_path"]}{sep}bin",
            f"--add-bin={paths["engine_path"]}{sep}bin",
            tmp
        ])

    Path(tmp).unlink()

    pass

if __name__ == "__main__":
    main()