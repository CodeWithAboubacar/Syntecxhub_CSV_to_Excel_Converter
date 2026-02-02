import pandas as pd
import argparse
import logging
import sys

# Setup logging
logging.basicConfig(
    filename="converter.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def convert_csv_to_excel(input_file, output_file):
    try:
        # Read CSV
        df = pd.read_csv(input_file)

        # Handle missing values
        df.fillna("N/A", inplace=True)

        # Rename columns (example)
        df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

        # Convert date columns if any
        for col in df.columns:
            if "date" in col:
                df[col] = pd.to_datetime(df[col], errors="coerce")

        # Export to Excel
        df.to_excel(output_file, index=False)

        logging.info("Conversion successful")
        print("✅ CSV successfully converted to Excel!")

    except FileNotFoundError:
        logging.error("Input file not found")
        print("❌ Error: Input file not found.")

    except Exception as e:
        logging.error(str(e))
        print(f"❌ Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="CSV to Excel Converter")
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--output", required=True, help="Path to output Excel file")

    args = parser.parse_args()
    convert_csv_to_excel(args.input, args.output)

if __name__ == "__main__":
    main()
