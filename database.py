"""
Database module for the Research Paper Agent.
Handles saving and checking for previously processed papers using SQLite.
"""
import sqlite3

conn = sqlite3.connect("papers.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS papers(
id TEXT PRIMARY KEY,
title TEXT,
summary TEXT,
link TEXT,
published TEXT
)
""")

conn.commit()

def paper_exists(paper_id):
    """Check if a paper has already been processed and stored in the database."""
    cursor.execute("SELECT id FROM papers WHERE id=?", (paper_id,))
    return cursor.fetchone()

def save_paper(id, title, summary, link, published):
    """Save paper details to the SQLite database."""
    cursor.execute(
        "INSERT INTO papers VALUES(?,?,?,?,?)",
        (id, title, summary, link, published)
    )
    conn.commit()