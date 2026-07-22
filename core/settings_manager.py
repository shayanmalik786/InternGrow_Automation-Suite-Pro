import json
import os


class SettingsManager:
    """Manage application settings."""

    SETTINGS_FILE = "settings.json"

    DEFAULT_SETTINGS = {
        "theme": "flatly"
    }

    @classmethod
    def load_settings(cls):

        if not os.path.exists(cls.SETTINGS_FILE):

            cls.save_settings(cls.DEFAULT_SETTINGS)

            return cls.DEFAULT_SETTINGS

        try:

            with open(
                cls.SETTINGS_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                return json.load(file)

        except Exception:

            return cls.DEFAULT_SETTINGS

    @classmethod
    def save_settings(cls, settings):

        with open(
            cls.SETTINGS_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                settings,
                file,
                indent=4
            )