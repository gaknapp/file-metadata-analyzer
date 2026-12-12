import csv

def export_csv(metadata: dict, output_path: str) -> None:
    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Property", "Value"])

        for property_name, value in metadata.items():
            writer.writerow([property_name, value])