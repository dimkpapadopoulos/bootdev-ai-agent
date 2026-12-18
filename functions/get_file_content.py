import os

MAX_CHARS = 10_000

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Retrieves file content from a designated file in the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the file whose content to retrieve, relative to the working directory.",
                },
            },
            "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        error_msg = ''
        if not os.path.isfile(target_file):
            error_msg = f'Error: File not found or is not a regular file: "{file_path}"'
        if not valid_target_dir:
            error_msg = f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if error_msg: return error_msg
        else:

            with open(target_file, "r") as f:
                file_content = f.read(MAX_CHARS)
                if f.read(1):
                    file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content
    except Exception as e:
        return f'Error: {e}'