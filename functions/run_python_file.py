import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the python file to execute, relative to the working directory.",
                },
                "args": {
                    "type": "list",
                    "description": "Arguments to pass when executing a python file."
                }
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        error_msg = ''
        if not os.path.isfile(target_file):
            error_msg = f'Error: "{file_path}" does not exist or is not a regular file'
        if not valid_target_dir:
            error_msg = f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not target_file.endswith(".py"):
            error_msg = f'Error: "{file_path}" is not a Python file'
        if error_msg: return error_msg
        else:
            command = ["python", target_file]
            if args:
                command.extend(args)
            result = subprocess.run(command, capture_output=True, text=True, timeout=30)
            output = ''
            if result.returncode:
                output = f'Process exited with code {result.returncode}'
            if not (result.stdout or result.stderr):
                output += '\nNo output produced'
            else:
                output += f'\nSTDOUT: {result.stdout}\nSTDERR: {result.stderr}'
            return output
    except Exception as e:
        return f'Error: {e}'