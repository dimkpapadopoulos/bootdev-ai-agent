import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        error_msg = ''
        if not os.path.isdir(target_dir):
            error_msg = f'Error: "{directory}" is not a directory'
        if not valid_target_dir:
            error_msg = f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if error_msg: return error_msg
        else:
            files = {}
            for file in os.scandir(target_dir):
                files[file.name] = {"size": os.lstat(file.path).st_size, "is_dir": file.is_dir()}
            return f"\n".join([f"- {f}: file_size={files[f]['size']}, is_dir={files[f]['is_dir']}" for f in files])
    except Exception as e:
        return f'Error: {e}'