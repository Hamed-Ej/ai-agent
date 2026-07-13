import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write content in a file in project directory with specified content",
        "parameters": {
            "type": "object",
            "required":["file_path","content"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to the file that want to write into in project directory.",
                },
                "content":{
                    'type':"string",
                    'description':'contet of file that you want to be written.'
                }
            },
        },
    },
}


def write_file(working_directory,file_path,content):
    try:
        
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path,file_path))
        valid_target_dir = os.path.commonpath([abs_path,target_dir]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
            
        os.makedirs(os.path.dirname(target_dir),exist_ok=True)
        with open(target_dir,'w') as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

