"""Read-only helpers for loading JSON files with the standard library."""

import json
from typing import Any


def read_json_file(file_path: str) -> Any:
    """Read a JSON file and return its decoded contents.

    The file is opened read-only and is never modified. Any JSON value is
    supported at the top level (object, array, string, number, boolean or
    null). An empty or whitespace-only file is invalid JSON.

    Args:
        file_path: Path to the JSON file.

    Returns:
        The Python object decoded from the file.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is not valid UTF-8 or does not contain valid JSON.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        raise
    except UnicodeDecodeError as exc:
        raise ValueError(f"File is not valid UTF-8: {file_path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in file {file_path}: {exc}") from exc
