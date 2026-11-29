import os
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )


def update_media():
    media_id = int(input("Enter the media ID to update: "))
    new_name = input("Enter the new media name: ")
    new_year = int(input("Enter the new release year: "))
    new_price = float(input("Enter the new list price: "))

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE media
        SET media_name = %s,
            release_year = %s,
            list_price = %s
        WHERE media_id = %s
    """, (new_name, new_year, new_price, media_id))

    connection.commit()

    if cursor.rowcount == 1:
        print("Media item updated successfully.")
    else:
        print("No media item was found with that ID.")

    cursor.close()
    connection.close()


# update_media()