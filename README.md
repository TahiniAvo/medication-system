# Medication Recommendation System

A simple medication recommendation system that finds the cheapest combination of medications to treat patient symptoms.

## Features
- Input symptom severities (0-10 scale)
- Set budget constraint
- Finds optimal medication combinations using backtracking algorithm
- Shows options within budget or cheapest alternative
- Modern, feminine GUI design

## Project Structure
```
medication_system/
├── symptom.py          # Symptom class
├── medication.py       # Medication class
├── patient.py          # Patient class
├── catalog.py          # Catalog class (manages symptoms & medications)
├── doctor.py           # Doctor class (backtracking algorithm)
├── database.py         # Database operations (SQLite)
├── main.py             # GUI application
└── README.md           # This file
```

## How to Run
1. Make sure you have Python 3 installed
2. Navigate to the project directory
3. Run: `python main.py`

## Algorithm
The system uses a backtracking algorithm to:
1. Filter medications that treat patient's symptoms
2. Try all combinations of medications
3. Check if combination covers all symptoms (total intensity ≥ severity)
4. Find the cheapest valid combination
5. Prune branches where cost exceeds current best solution

## Database
Uses SQLite with two tables:
- `symptoms`: Stores symptom information
- `medications`: Stores medication names, treatment intensities, and prices

Sample data is automatically populated on first run.

## Requirements
- Python 3.x
- tkinter (usually comes with Python)
- sqlite3 (comes with Python)

No external packages required!
