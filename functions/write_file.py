import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        abs_dir_path = os.path.abspath(working_directory)
        if os.path.commonpath([abs_dir_path, abs_file_path]) != abs_dir_path:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(abs_file_path):
            raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')
        os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
        with open(abs_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        error_message = str(e)
        return error_message
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file at the specified path, creating any necessary directories. The file path is relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the file to write to, including the file name. For example: 'subdir/file.txt'",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)