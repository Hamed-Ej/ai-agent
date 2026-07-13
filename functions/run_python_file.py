import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Execute Python files with optional arguments",
        "parameters": {
            "type": "object",
            "required":["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to the file that will be executed in project directory.",
                },
                "args":{
                    'type':"array[args:str]",
                    'description':'List of argument(items) that passed to the function.(default is None)'
                }
            },
        },
    },
}


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:

    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != '.py':
            return f'Error: "{file_path}" is not a Python file'

        command = ['python', target_dir]
        if args:
            command.extend(args)
        com_proces = subprocess.run(command,capture_output=True,text=True,timeout=30,cwd=abs_path)
        _str = ''
        if com_proces.returncode != 0:
            _str += f"Process exited with code {com_proces.returncode} "

        if not com_proces.stderr and not com_proces.stdout:
            _str += "No output produced "
        _str += f'STDOUT: {com_proces.stdout} \nSTDERR: {com_proces.stderr} '
        return _str

    except Exception as e:
        return f"Error: executing Python file: {e}"