import hashlib
import os
from datetime import datetime

def get_metadata(file_path: str) -> dict:
    if not os.path.isfile(file_path):
        raise ValueError("Invalid file path.")

    file_path = os.path.abspath(file_path)
    file_stats = os.stat(file_path)

    creation_date = "Unavailable"

    if hasattr(file_stats, "st_birthtime"):
        creation_date = datetime.fromtimestamp(
            file_stats.st_birthtime
        ).strftime("%Y-%m-%d %H:%M:%S")

    metadata = {
        "File Name": os.path.basename(file_path),
        "File Extension": os.path.splitext(file_path)[1],
        "File Location": file_path,
        "File Size": file_stats.st_size,
        "Creation Date": creation_date,
        "Modification Date": datetime.fromtimestamp(
            file_stats.st_mtime
        ).strftime("%Y-%m-%d %H:%M:%S"),
        "Access Date": datetime.fromtimestamp(
            file_stats.st_atime
        ).strftime("%Y-%m-%d %H:%M:%S"),
        "Readable": os.access(file_path, os.R_OK),
        "Writable": os.access(file_path, os.W_OK)
    }

    return metadata

def generate_hash(file_path: str) -> str:
    if not os.path.isfile(file_path):
        raise ValueError("Invalid file path.")

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        chunk = file.read(4096)

        while chunk:
            sha256.update(chunk)
            chunk = file.read(4096)

    return sha256.hexdigest()

def validate_hash(hash_value: str) -> bool:
    hash_value = hash_value.strip().lower()

    if len(hash_value) != 64:
        return False

    for character in hash_value:
        if character not in "0123456789abcdef":
            return False

    return True

def compare_hash(current_hash: str, expected_hash: str) -> bool:
    current_hash = current_hash.strip().lower()
    expected_hash = expected_hash.strip().lower()

    if not validate_hash(current_hash):
        raise ValueError("Invalid calculated SHA-256 hash.")

    if not validate_hash(expected_hash):
        raise ValueError("Invalid expected SHA-256 hash.")

    return current_hash == expected_hash