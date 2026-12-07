import argparse
import os

import numpy as np


def find_amount_column(column_names):
    """Choose a column whose name suggests a loan amount or total price."""
    candidates = []
    for name in column_names:
        normalized = name.lower().replace("_", "").replace(" ", "")
        if "loan" in normalized and any(word in normalized for word in ("amount", "price", "total")):
            candidates.append(name)
    if candidates:
        return candidates[0]
    for name in column_names:
        normalized = name.lower().replace("_", "").replace(" ", "")
        if any(word in normalized for word in ("amount", "price")):
            return name
    return None


def main():
    parser = argparse.ArgumentParser(description="Calculate statistics for loan amounts in a CSV file.")
    parser.add_argument("csv_file", help="Path to the loan CSV file")
    parser.add_argument("--column", help="Name of the column containing loan amounts")
    args = parser.parse_args()

    if not os.path.isfile(args.csv_file):
        parser.error(f"CSV file not found: {args.csv_file}")

    # Open and close the CSV explicitly, and parse comma-separated columns.
    with open(args.csv_file, "r", encoding="utf-8-sig", newline="") as csv_file:
        data = np.genfromtxt(
            csv_file,
            delimiter=",",
            names=True,
            dtype=None,
            encoding="utf-8",
            autostrip=True,
        )

    if data.dtype.names is None:
        parser.error("The CSV needs a header row naming its columns.")

    column = args.column or find_amount_column(data.dtype.names)
    if column is None or column not in data.dtype.names:
        parser.error(
            "Could not identify the loan amount column. Available columns: "
            + ", ".join(data.dtype.names)
            + ". Run again with --column COLUMN_NAME."
        )

    amounts = np.atleast_1d(data[column])
    try:
        amounts = amounts.astype(float)
    except (TypeError, ValueError):
        parser.error(f"Column '{column}' contains values that are not numeric.")

    amounts = amounts[np.isfinite(amounts)]
    if amounts.size == 0:
        parser.error(f"Column '{column}' has no valid numeric loan amounts.")

    print(f"Loan amount column: {column}")
    print(f"Valid amounts: {amounts.size}")
    print(f"Mean: {np.mean(amounts):,.2f}")
    print(f"Median: {np.median(amounts):,.2f}")
    print(f"Standard deviation: {np.std(amounts):,.2f}")


if __name__ == "__main__":
    main()
