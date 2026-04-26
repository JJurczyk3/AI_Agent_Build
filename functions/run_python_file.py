import os
import subprocess
from google.genai import types
from config import *

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        abs_dir_path = os.path.abspath(working_directory)
        if os.path.commonpath([abs_dir_path, abs_file_path]) != abs_dir_path:
            raise Exception(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(abs_file_path):
            raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')
        if not abs_file_path.endswith('.py'):
            raise Exception(f'Error: "{file_path}" is not a Python file')
        
        command = ["python", abs_file_path]
        if args:
            command.extend(args)

        completed_process = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=30)
        
        if completed_process.returncode != 0:
            return f"Process exited with code {completed_process.returncode}"
        if completed_process.stdout == "" and completed_process.stderr == "":
            return "No output produced"
        return f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
    
    except Exception as e:
        error_message = f"Error: executing Python file: {e}"
        return error_message
    


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file at the specified path with optional arguments, relative to the working directory. Returns the standard output and standard error produced by the execution, or an error message if execution fails.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the Python file to exectute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the Python file during execution"
            )
        },
        required=["file_path"],
    ),
)