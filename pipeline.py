import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SQL_DIR = BASE_DIR / "sql"
DB_PATH = BASE_DIR / "project.duckdb"

def main():
    print("Starting SQL Pipeline...")

    con = duckdb.connect(str(DB_PATH))

    try:
        sql_files = [
            "dim_category.sql",
            "fact.sql",
            "daily.sql"
        ]

        for filename in sql_files:
            file_path = SQL_DIR / filename

            print(f"\nExecuting {filename}...")

            if not file_path.exists():
                raise FileNotFoundError(
                    f"SQL file not found: {file_path}"
                )

            query = file_path.read_text(encoding="utf-8")
            con.execute(query)

            print(f"SUCCESS: {filename}")

        print("\nAll tables created successfully!")

        tables = con.execute("SHOW TABLES").fetchall()

        print("\nCreated Tables:")

        for table in tables:
            print(table[0])

        print("\nDaily Table Data:")

        result = con.execute(
            "SELECT * FROM daily"
        ).fetchall()

        for row in result:
            print(row)

    finally:
        con.close()
        print("\nDatabase connection closed.")

if __name__ == "__main__":
    main()
