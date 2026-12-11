
import os
import shutil
from datetime import datetime

# Get project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Source and backup directories
SOURCE_DIR = os.path.join(BASE_DIR, "source")
BACKUP_DIR = os.path.join(BASE_DIR, "backups")

def create_backup():

    # Check whether source folder exists
    if not os.path.exists(SOURCE_DIR):
        print("Source folder does not exist!")
        return False

    # Create timestamp for backup
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Create a new backup folder
    backup_path = os.path.join(BACKUP_DIR, "backup_" + timestamp)

    os.makedirs(backup_path, exist_ok=True)

    # Copy all source files
    for item in os.listdir(SOURCE_DIR):

        source_item = os.path.join(SOURCE_DIR, item)
        destination_item = os.path.join(backup_path, item)

        if os.path.isfile(source_item):
            shutil.copy2(source_item, destination_item)

        elif os.path.isdir(source_item):
            shutil.copytree(source_item, destination_item)

    print("Backup completed successfully!")
    print("Backup location:", backup_path)

    return True


if __name__ == "__main__":
    create_backup()
