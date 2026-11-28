# Linear Algebra Topic Navigator & Prerequisite Explorer
**Course:** CS330 - Relational Databases  
**Artifact Repository & Exam Companion**

## Academic Integrity & AI Collaboration Statement
As encouraged in the course guidelines, an AI assistant was utilized as a collaborator during this project. 
* **Student Work:** 100% of the relational schema design, 3NF normalization decisions, and SQL statements (`Data.sql`, `Selects.sql`, and all queries embedded in `app.py`) were conceptualized, written, debugged, and verified by the student.
* **AI Collaboration:** The AI assistant was consulted for conceptual guidance on how automated migration runners operate (`migrate.py`), Streamlit syntax boilerplate, and file naming structure. The student understands and can explain the schema, relationships, and queries in accordance with final exam requirements.
**Course:** CS330 - Relational Databases  
**Artifact Repository & Exam Companion**

This project satisfies all CS330 course requirements:
1. **Relational Database & 3NF Normalization:** 4-table relational database with primary keys, foreign keys, and composite primary keys.
2. **Organized Migrations:** Incremental schema creation and data seeding scripts managed by an automated migration tool.
3. **Database-Driven UI:** Python and Streamlit web dashboard querying MySQL dynamically.
4. **Structured System Evolution:** 4-week architectural evolution documented for the final exam.

---

## Folder Contents
* `app.py`: The complete Streamlit web application.
* `migrate.py`: The database migration runner script.
* `migrations/`:
  * `001_create_schema.sql`: Creates the database and normalized 3NF tables with constraints.
  * `002_seed_data.sql`: Seeds verified linear algebra topics, categories, and prerequisite relationships.
* `Data.sql` & `Linear Algebra Schema.sql`: Original reference SQL scripts.
* `Selects.sql`: The complete suite of 12 verified test queries.
* `final_exam_prep.md`: Detailed diagrams, one-line weekly summaries, and the 1-page SQL showcase script for the CS330 Final Exam.
* `sql_mistakes_tracker.md`: Learning log tracking common SQL traps, debugging checklists, and exam self-check rules.
* `README.md`: This file.

---

## How to Set Up and Run the Project

### Step 1: Run Database Migrations
Before launching the UI, ensure your MySQL server is running and run the migration runner to apply the schema and seed data in order:

```powershell
python migrate.py
```
*Enter your MySQL root password when prompted.* The script will automatically verify and apply `001_create_schema.sql` and `002_seed_data.sql`.

---

### Step 2: Launch the Streamlit Web Application
Streamlit apps cannot be run with plain `python app.py`. Launch the web interface using:

```powershell
python -m streamlit run app.py
```

### Step 3: Open in Browser & Connect
Your default web browser will automatically open:
```text
http://localhost:8501
```

In the left sidebar under **Database Settings**, enter your MySQL root password. The dashboard will connect and display:
1. **Overview Metrics:** Total Topics, Categories, and Prerequisite Dependency Links.
2. **Tab 1 (Topics & Categories):** Interactive dropdown filtering topics by mathematical domain.
3. **Tab 2 (Prerequisite Explorer):** Topic selector showing required prior topics and what the topic unlocks next.
4. **Tab 3 (Learning Pathways):** 2-hop forward learning path tracer.
5. **Tab 4 (Schema Analytics):** Live aggregations, interdisciplinary topic filters (`HAVING`), and boundary detection via `UNION` anti-joins.
