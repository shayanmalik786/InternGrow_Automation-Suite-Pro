import shutil
import os

from core.logger import ActivityLogger


class ZipManager:
    """Handles ZIP compression and extraction."""

    logger = ActivityLogger()

    @staticmethod
    def compress_folder(folder_path):

        if not os.path.exists(folder_path):
            return False, "Folder not found."

        try:

            archive_path = shutil.make_archive(
                folder_path,
                "zip",
                folder_path
            )

            ZipManager.logger.log(
                "ZIP Compression",
                (
                    f"Source Folder: {folder_path}\n"
                    f"ZIP Created: {archive_path}"
                )
            )

            return (
                True,
                f"ZIP created successfully.\n\n{archive_path}"
            )

        except Exception as e:

            return (
                False,
                str(e)
            )

    @staticmethod
    def extract_zip(zip_path, destination):

        if not os.path.exists(zip_path):
            return False, "ZIP file not found."

        try:

            shutil.unpack_archive(
                zip_path,
                destination
            )

            ZipManager.logger.log(
                "ZIP Extraction",
                (
                    f"ZIP File: {zip_path}\n"
                    f"Extracted To: {destination}"
                )
            )

            return (
                True,
                "ZIP extracted successfully."
            )

        except Exception as e:

            return (
                False,
                str(e)
            )