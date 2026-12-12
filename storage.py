# AI assisted with CSV report generation, formula injection
# mitigation, and documentation.

import csv

def sanitize_csv_value(value: object) -> str:
    """Converts a value into text and mitigates common CSV formula injection risks."""
    text = str(value)

    # Spreadsheet applications may interpret certain text values as formulas.
    # Prefix potentially dangerous values with an apostrophe to reduce this risk.
    # References:
    # https://owasp.org/www-community/attacks/CSV_Injection
    # https://cwe.mitre.org/data/definitions/1236.html
    if text.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + text

    # Leading control characters may also contribute to formula injection.
    if text.startswith(("\t", "\r", "\n")):
        return "'" + text

    return text

def export_csv(metadata: dict, output_path: str) -> None:
    """Exports file metadata and integrity verification results to a CSV file."""
    # UTF-8 supports international characters in filenames and file paths.
    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Property", "Value"])

        # Sanitize each exported field before writing it to the CSV report.
        for property_name, value in metadata.items():
            writer.writerow([
                sanitize_csv_value(property_name),
                sanitize_csv_value(value)
            ])