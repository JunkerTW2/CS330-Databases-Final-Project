"""
Linear Algebra Topic Navigator & Prerequisite Explorer
CS330 Database-Driven UI Project
"""

import streamlit as st
import mysql.connector

# Page Configuration
st.set_page_config(
    page_title="Linear Algebra Topic Explorer",
    page_icon="📐",
    layout="wide"
)

# -----------------------------------------------------------------------------
# Database Connection Helper
# -----------------------------------------------------------------------------
def get_db_connection(password=""):
    """
    Establishes connection to MySQL database.
    Users can provide their local password via the sidebar.
    """
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password=password,
            database="Linear_Algebra"
        )
        return conn, None
    except mysql.connector.Error as err:
        return None, str(err)

def run_query(conn, query, params=None):
    """Executes a parameterized SQL query and returns column headers and rows."""
    if not query or query.strip() == "":
        return [], []
    cursor = conn.cursor()
    cursor.execute(query, params or ())
    columns = [col[0] for col in cursor.description] if cursor.description else []
    rows = cursor.fetchall()
    cursor.close()
    return columns, rows

# -----------------------------------------------------------------------------
# Sidebar: Database Credentials & Status
# -----------------------------------------------------------------------------
st.sidebar.title("🔧 Database Settings")
db_password = st.sidebar.text_input("MySQL Root Password", type="password", value="")

conn, conn_err = get_db_connection(db_password)

if conn_err:
    st.sidebar.error(f"⚠️ Connection Failed: {conn_err}")
    st.sidebar.info("Please enter your MySQL root password above to connect to 'Linear_Algebra'.")
    st.title("📐 Linear Algebra Topic & Prerequisite Explorer")
    st.warning("👈 Enter your MySQL password in the left sidebar to load data from the database.")
    st.stop()
else:
    st.sidebar.success(" Connected to MySQL (Linear_Algebra)")

# -----------------------------------------------------------------------------
# Main Application Header & Metrics
# -----------------------------------------------------------------------------
st.title("📐 Linear Algebra Topic & Prerequisite Explorer")
st.caption("CS330 Final Project: Interactive Database-Driven UI powered by MySQL & Streamlit")

# =============================================================================
# METRIC COUNTERS
# =============================================================================
# TODO [METRIC 1]: Write a query to count all topics in the topics table.
query_count_topics = """
    SELECT COUNT(topics.id) AS 'Total Topics'
    FROM topics;
"""

# TODO [METRIC 2]: Write a query to count all categories in the categories table.
query_count_categories = """
    SELECT COUNT(categories.id) AS 'Total Categories'
    FROM categories;
"""

# TODO [METRIC 3]: Write a query to count all links in the prerequisites table.
query_count_prereqs = """
    SELECT COUNT(prerequisites.prereq_topic_id) AS 'Total Links'
    FROM prerequisites;
"""

_, topic_count_rows = run_query(conn, query_count_topics)
_, cat_count_rows = run_query(conn, query_count_categories)
_, prereq_count_rows = run_query(conn, query_count_prereqs)

total_topics = topic_count_rows[0][0] if topic_count_rows else 0
total_cats = cat_count_rows[0][0] if cat_count_rows else 0
total_prereqs = prereq_count_rows[0][0] if prereq_count_rows else 0

col1, col2, col3 = st.columns(3)
col1.metric("Total Core Topics", total_topics)
col2.metric("Categories", total_cats)
col3.metric("Prerequisite Dependency Links", total_prereqs)

st.divider()

# -----------------------------------------------------------------------------
# Navigation Tabs
# -----------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📚 Topics & Categories",
    "🎯 Prerequisite Explorer",
    "🗺️ Learning Pathways (2-Hops)",
    "📊 SQL Analytics & Anti-Joins"
])

