from datetime import datetime
from pathlib import Path


class ActivityLogger:
    """Handles activity logging for the application."""

    def __init__(self):

        self.log_folder = Path("logs")
        self.log_folder.mkdir(exist_ok=True)

        self.log_file = self.log_folder / "activity.log"

    def log(self, action, details=""):
        """
        Save an activity to the log file.
        """

        timestamp = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

        entry = (
            f"[{timestamp}]\n"
            f"Action : {action}\n"
            f"Details: {details}\n"
            f"{'-'*60}\n"
        )

        with open(
            self.log_file,
            "a",
            encoding="utf-8"
        ) as file:

            file.write(entry)

    def read_logs(self):
        """
        Return all saved logs.
        """

        if not self.log_file.exists():
            return "No activity found."

        with open(
            self.log_file,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()

    def clear_logs(self):
        """
        Remove all activity logs.
        """

        with open(
            self.log_file,
            "w",
            encoding="utf-8"
        ) as file:

            file.write("")