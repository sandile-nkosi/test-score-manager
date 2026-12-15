import sqlite3

DATABASE = "scores.db"


def init_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS test_scores (
            Name TEXT PRIMARY KEY,
            Score INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_scores(records):
    conn = sqlite3.connect(DATABASE)

    for name, score in records:
        conn.execute("""
            INSERT INTO test_scores (Name, Score)
            VALUES (?, ?)
            ON CONFLICT(Name)
            DO UPDATE SET Score = excluded.Score
        """, (name, score))

    conn.commit()
    conn.close()


def get_score(name):
    conn = sqlite3.connect(DATABASE)

    result = conn.execute("""
        SELECT Name, Score
        FROM test_scores
        WHERE Name = ?
    """, (name,)).fetchone()

    conn.close()

    return result


def get_top_scores():
    conn = sqlite3.connect(DATABASE)

    result = conn.execute("""
        SELECT Name, Score
        FROM test_scores
        WHERE Score = (
            SELECT MAX(Score)
            FROM test_scores
        )
        ORDER BY Name COLLATE NOCASE ASC
    """).fetchall()

    conn.close()

    return result
