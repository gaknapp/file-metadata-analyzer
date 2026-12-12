# AI assisted with metadata extraction, hash generation,
# hash validation, and documentation.

import hashlib
import os
from datetime import datetime

def get_metadata(file_path: str) -> dict:
    """Retrieves filesystem metadata for the specified file."""
    if not os.path.isfile(file_path):
        raise ValueError("Invalid file path.")

    file_path = os.path.abspath(file_path)
    # Retrieve filesystem metadata maintained by the operating system.
    # Reference: https://docs.python.org/3.14/library/os.html#os.stat
    file_stats = os.stat(file_path)

    creation_date = "Unavailable"

    # Creation timestamps are not supported by every filesystem
    # or operating system.
    if hasattr(file_stats, "st_birthtime"):
        creation_date = datetime.fromtimestamp(
            file_stats.st_birthtime
        ).strftime("%Y-%m-%d %H:%M:%S")

    # Organize file properties into a dictionary for display and CSV exporting.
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
        # Basic accessibility checks, not a comprehensive permissions audit.
        "Readable": os.access(file_path, os.R_OK),
        "Writable": os.access(file_path, os.W_OK)
    }

    return metadata

def generate_hash(file_path: str) -> str:
    """Generates a SHA-256 hash by reading the file in binary chunks."""
    if not os.path.isfile(file_path):
        raise ValueError("Invalid file path.")

    # SHA-256 produces a 256-bit cryptographic fingerprint of file contents.
    # Reference: NIST FIPS 180-4
    # https://csrc.nist.gov/pubs/fips/180-4/upd1/final
    sha256 = hashlib.sha256()

    # Binary mode preserves the original bytes without text conversion.
    # Reading in chunks limits memory consumption when analyzing large files.
    with open(file_path, "rb") as file:
        chunk = file.read(4096)

        while chunk:
            sha256.update(chunk)
            chunk = file.read(4096)

    # Represent the 256-bit hash as a 64-character hexadecimal string.
    return sha256.hexdigest()

def validate_hash(hash_value: str) -> bool:
    """Determines whether a string is a valid hexadecimal SHA-256 hash."""
    hash_value = hash_value.strip().lower()

    # Each hexadecimal character represents four bits.
    # A 256-bit hash therefore requires 64 hexadecimal characters.
    if len(hash_value) != 64:
        return False

    for character in hash_value:
        if character not in "0123456789abcdef":
            return False

    return True

def compare_hash(current_hash: str, expected_hash: str) -> bool:
    """Validates and compares two SHA-256 hashes."""
    # Normalize capitalization and surrounding whitespace before comparison.
    current_hash = current_hash.strip().lower()
    expected_hash = expected_hash.strip().lower()

    if not validate_hash(current_hash):
        raise ValueError("Invalid calculated SHA-256 hash.")

    if not validate_hash(expected_hash):
        raise ValueError("Invalid expected SHA-256 hash.")

    # Matching hashes provide strong evidence of identical file contents,
    # but do not independently establish authenticity.
    return current_hash == expected_hash