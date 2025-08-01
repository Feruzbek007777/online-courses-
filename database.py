import sqlite3

class Database:
    def __init__(self, db_name: str = 'main.db'):
        self.database = db_name


    def execute(self, sql, *args, commit: bool = False, fetchone: bool = False, fetchall: bool = False):
        with sqlite3.connect(self.database) as db:
            cursor = db.cursor()
            cursor.execute(sql, args)

            result = None

            if fetchone:
                result = cursor.fetchone()
            elif fetchall:
                result = cursor.fetchall()

            if commit:
                db.commit()

        return result

    def create_table_courses(self):
        sql = '''CREATE TABLE IF NOT EXISTS courses(
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT
        )'''
        self.execute(sql, commit=True)


    def insert_courses(self, course_name):
        sql = '''INSERT INTO courses(course_name) VALUES (?)'''
        self.execute(sql,course_name, commit=True)

    def select_courses(self):
        sql = "SELECT * FROM courses"
        self.execute(sql, fetchall=True)

    def create_table_info(self) :
        sql = '''
        CREATE TABLE IF NOT EXISTS course_info(
            info_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT,
            info_text TEXT
        )
        '''
        self.execute(sql, commit=True)

    def insert_course_info(self, course_name, info_text) :
        sql = '''INSERT INTO course_info(course_name, info_text) VALUES (?, ?)'''
        self.execute(sql, course_name, info_text, commit=True)

    def select_courses_info(self) :
        sql = "SELECT * FROM courses"
        return self.execute(sql, fetchall=True)







