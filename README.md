# Physical Media Tracker

## Overview

The Physical Media Tracker is a Python command-line application for managing a personal collection of physical media, including Blu-rays, CDs, and video games. The program connects to a MySQL relational database and allows users to view, add, update, and delete media records.

I created this project to practice building software that communicates with a relational database. It helped me learn how Python sends SQL commands to MySQL, how database tables are related through foreign keys, and how returned database records can be displayed and used by a program.

The application provides a menu with options to view the collection, add a media item, update a media item, delete a media item, or exit the program.

## Software Demo Video

[Software Demo Video](https://www.youtube.com/watch?v=pnKsJie1Bdw)

Replace the link above with the YouTube URL for the completed demonstration. The demonstration should show the menu, viewing records, adding a record, updating a record, deleting a test record, and a brief explanation of the database and code.

## Relational Database

This project uses MySQL. The main table is `media`, which stores each piece of physical media. The `media` table uses foreign keys to connect to tables that describe the media.

### Database tables

- `media` — Stores the media name, release year, list price, and foreign keys.
- `country` — Stores the country associated with the media.
- `creator` — Stores the creator or artist.
- `disc_type` — Stores the type of disc.
- `genre` — Stores the media genre.
- `media_type` — Stores the general type of media.
- `rating` — Stores the rating for the media.

The `media` table contains the following important fields:

- `media_id` — Primary key.
- `media_name` — Name of the media item.
- `country_id`, `media_type_id`, `disc_type_id`, `genre_id`, `creator_id`, and `rating_id` — Foreign keys.
- `release_year` — Release year.
- `list_price` — Price of the item.

The view collection feature demonstrates a relational database join. It joins `media` with the other tables so the program can display names instead of only foreign-key IDs.

## CRUD Operations

The software demonstrates all four required database operations:

- **Create:** Adds a new record to the `media` table using `INSERT`.
- **Read:** Retrieves and displays the collection using `SELECT` with multiple joins.
- **Update:** Changes the name, release year, and list price using `UPDATE`.
- **Delete:** Removes a media record using `DELETE`.

The SQL statements use parameterized values so user input is passed safely to MySQL.

## Development Environment

This project was developed using Python 3.13, MySQL, MySQL Connector/Python, Visual Studio Code, and PowerShell.

Install the Python connector with:

```powershell
python -m pip install mysql-connector-python
```

Before running the program, configure the MySQL connection variables in the PowerShell terminal:

```powershell
$env:MYSQL_HOST = "127.0.0.1"
$env:MYSQL_USER = "root"
$env:MYSQL_PASSWORD = "your_mysql_password"
$env:MYSQL_DATABASE = "your_database_name"
```

Then start the application with:

```powershell
python main.py
```

The password should not be included in the source code or uploaded to GitHub.

## Useful Websites

- [MySQL Documentation](https://dev.mysql.com/doc/)
- [MySQL Connector/Python Documentation](https://dev.mysql.com/doc/connector-python/en/)
- [Python Documentation](https://docs.python.org/3/)
- [W3Schools SQL Tutorial](https://www.w3schools.com/sql/)
- [SQLite Tutorial: SQL Joins](https://www.sqlitetutorial.net/sqlite-inner-join/)

## Future Work

- Add a search option for finding media by title, creator, genre, or format.
- Improve input validation so invalid numbers and IDs do not cause the program to stop.
- Add a summary report showing the number of items by media type or genre.
- Add a graphical user interface instead of only a command-line menu.
- Add cover-art thumbnails or links to images for each media item.
- Move the repeated database connection code into one shared module.
