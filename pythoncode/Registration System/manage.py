import sqlite3 
from pathlib import Path

class Manage:
    # Connects to the database(resgister.db) and creates a table if it doesn't exist
    def __init__(self, db_name="register.db"):
        self.db_path = Path(__file__).resolve().with_name(db_name)
        self.connection = sqlite3.connect(self.db_path)
        self.cursor = self.connection.cursor()
        self.connection.row_factory = sqlite3.Row
        self.create_table()

    # Creates the members table in the database automatically when the program starts if it doesn't exist
    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE members (
              student_id INTEGER NOT NULL UNIQUE PRIMARY KEY,
              firstname VARCHAR(100) NOT NULL,
              lastname VARCHAR(100) NOT NULL,
              year_of_study INTEGER,
              programming_language VARCHAR(10),
              class_guild VARCHAR(50),
              skill_level VARCHAR(20),
              technical_requirements VARCHAR(100)
            )
            """)
        self.connection.commit()

    def register_member(self, firstname, lastname, student_id, year_of_study, programming_language, class_guild, skill_level, technical_requirements):
        try:
            self.cursor.execute("""
              INSERT INTO members(firstname, lastname, student_id, year_of_study, programming_language, class_guild, skill_level, technical_requirements)
              VALUES  (?, ?, ?, ?, ?, ?, ?, ?)""",
              (
                firstname.strip(),
                lastname.strip(),
                student_id,
                year_of_study,
                programming_language.strip(),
                class_guild.strip(),
                skill_level.strip(),
                technical_requirements.strip()
              ))
            self.connection.commit()
            return self.get_member_by_id(student_id)
        except sqlite3.IntegrityError: # Triggered when trying to insert a duplicate student_id
            return None

    # Gets a member from the database by their student_id
    def get_member_by_id(self, student_id):
        self.cursor.execute("SELECT * FROM members WHERE student_id = ?", (student_id,))
        return self.cursor.fetchone()

    # Gets all the members from the database
    def get_all_members(self):
        self.cursor.execute("SELECT * FROM members")
        return self.cursor.fetchall()

    # Searches for members in the database based on a search term
    def search_members(self, search_term):
        self.cursor.execute("""
          SELECT * FROM members
          WHERE firstname LIKE ? OR lastname LIKE ? OR programming_language LIKE ? OR class_guild LIKE ? OR skill_level LIKE ? OR technical_requirements LIKE ? """,
          (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%", f"%{search_term}%", f"%{search_term}%", f"%{search_term}%"))
        return self.cursor.fetchall()

    # Updates a member's information in the database based on their student_id
    def update_member(self, student_id, firstname=None, lastname=None, year_of_study=None, programming_language=None, class_guild=None, skill_level=None, technical_requirements=None):
        fields_to_update = {}
        if firstname is not None:
            fields_to_update["firstname"] = firstname
        if lastname is not None:
            fields_to_update["lastname"] = lastname
        if year_of_study is not None:
            fields_to_update["year_of_study"] = year_of_study
        if programming_language is not None:
            fields_to_update["programming_language"] = programming_language
        if class_guild is not None:
            fields_to_update["class_guild"] = class_guild
        if skill_level is not None:
            fields_to_update["skill_level"] = skill_level
        if technical_requirements is not None:
            fields_to_update["technical_requirements"] = technical_requirements

        if fields_to_update:
            set_clause = ", ".join([f"{key} = ?" for key in fields_to_update])
            values = list(fields_to_update.values()) + [student_id]
            self.cursor.execute(f"UPDATE members SET {set_clause} WHERE student_id = ?", values)
            self.connection.commit()

    # Deletes a member from the database based on their student_id
    def delete_member(self, student_id):
        self.cursor.execute("DELETE FROM members WHERE student_id = ?", (student_id,))
        self.connection.commit()

    # Closes the database connection
    def close(self):
        self.connection.close()