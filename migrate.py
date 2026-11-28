"""
Database Migration Runner (migrate.py)
CS330 Project - Relational Databases

This script applies SQL migrations in sequential order from the 'migrations/'
directory. It creates a tracking table (_migrations) in MySQL so that each
migration script is only applied once.
"""

import os
import sys
import getpass
import mysql.connector

MIGRATIONS_DIR = os.path.join(os.path.dirname(__file__), "migrations")

def run_migrations(password):
    try:
        # Connect to MySQL server
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password=password
        )
        cursor = conn.cursor()
    except mysql.connector.Error as err:
        print(f"\n[ERROR] Could not connect to MySQL: {err}")
        return False

    print("\n[INFO] Connected to MySQL server.")

    # 1. Ensure database exists
    cursor.execute("CREATE DATABASE IF NOT EXISTS Linear_Algebra;")
    cursor.execute("USE Linear_Algebra;")

    # 2. Ensure migration tracking table exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS _migrations (
            id INT AUTO_INCREMENT PRIMARY KEY,
            filename VARCHAR(255) NOT NULL UNIQUE,
            applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()

    # 3. Get list of already applied migrations
    cursor.execute("SELECT filename FROM _migrations;")
    applied = {row[0] for row in cursor.fetchall()}

    # 4. Find all .sql files in migrations/ and sort them
    if not os.path.exists(MIGRATIONS_DIR):
        print(f"[ERROR] Migrations directory not found: {MIGRATIONS_DIR}")
        return False

    files = sorted([f for f in os.listdir(MIGRATIONS_DIR) if f.endswith(".sql")])

    new_count = 0
    for filename in files:
        if filename in applied:
            print(f"  [-] Already applied: {filename}")
            continue

        filepath = os.path.join(MIGRATIONS_DIR, filename)
        print(f"  [>] Applying: {filename}...")

        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()

        # Build clean SQL statements ignoring line comments (-- ...)
        clean_lines = []
        for line in lines:
            if not line.strip().startswith("--"):
                clean_lines.append(line)
        clean_sql = "".join(clean_lines)

        # Split on semicolons that appear at the END of a line or statement
        # (avoid splitting on semicolons inside text quotes like '...;...')
        import re
        raw_statements = re.split(r";\s*\n", clean_sql)
        statements = [stmt.strip() for stmt in raw_statements if stmt.strip()]

        for statement in statements:
            if statement.endswith(";"):
                statement = statement[:-1].strip()
            if statement:
                cursor.execute(statement)

        # Record migration as completed
        cursor.execute("INSERT INTO _migrations (filename) VALUES (%s);", (filename,))
        conn.commit()
        print(f"      [OK] Successfully applied {filename}")
        new_count += 1

    cursor.close()
    conn.close()

    if new_count == 0:
        print("\n[SUCCESS] Database is already up to date. No new migrations.")
    else:
        print(f"\n[SUCCESS] Applied {new_count} new migration(s). Database is ready!")
    return True

if __name__ == "__main__":
    print("=" * 60)
    print("  CS330 Database Migration Tool (Linear_Algebra)")
    print("=" * 60)

    # Allow password from argument or prompt securely
    if len(sys.argv) > 1:
        pwd = sys.argv[1]
    else:
        pwd = getpass.getpass("Enter MySQL root password: ")

    run_migrations(pwd)
