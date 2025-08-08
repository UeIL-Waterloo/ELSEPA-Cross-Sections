# Creation of the clone

`git clone https://github.com/GBrassem/ELSEPA-Cross-Sections`

# Creation of the Python environment

Create a python environment for installing and executing the python modules.  From a terminal window.

`python -m venv venv`

If you are using VS Code, after issuing the above command it may prompt that it noticed that a new python environment was created and ask you if you want to utilize this python environment for your workspace.  If so, then select yes.  Then activate this new python environment.

`.\venv\Scripts\activate`

This should prefix the command prompt in the terminal with (.venv).  Install all of the required modules.

`pip install -r requirements.txt`

Execution begins in main.py.  Be sure to select the correct python command interpreter which would be located in ${workspace}/venv/Scripts/python.exe.  You can select this intepreter from the VS Code command interpreter (ctrl + shift + p) and enter "Python: Select Interpreter".