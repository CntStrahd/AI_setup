import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        # Convert both paths to absolute paths
        absolute_working_directory = os.path.abspath(working_directory)
        # Join the working directory with the file_path to get the full absolute path of the file
        absolute_file_path = os.path.join(absolute_working_directory, file_path)

        # Debug: print the absolute paths to check
        #print(f"Working Directory: {absolute_working_directory}")
        #print(f"File Path: {absolute_file_path}")

        # Check if the absolute file path is outside the permitted working directory
        if not os.path.commonpath([absolute_working_directory, absolute_file_path]) == absolute_working_directory:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # Check if the file_path points to an existing directory
        if os.path.isdir(absolute_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Ensure all parent directories of the file_path exist
        parent_dir = os.path.dirname(absolute_file_path)
        os.makedirs(parent_dir, exist_ok=True)

        # Open the file and write the content to it
        with open(absolute_file_path, 'w') as file:
            file.write(content)

        # Return a success message with the length of the content written
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {str(e)}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file, creating or overwriting it if it already exists",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)