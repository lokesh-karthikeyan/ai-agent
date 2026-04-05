import os

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    def format_item(item):
        path = os.path.join(target_dir, item)

        try:
            size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
            return f"- {item}: file_size={size} bytes, is_dir={is_dir}"
        except Exception as e:
            return f"Error: {e}"

    return "\n".join(list(map(format_item, os.listdir(target_dir))))
