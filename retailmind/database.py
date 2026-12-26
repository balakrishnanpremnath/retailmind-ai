import sqlite3
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATABASE_PATH = PROJECT_ROOT / "data" / "retailmind.db"

SCHEMA_PATH = PROJECT_ROOT / "sql" / "schema.sql"


def get_connection(db_path=DATABASE_PATH):
    """Create a database connection."""

    db_path = Path(db_path)

    db_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(db_path)

    connection.execute("PRAGMA foreign_keys = ON")

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database(db_path=DATABASE_PATH):
    """Initialize the database using the SQL schema."""

    schema = SCHEMA_PATH.read_text(
        encoding="utf-8-sig"
    )

    connection = get_connection(db_path)

    try:
        connection.executescript(schema)

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()

    print("RetailMind AI - Database Initialized")
    print("Database location:", DATABASE_PATH)