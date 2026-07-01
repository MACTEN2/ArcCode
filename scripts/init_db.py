from app.database import SessionLocal, init_db
from app.seed import seed_initial_data


def main() -> None:
    init_db()
    db = SessionLocal()
    try:
        seed_initial_data(db)
    finally:
        db.close()
    print("Database initialized and seeded.")


if __name__ == "__main__":
    main()
