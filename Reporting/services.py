import json
from django.conf import settings
from pathlib import Path


def load_management_data():
    file_path = Path(settings.MEDIA_ROOT) / "management.json"

    if not file_path.exists():
        raise FileNotFoundError(f"{file_path} does not exist")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def safe_avg(total: int, count: int):
    return total // count if count != 0 else total
