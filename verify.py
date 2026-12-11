
import os
import hashlib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SOURCE_DIR = os.path.join(BASE_DIR, "source")
BACKUP_DIR = os.path.join(BASE_DIR, "backups")


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def get_latest_backup():

    backup_folders = [
        folder for folder in os.listdir(BACKUP_DIR)
        if folder.startswith("backup_")
        and os.path.isdir(os.path.join(BACKUP_DIR, folder))
    ]

    if not backup_folders:
        return None

    latest = sorted(backup_folders)[-1]

    return os.path.join(BACKUP_DIR, latest)


def verify_backup():

    if not os.path.exists(SOURCE_DIR):
        print("Source folder not found!")
        return False

    if not os.path.exists(BACKUP_DIR):
        print("Backup folder not found!")
        return False

    latest_backup = get_latest_backup()

    if latest_backup is None:
        print("No backup available!")
        return False

    print("Checking backup:", latest_backup)

    for root, dirs, files in os.walk(SOURCE_DIR):

        for filename in files:

            source_file = os.path.join(root, filename)

            relative_path = os.path.relpath(
                source_file, SOURCE_DIR
            )

            backup_file = os.path.join(
                latest_backup, relative_path
            )

            if not os.path.exists(backup_file):
                print("Missing file:", relative_path)
                return False

            source_hash = calculate_hash(source_file)
            backup_hash = calculate_hash(backup_file)

            if source_hash != backup_hash:
                print("File mismatch:", relative_path)
                return False

    print("Backup verification successful!")
    print("All source files match the backup.")

    return True


if __name__ == "__main__":
    verify_backup()
