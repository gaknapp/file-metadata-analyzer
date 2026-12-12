import csv

def sanitize_csv_value(value: object) -> str:
    text = str(value)

    if text.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + text

    if text.startswith(("\t", "\r", "\n")):
        return "'" + text

    return text

def export_csv(metadata: dict, output_path: str) -> None:
    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Property", "Value"])

        for property_name, value in metadata.items():
            writer.writerow([
                sanitize_csv_value(property_name),
                sanitize_csv_value(value)
            ])