# =============================================================================
# TAB 1: Topics & Categories (Q1, Q3, Q4)
# =============================================================================
with tab1:
    st.subheader("Explore Topics by Category")
    
    # Dropdown query: Get all category names sorted alphabetically
    # TODO [TAB 1 - DROPDOWN]: Write a query to select category names sorted alphabetically.
    query_categories_dropdown = """
        SELECT categories.category AS 'Category'
        FROM categories
        ORDER BY categories.category ASC;
    """
    _, cat_rows = run_query(conn, query_categories_dropdown)
    category_options = ["All Categories"] + [row[0] for row in cat_rows]
    selected_cat = st.selectbox("Filter topics by Category:", category_options)
    
    if selected_cat == "All Categories":
        # TODO [TAB 1 - Q3]:
        # Goal: List every topic name, its category name, and its topic description.
        # Hint: This is your Question 3 from your practice! 
        #       Join topics <-> topic_categories <-> categories.
        #       Order by topic name alphabetically.
        query_all_topics = """
            SELECT topics.name, categories.category, topics.description
            FROM topics
            INNER JOIN topic_categories ON topic_categories.topic_id = topics.id
            INNER JOIN categories ON categories.id = topic_categories.category_id
            ORDER BY topics.id ASC;
        """
        cols, rows = run_query(conn, query_all_topics)
    else:
        # TODO [TAB 1 - Q4]:
        # Task: Return the topic name, category name, and topic description for only the topics belonging to the selected category (%s).
        query_filtered_topics = """
            SELECT topics.name, categories.category, topics.description
            FROM topics
            INNER JOIN topic_categories ON topic_categories.topic_id = topics.id
            INNER JOIN categories ON categories.id = topic_categories.category_id
            WHERE categories.category = %s;
        """
        cols, rows = run_query(conn, query_filtered_topics, (selected_cat,))
    
    if rows:
        st.dataframe(
            [dict(zip(cols, r)) for r in rows],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Write the SQL query above in `app.py` to display topics.")

# =============================================================================
# TAB 2: Prerequisite Explorer (Q6, Q7, Q8)
# =============================================================================
with tab2:
    st.subheader("Direct Prerequisites & Downstream Unlocks")
    
    # TODO [TAB 2 - DROPDOWN]:
    # Task: Retrieve the id and name of all topics, ordered by id ascending.
    query_topics_dropdown = """
        SELECT topics.id, topics.name
        FROM topics
        ORDER by topics.id ASC;
    """
    _, all_topics = run_query(conn, query_topics_dropdown)
    topic_map = {row[1]: row[0] for row in all_topics}
    
    if topic_map:
        selected_topic_name = st.selectbox("Select a Topic to inspect:", list(topic_map.keys()))
        selected_topic_id = topic_map[selected_topic_name]
        
        col_left, col_right = st.columns(2)
        
        # Left Column: What must I learn BEFORE this topic? (Q7)
        with col_left:
            st.markdown("#### ⬅️ What you need first (Prerequisites)")
            # TODO [TAB 2 - Q7]:
            # Task: For the given target topic ID (%s), return the names of its direct prerequisites and the prerequisite descriptions.
            query_incoming_prereqs = """
                SELECT prereq_topic.name AS 'Prequisite', prerequisites.description AS 'Description of Prerequisite'
                FROM prerequisites
                INNER JOIN topics AS prereq_topic ON prereq_topic.id = prerequisites.prereq_topic_id
                WHERE prerequisites.topic_id = %s;
            """
            cols_in, rows_in = run_query(conn, query_incoming_prereqs, (selected_topic_id,))
            if rows_in:
                for r in rows_in:
                    st.info(f"**{r[0]}**\n\n_{r[1]}_")
            else:
                st.write("No incoming prerequisites found (or query needs to be written).")
                
        # Right Column: What does this topic UNLOCK next? (Q8)
        with col_right:
            st.markdown("#### ➡️ What this topic unlocks next")
            # TODO [TAB 2 - Q8]:
            # Task: For the given prerequisite topic ID (%s), return the names of the topics it directly unlocks and the prerequisite descriptions.
            query_outgoing_unlocks = """
                SELECT topics.name AS 'Topic Name', prerequisites.description AS 'Prerequisite Description'
                FROM prerequisites
                INNER JOIN topics ON topics.id = prerequisites.topic_id
                WHERE prerequisites.prereq_topic_id = %s;
            """
            cols_out, rows_out = run_query(conn, query_outgoing_unlocks, (selected_topic_id,))
            if rows_out:
                for r in rows_out:
                    st.warning(f"**{r[0]}**\n\n_{r[1]}_")
            else:
                st.write("No downstream unlocks found (or query needs to be written).")
    else:
        st.info("Write `query_topics_dropdown` to populate the topic selection list.")

# =============================================================================
# TAB 3: 2-Hop Learning Pathways (Q12)
# =============================================================================
with tab3:
    st.subheader("Multi-Hop Learning Path Trace (2 Steps Forward)")
    st.markdown("Starting from any topic, discover where your learning journey takes you in two hops.")
    
    if topic_map:
        start_topic_name = st.selectbox("Select Starting Point:", list(topic_map.keys()), key="hop_start")
        
        # TODO [TAB 3 - Q12]:
        # Task: Starting from the topic with the given name (%s), trace 2 hops forward along prerequisite links.
        #       Return: Starting Topic Name, Step 1 Topic Name, and Step 2 Topic Name.
        query_two_hops = """
            SELECT first_topic.name AS 'Topic Name', second_topic.name AS 'Leads to', third_topic.name AS 'Which leads to'
            FROM prerequisites
            INNER JOIN topics AS first_topic ON first_topic.id = prerequisites.prereq_topic_id
            INNER JOIN topics AS second_topic ON second_topic.id = prerequisites.topic_id
            INNER JOIN prerequisites AS hop ON hop.prereq_topic_id = second_topic.id
            INNER JOIN topics AS third_topic ON third_topic.id = hop.topic_id
            WHERE first_topic.name =  %s
        """
        cols_hop, rows_hop = run_query(conn, query_two_hops, (start_topic_name,))
        
        if rows_hop:
            st.dataframe(
                [dict(zip(cols_hop, r)) for r in rows_hop],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("Write `query_two_hops` above in `app.py` to see 2-hop paths.")

# =============================================================================
# TAB 4: SQL Analytics & Anti-Joins (Q5, Q9, Q10)
# =============================================================================
with tab4:
    st.subheader("Database Schema Analytics")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.markdown("##### 🔢 Prerequisite Count per Topic (Q9 - LEFT JOIN)")
        # TODO [TAB 4 - Q9]:
        # Task: Return all topic names and the count of their direct prerequisites, ordered by count descending.
        query_q9 = """
            SELECT topics.name AS 'Topic Name', COUNT(target_topic.prereq_topic_id) AS 'Prerequisite Count'
            FROM topics
            LEFT JOIN prerequisites AS target_topic ON target_topic.topic_id = topics.id
            GROUP BY topics.name
            ORDER BY COUNT(target_topic.prereq_topic_id) DESC;
        """
        cols_q9, rows_q9 = run_query(conn, query_q9)
        if rows_q9:
            st.dataframe([dict(zip(cols_q9, r)) for r in rows_q9], hide_index=True, use_container_width=True)
        else:
            st.info("Write `query_q9` to see prerequisite counts.")
        
    with col_b:
        st.markdown("##### 🏷️ Interdisciplinary Topics (Q5 - HAVING COUNT > 1)")
        # TODO [TAB 4 - Q5]:
        # Task: Return topic names and their category counts for topics that belong to more than one category, ordered by count descending.
        query_q5 = """
            SELECT topics.name AS 'Topic Name', COUNT(topic_categories.category_id) AS 'Number of Categories'
            FROM topics
            INNER JOIN topic_categories ON topic_categories.topic_id = topics.id
            GROUP BY topics.name
            HAVING COUNT(topic_categories.category_id) > 1
            ORDER BY COUNT(topic_categories.category_id) DESC;
        """
        cols_q5, rows_q5 = run_query(conn, query_q5)
        if rows_q5:
            st.dataframe([dict(zip(cols_q5, r)) for r in rows_q5], hide_index=True, use_container_width=True)
        else:
            st.info("Write `query_q5` to see interdisciplinary topics.")
        
    st.markdown("##### 🧭 Boundaries: Foundation & Destination Topics (Q10 - Anti-Joins with UNION)")
    # TODO [TAB 4 - Q10]:
    # Task: Return a unified list containing both:
    #       1. Topics that have no prerequisites (labeled 'Root Foundation')
    #       2. Topics that no other topic lists as a prerequisite (labeled 'Terminal Destination')
    query_q10 = """
        SELECT topics.name AS 'Topic Name', 'Root Foundation' AS 'Type'
        FROM topics
        LEFT JOIN prerequisites ON prerequisites.topic_id = topics.id
        WHERE prerequisites.prereq_topic_id IS NULL
        UNION
        SELECT topics.name, 'Terminal Destination'
        FROM topics
        LEFT JOIN prerequisites ON prerequisites.prereq_topic_id = topics.id
        WHERE prerequisites.topic_id IS NULL;
    """
    cols_q10, rows_q10 = run_query(conn, query_q10)
    if rows_q10:
        st.dataframe([dict(zip(cols_q10, r)) for r in rows_q10], hide_index=True, use_container_width=True)
    else:
        st.info("Write `query_q10` to see boundary topics.")

# Clean close of connection
conn.close()
