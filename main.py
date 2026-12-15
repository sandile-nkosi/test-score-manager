import sys
from pathlib import Path

from csv_parser import parse_csv
from database import init_db, save_scores, get_top_scores


def process_file(filename):

    # Read the CSV file as plain text
    data = Path(filename).read_text(encoding="utf-8")

    # Parse the CSV string manually
    rows = parse_csv(data)

    if not rows:
        raise ValueError("The CSV file is empty")

    # Validate the headers
    headers = [header.strip().lower() for header in rows[0]]

    if headers != ["name", "score"]:
        raise ValueError("CSV must contain Name and Score columns")

    records = []

    for row in rows[1:]:

        if len(row) != 2:
            raise ValueError("Invalid CSV row: expected two columns")

        name = row[0].strip()

        if not name:
            raise ValueError("Name cannot be empty")

        try:
            score = int(row[1].strip())
        except ValueError:
            raise ValueError("Score must be a whole number")

        if score < 0:
            raise ValueError("Score cannot be negative")

        records.append((name, score))

    # Initialise database and save records
    init_db()
    save_scores(records)

    # Retrieve the highest scores
    top_scorers = get_top_scores()

    if not top_scorers:
        print("No scores available")
        return

    # Display results
    for person in top_scorers:
        print(person[0])

    print(f"Score: {top_scorers[0][1]}")


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python main.py data/TestData.csv")
        sys.exit(1)

    try:
        process_file(sys.argv[1])

    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
