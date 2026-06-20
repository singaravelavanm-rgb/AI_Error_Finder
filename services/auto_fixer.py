import shutil
import os

def backup_file(file_path):
    os.makedirs("backups", exist_ok=True)

    backup_path = f"backups/{os.path.basename(file_path)}"

    shutil.copy(file_path, backup_path)

    return backup_path
