import os
from config import *
from google.genai import types



def get_file_content(working_directory, file_path):
    try:
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        abs_dir_path = os.path.abspath(working_directory)
        if os.path.commonpath([abs_dir_path, abs_file_path]) != abs_dir_path:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(abs_file_path):
            raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
        with open(abs_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string
    
    except Exception as e:
        error_message = str(e)
        if not error_message.startswith("Error:"):
            error_message = f"Error: {error_message}"
        return error_message
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a file at the specified path, relative to the working directory. If the file is too large, it will be truncated to a maximum number of allowed characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the file to read, including the file name. For example: 'subdir/file.txt'",
            ),
        },
        required=["file_path"],
    ),
)