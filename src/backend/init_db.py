import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATABASE_DIR = PROJECT_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "database.db"

SCHEMA_PATH = PROJECT_DIR / "database" / "schema.sql"
SEED_PATH = PROJECT_DIR / "database" / "seed.sql"

def initialize_database():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    # Only initialize the database when it does not already exist.
    if DATABASE_PATH.exists():
        print("Database already exists.")
        return

    db = sqlite3.connect(DATABASE_PATH)

    try:
        db.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        db.executescript(SEED_PATH.read_text(encoding="utf-8"))
        db.commit()
        print("Database initialized successfully.")
    except Exception:
        db.rollback()
        DATABASE_PATH.unlink(missing_ok=True)
        raise
    finally:
        db.close()

if __name__ == "__main__":
    initialize_database()