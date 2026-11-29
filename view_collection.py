import os
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )


def view_collection():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            m.media_id,
            m.media_name,
            mt.media_type_name,
            dt.disc_type_name,
            g.genre_name,
            cr.creator_name,
            co.country_name,
            r.rating_name,
            m.release_year,
            m.list_price
        FROM media AS m
        JOIN media_type AS mt
            ON m.media_type_id = mt.media_type_id
        JOIN disc_type AS dt
            ON m.disc_type_id = dt.disc_type_id
        JOIN genre AS g
            ON m.genre_id = g.genre_id
        JOIN creator AS cr
            ON m.creator_id = cr.creator_id
        JOIN country AS co
            ON m.country_id = co.country_id
        JOIN rating AS r
            ON m.rating_id = r.rating_id
        ORDER BY m.media_name;
    """)

    records = cursor.fetchall()

    cursor.close()
    connection.close()

    print("\nPhysical Media Collection")

    for item in records:
        print(
            f"{item['media_id']}: {item['media_name']} | "
            f"{item['media_type_name']} | "
            f"{item['disc_type_name']} | "
            f"{item['genre_name']} | "
            f"{item['creator_name']} | "
            f"{item['release_year']} | "
            f"${item['list_price']}"
        )


# view_collection()