import os
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )


def delete_media():
    media_id = int(input("Enter the media ID to delete: "))

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM media
        WHERE media_id = %s
    """, (media_id,))

    connection.commit()

    if cursor.rowcount == 1:
        print("Media item deleted successfully.")
    else:
        print("No media item was found with that ID.")

    cursor.close()
    connection.close()


# delete_media()