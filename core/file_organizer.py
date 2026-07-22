import os
import shutil

from config import FILE_CATEGORIES
from core.logger import ActivityLogger


class FileOrganizer:
    """Organizes files into category folders."""

    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.files_moved = 0
        self.folders_created = 0
        self.logger = ActivityLogger()

    def organize(self):

        if not os.path.exists(self.folder_path):
            return False, "Selected folder does not exist."

        if not os.path.isdir(self.folder_path):
            return False, "Invalid folder."

        for item in os.listdir(self.folder_path):

            item_path = os.path.join(
                self.folder_path,
                item
            )

            if os.path.isdir(item_path):
                continue

            extension = os.path.splitext(item)[1].lower()

            category = self.get_category(
                extension
            )

            destination_folder = os.path.join(
                self.folder_path,
                category
            )

            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)
                self.folders_created += 1

            destination_file = os.path.join(
                destination_folder,
                item
            )

            try:

                shutil.move(
                    item_path,
                    destination_file
                )

                self.files_moved += 1

            except (
                PermissionError,
                shutil.Error
            ):
                continue

        message = (
            f"Organization Completed Successfully!\n\n"
            f"Files Moved : {self.files_moved}\n"
            f"Folders Created : {self.folders_created}"
        )

        self.logger.log(
            "File Organizer",
            (
                f"Folder: {self.folder_path}\n"
                f"Files Moved: {self.files_moved}\n"
                f"Folders Created: {self.folders_created}"
            )
        )

        return True, message

    def get_category(self, extension):

        for category, extensions in FILE_CATEGORIES.items():

            if extension in extensions:
                return category

        return "Others"