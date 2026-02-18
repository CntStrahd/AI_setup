import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    #working_dir_abs = os.path.abspath("/home/andrew/AI_setup/calculator")
    
    try:
        # Step 1: Get the absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Step 2: Construct the full path of the target directory
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        
        # Step 3: Ensure the target directory is within the working directory
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        # Step 4: Check if the target directory exists and is a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        # Step 5: List files in the target directory and gather information
        result = []
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            if os.path.isdir(item_path):
                is_dir = True
                file_size = 0  # Directories don't have a file size
            else:
                is_dir = False
                file_size = os.path.getsize(item_path)
            
            result.append(f'  - {item}: file_size={file_size} bytes, is_dir={is_dir}')
        
        # Step 6: Format and return the result
        if directory == ".":
            return f"Result for current directory:\n" + "\n".join(result)
        else:
            return f"Result for '{directory}' directory:\n" + "\n".join(result)
    
    except Exception as e:
        # If any unexpected error occurs, return the error message
        return f"Error: {str(e)}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)



