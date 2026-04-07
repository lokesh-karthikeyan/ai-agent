import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    abs_wd = os.path.abspath(working_directory)
    target_file_path = os.path.normpath(os.path.join(abs_wd, file_path))
    invalid_wd = os.path.commonpath([abs_wd, target_file_path]) != abs_wd

    if invalid_wd:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not target_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    try:
        command = ["python", target_file_path]
        if args:
            command.extend(args)
        res = subprocess.run(command, cwd=abs_wd, capture_output=True, text=True, timeout=30)

        output = ''
        if res.returncode != 0:
            output += f"Process exited with code {res.returncode}"
        elif (not res.stdout) or (not res.stderr):
            output += "No output produced"

        if res.stdout:
            output += f"STDOUT: {res.stdout}"
        if res.stderr:
            output += f"STDERR: {res.stderr}"

        return output
    except Exception as e:
        return f"Error: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file scoped to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the .py file to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="List of command line arguments to pass to the script",
            ),
        },
        required=["file_path"]
    ),
)
