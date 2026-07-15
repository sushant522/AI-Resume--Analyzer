import sqlite3
import streamlit as st
import os

DB_PATH = os.path.join(os.getcwd(), "resume_analyzer.db")


def get_database_connection():
    """
    Connect to SQLite database (PC + Hugging Face safe).
    """
    try:
        connection = sqlite3.connect(DB_PATH, check_same_thread=False)

        # improves stability in Streamlit/HF
        connection.execute("PRAGMA journal_mode=WAL")

        cursor = connection.cursor()
        return connection, cursor

    except Exception as e:
        st.error(f"❌ Database connection failed: {e}")
        return None, None


def create_tables(cursor):
    table_sql = """
    CREATE TABLE IF NOT EXISTS user_data (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Name TEXT,
        Email_id TEXT,
        Resume_score TEXT,
        Timestamp TEXT,
        Page_no TEXT,
        Predicted_field TEXT,
        User_level TEXT,
        Actual_skills TEXT,
        Recommended_skills TEXT
    )
    """
    cursor.execute(table_sql)


def insert_data(
    connection,
    cursor,
    name,
    email,
    res_score,
    timestamp,
    no_of_pages,
    recommended_field,
    candidate_level,
    skills,
    recommended_skills
):
    """
    Insert resume analysis data into the user_data table.
    Args:
        connection: Active MySQL connection.
        cursor: Database cursor.
        name : Candidate's name.
        email : Candidate's email.
        resume_score : Resume score.
        timestamp : Analysis timestamp.
        page_count : Number of resume pages.
        predicted_field : Predicted career field.
        candidate_level : Candidate experience level.
        skills : Extracted skills.
        recommended_skills : Suggested skills.
    """

    try:
        insert_sql = """
        INSERT INTO user_data (
            Name,
            Email_id,
            Resume_score,
            Timestamp,
            Page_no,
            Predicted_field,
            User_level,
            Actual_skills,
            Recommended_skills
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        values = (
            name,
            email,
            str(res_score),
            timestamp,
            str(no_of_pages),
            recommended_field,
            candidate_level,
            ", ".join(skills) if isinstance(skills, list) else str(skills),
            ", ".join(recommended_skills) if isinstance(recommended_skills, list) else str(recommended_skills),
        )

        cursor.execute(insert_sql, values)
        connection.commit()

        return True

    except Exception as e:
        st.error(f"❌ Failed to insert data: {e}")
        return False


def close_connection(connection):
    if connection:
        connection.close()