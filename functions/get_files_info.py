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



def get_files_info(working_directory: str, directory: str = "."):
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if valid_target_dir:

            record = []
            for i in os.listdir(target_dir):
                record.append((i,os.path.getsize(target_dir+"/"+i),os.path.isdir(target_dir+"/"+i)))

            _lst = []
            for i in record:
                _lst.append(f'- {i[0]}: file_size={i[1]} bytes, is_dir={i[2]}')

            return "\n".join(_lst)

    except Exception as e:
        return f"Error: {e}"
