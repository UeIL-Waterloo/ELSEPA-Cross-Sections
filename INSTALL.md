# Creation of the clone

`git clone https://github.com/GBrassem/ELSEPA-Cross-Sections`

# Creation of the Python environment

Create a python environment for installing and executing the python modules.  From a terminal window.

`py -3.11 -m venv venv`

or

`python3.11 -m venv venv`

If you are using VS Code, after issuing the above command it may prompt that it noticed that a new python environment was created and ask you if you want to utilize this python environment for your workspace.  If so, then select yes.  Then activate this new python environment.

`.\venv\Scripts\activate`

This should prefix the command prompt in the terminal with (venv).  Install all of the required modules.

`pip install -r requirements.txt`

When you load the requirements using the command above, VS Code asks you if you would like to run python from the venv as opposed to global.  Select create which places a python executable in ./vevn/Scripts/.  Be sure to select this python command interpreter which would be located at ${workspace}/venv/Scripts/python.exe.

You must select this intepreter from the VS Code command interpreter (ctrl + shift + p) in the virtual env and choose:

`Python: Select Interpreter`

Execution begins in main.py.  There is a .vscode/launch.json file which passes in an argument which determines the path to the DCS source files for the element of interest.  These file are then used for ELSEPA computation.