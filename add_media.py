import os
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )


def add_media():
    media_name = input("Media name: ")
    country_id = int(input("Country ID: "))
    media_type_id = int(input("Media type ID: "))
    disc_type_id = int(input("Disc type ID: "))
    genre_id = int(input("Genre ID: "))
    creator_id = int(input("Creator ID: "))
    rating_id = int(input("Rating ID: "))
    release_year = int(input("Release year: "))
    list_price = float(input("List price: "))

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO media (
            media_name,
            country_id,
            media_type_id,
            disc_type_id,
            genre_id,
            creator_id,
            rating_id,
            release_year,
            list_price
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        media_name,
        country_id,
        media_type_id,
        disc_type_id,
        genre_id,
        creator_id,
        rating_id,
        release_year,
        list_price
    ))

    connection.commit()

    print(f"{media_name} was added successfully.")

    cursor.close()
    connection.close()


# add_media()