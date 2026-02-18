import os
from google.genai import types
# Define a constant for the maximum allowed characters to read
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        # Step 1: Get the absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Step 2: Combine the working directory with the file path
        file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        # Step 3: Ensure the file path is inside the working directory
        if os.path.commonpath([working_dir_abs, file_path_abs]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        # Step 4: Ensure the file exists and is a regular file
        if not os.path.isfile(file_path_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # Step 5: Open the file and read up to MAX_CHARS characters
        with open(file_path_abs, 'r') as file:
            content = file.read(MAX_CHARS)
            
            # Check if the file was larger than MAX_CHARS and if truncation is needed
            if file.read(1):  # Try to read one more character to check for truncation
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
        return content
    
    except Exception as e:
        # Catch any other exceptions and return an error message
        return f'Error: {str(e)}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the contents of a file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)
