# Basic Questions and Answers

## 1. What does this program do?

It collects quotes, authors, and tags from https://quotes.toscrape.com/
every day at 2:00 PM and saves them in a local SQLite database.

## 2. Which Python libraries are used?

- `requests` downloads the website page.
- `BeautifulSoup` reads the HTML and finds the quote, author, and tags.
- `sqlite3` saves the data in the local database.
- `datetime` gets the current date and time.
- `csv` exports the saved data to `data.csv`.
- `time` makes the program wait and check the time again.

## 3. How does the program run every day at 2:00 PM?

The program keeps running in a loop. It checks the current time again
and again. When the time is 14:00 (2:00 PM) and it has not already run
that day, it collects and saves the data.

## 4. Where is the data saved?

The data is saved in a local SQLite database file named `data.db`, in a
table named `quotes`. It is also exported to `data.csv`.

## 5. How are duplicate rows avoided?

The database table has `UNIQUE(collected_date, quote)`. This means the
same quote cannot be saved twice on the same date.

## 6. How can I test the program without waiting until 2:00 PM?

Run this command:

```bash
python main.py --once
```

This collects and saves the data one time, immediately.
