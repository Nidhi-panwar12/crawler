"""
Daily Website Data Collector

Collects quotes from https://quotes.toscrape.com/ every day at 2:00 PM
and saves them in a local SQLite database (data.db).
It also exports the saved data to data.csv.

Run the daily program:
    python main.py

Test it one time now:
    python main.py --once
"""

import csv
import sqlite3
import sys
import time
from datetime import datetime

import requests
from bs4 import BeautifulSoup

WEBSITE_URL = "https://quotes.toscrape.com/"
DATABASE_FILE = "data.db"
CSV_FILE = "data.csv"
RUN_TIME = "14:00"  # 2:00 PM


def create_table():
    """Create the database table if it does not already exist."""
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            collected_date TEXT NOT NULL,
            collected_at TEXT NOT NULL,
            quote TEXT NOT NULL,
            author TEXT NOT NULL,
            tags TEXT,
            source_url TEXT NOT NULL,
            UNIQUE(collected_date, quote)
        )
        """
    )
    connection.commit()
    connection.close()


def collect_quotes():
    """Download the website page and return a list of quotes."""
    response = requests.get(WEBSITE_URL, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = []

    for item in soup.select("div.quote"):
        quote = item.select_one("span.text").get_text(strip=True)
        author = item.select_one("small.author").get_text(strip=True)
        tags = ", ".join(tag.get_text(strip=True) for tag in item.select("a.tag"))
        quotes.append((quote, author, tags))

    return quotes


def save_quotes(quotes):
    """Save today's quotes in SQLite. Return how many new rows were saved."""
    now = datetime.now()
    collected_date = now.strftime("%Y-%m-%d")
    collected_at = now.strftime("%Y-%m-%d %H:%M:%S")

    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()
    saved = 0

    for quote, author, tags in quotes:
        cursor.execute(
            """
            INSERT OR IGNORE INTO quotes
                (collected_date, collected_at, quote, author, tags, source_url)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (collected_date, collected_at, quote, author, tags, WEBSITE_URL),
        )
        saved += cursor.rowcount

    connection.commit()
    connection.close()
    return saved


def export_csv():
    """Export all saved rows to data.csv so the data is easy to see."""
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT collected_date, collected_at, quote, author, tags, source_url
        FROM quotes
        ORDER BY collected_date, id
        """
    )
    rows = cursor.fetchall()
    connection.close()

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(
            ["collected_date", "collected_at", "quote", "author", "tags", "source_url"]
        )
        writer.writerows(rows)


def run_once():
    create_table()
    quotes = collect_quotes()
    saved = save_quotes(quotes)
    export_csv()
    print(f"Done. Found {len(quotes)} quotes. Saved {saved} new rows.")
    print(f"Database: {DATABASE_FILE}")
    print(f"CSV file: {CSV_FILE}")


def run_every_day():
    """Keep the program running and collect data daily at 2:00 PM."""
    print("Program started. It will collect data every day at 2:00 PM.")
    print("Keep this window open. Press Ctrl + C to stop.")
    last_run_date = None

    while True:
        now = datetime.now()
        today = now.strftime("%Y-%m-%d")

        if now.strftime("%H:%M") == RUN_TIME and last_run_date != today:
            print(f"Collecting data at {now.strftime('%Y-%m-%d %H:%M:%S')}...")
            try:
                run_once()
            except Exception as error:
                print(f"Something went wrong: {error}")
            last_run_date = today

        time.sleep(20)


if __name__ == "__main__":
    if "--once" in sys.argv:
        run_once()
    else:
        run_every_day()
