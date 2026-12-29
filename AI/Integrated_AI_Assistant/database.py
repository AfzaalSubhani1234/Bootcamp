
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():

    connection = psycopg2.connect(DATABASE_URL)

    return connection


def create_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id SERIAL PRIMARY KEY,
            role VARCHAR(20) NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()

    cursor.close()
    connection.close()

    print("Table created successfully!")


def save_message(role, message):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO conversations (role, message)
        VALUES (%s, %s)
        """,
        (role, message)
    )

    connection.commit()

    cursor.close()
    connection.close()

    print("Message saved successfully!")


def get_messages():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, role, message, created_at
        FROM conversations
        ORDER BY id ASC
    """)

    messages = cursor.fetchall()

    cursor.close()
    connection.close()

    return messages


if __name__ == "__main__":

    messages = get_messages()

    for message in messages:
        print(message)
