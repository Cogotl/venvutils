import os,subprocess,sys
from pathlib import Path
class Venv:
    def __init__(self,venvpath,requirements_path=None, danger_mode=False):
        self.os=sys.platform
        print(f"Detected OS: {self.os}")
        if self.os in ("linux","darwin"):
            base = Path.home()/".local"/"share"/"venvutils"
            self.python_rel=Path("bin")/"python"
        elif self.os=="win32":
            base=Path(os.environ["LOCALAPPDATA"])/"venvutils"
            self.python_rel=Path("Scripts")/"python.exe"
        else:
            raise NotImplementedError(f"Current OS {self.os} is not supported by this build of Venvutils. Or I may have coded something wrongly. If you believe this is erroneous, please raise an issue on GitHub.")
        self.venv_dir=base/venvpath
        self.venv_python=self.venv_dir/self.python_rel
        if not self.venv_dir.exists():
            subprocess.run([sys.executable,"-m","venv",self.venv_dir,"--system-site-packages"])
        if not requirements_path is None:
            requirements_path =Path(sys.argv[0]).resolve().parent/requirements_path/'requirements.txt'
            try:
                subprocess.run([self.venv_python,"-m","pip","install","-r",requirements_path],check=True)
            except subprocess.CalledProcessError as e:
                if danger_mode:
                    print(f"Pip installation in venv exited with error: {e}\nProceeding anyway...")
                else:
                    raise e
    def activate(self):
        if Path(sys.prefix).resolve() != self.venv_dir.resolve():
            print("Activating venv.")
            os.execv(self.venv_python, [self.venv_python] + sys.argv)