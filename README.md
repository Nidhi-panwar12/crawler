# Daily Website Data Collector

A small Python program that collects data from a website every day at
**2:00 PM** and saves it in a local database.

## Website used

https://quotes.toscrape.com/

This website is made for practicing web scraping. The program collects:

- quote
- author
- tags
- date and time of collection

## Files

- `main.py` — the main program
- `requirements.txt` — Python libraries needed
- `data.db` — local SQLite database, created when the program runs
- `data.csv` — exported data, created when the program runs
- `ANSWERS.md` — answers to basic questions about this program

## How to run

1. Install Python.
2. Open a terminal in this folder.
3. Install the libraries:

```bash
pip install -r requirements.txt
```

4. Test the program one time:

```bash
python main.py --once
```

5. Start the daily program:

```bash
python main.py
```

Keep the terminal window open. The program will collect data every day
at 2:00 PM. Press `Ctrl + C` to stop it.

## Database

The program uses SQLite, a local database stored in the `data.db` file.
The `quotes` table saves the collection date, collection time, quote,
author, tags, and source website.

The program does not save the same quote twice on the same date.
