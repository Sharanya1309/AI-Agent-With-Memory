import sqlite3


def save_memory(memory):

    conn = sqlite3.connect("memories.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO memories(memory) VALUES(?)",
        (memory,)
    )

    conn.commit()
    conn.close()


def get_memories():

    conn = sqlite3.connect("memories.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT memory FROM memories"
    )

    data = cursor.fetchall()

    conn.close()

    return [row[0] for row in data]