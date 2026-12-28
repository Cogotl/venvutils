# VENVUTILS
### A Python library that adds, *drumroll*, utilities for venvs!!! Whoaaaaa so unexpected wowwww

Venvutils is a simple Python library that adds a `Venv` class, which lets you define custom virtual environments, install libraries, and activate them, all within Python itself.

I came up with the concept while working on projects that required an independent virtual environment. In fact, some of my projects have a version of **THIS EXACT LIBRARY** in their source code. Go, look it up! It's true!!! :3

### Examples
Usage:
```python
from venvutils import Venv
# to create a Venv:
venv=Venv("Path/to/venv/","Path/to/requirements.txt")
# to activate a Venv:
venv.activate()
```
Venvutils automatically detects your OS (linux/windows and runs the correct script. )Venvs are created at `.local/share/venvutils/`.

Requirements.txt is a standard python thing that denotes what libraries to install in a virtual environment. In this case, requirements.txt is used to store the libraries that will be installed into the Venv created by Venvutils. The requirements path is relative to the directory of the python script that calls it. For example, if your python script was called `Venvutils-showcase.py` and your file structure looked like this:
```
.
├──Folder
│  └──requirements.txt
└──Venvutils-showcase.py
```
the path to requirements.txt would be `./Folder/`.
### AI use disclaimer
> "Why do we have to do this declaration again? *sigh*" - Cogotl

As usual, the code in this project is written by a flesh-filled organic human who, unlike a robot, makes MISTAKES and BURNS OUT. All code in this project has been written by me, a real human being, using a real live brain. We don't use Artificial Intelligence here, only Natural "Intelligence".