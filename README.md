
# Test Score Management System

A simple Python application that reads test scores
from a CSV file, identifies the highest-scoring
individuals and stores the records in an SQLite database.

The project also provides a REST API for managing
and retrieving test scores.

## Features

- Custom CSV parser (no CSV parsing libraries).
- Reads input from a plain-text CSV file.
- Identifies the highest score.
- Supports multiple top scorers.
- Displays tied top scorers alphabetically.
- Stores records in an SQLite database.
- REST API built with Flask.
- Basic API key authentication.

## Technologies

- Python 3.10+
- Flask
- SQLite
- REST API
- Git

## Project Structure

test-score-manager/
    data/
        TestData.csv
    csv_parser.py
    database.py
    main.py
    api.py
    requirements.txt
    README.md
    .gitignore

## Installation

Clone the repository:

git clone https://github.com/sandile-nkosi/test_scores.git

Navigate into the project:

cd test-score-manager

Create a virtual environment:

python -m venv venv

Activate the environment.

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

## Running the application

Run the main program:

python main.py data/TestData.csv

The application reads the CSV file, stores the
records in SQLite and displays the top scorers.

## Example CSV

Name,Score
George Of The Jungle,78
Sipho Lolo,78
John Smith,65

Expected output:

George Of The Jungle
Sipho Lolo
Score: 78

## Running the REST API

Configure an API key:

Windows PowerShell:

$env:API_KEY="my-secret-key"

Linux/macOS:

export API_KEY="my-secret-key"

Start the API:

python api.py

The API runs on:

http://127.0.0.1:5000

## API Endpoints

POST /scores
Adds or updates a person's score.

GET /scores/<name>
Retrieves a specific person's score.

GET /top-scores
Retrieves all top scorers.

All API endpoints require an X-API-Key header.

## Database

The application automatically creates an SQLite
database called scores.db.

The database table is called test_scores.

## Assumptions

- The CSV file contains Name and Score columns.
- Each person has one current score.
- Scores are non-negative whole numbers.
- Names uniquely identify individuals.
- Multiple people may achieve the same score.
