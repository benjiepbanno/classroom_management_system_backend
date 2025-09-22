import pymysql


def create_connection():
    try:
        conn = pymysql.connect(
            host='127.0.0.1',
            user='root',
            password='',
            database='test'
        )
        return conn
    except Exception as e:
        print(f"Error creating connection: {e}")
        return None

def get_students_from_db():

    conn = create_connection()
    if conn is None:
        return "Error connecting to database"

    sql = "SELECT * FROM students"
    
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute(sql)
            results = cursor.fetchall()
            return results
    
    except Exception as e:
        return "Error fetching students: " + str(e)

    finally:
        if conn:
            conn.close()

def insert_student_to_db(lastname: str, firstname: str):

    conn = create_connection()
    if conn is None:
        return "Error connecting to database"

    sql = """
    INSERT INTO students (last_name, first_name) VALUES (%s, %s)
    """

    values = (lastname, firstname)

    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, values)
            conn.commit()
            
            return cursor.lastrowid
    
    except Exception as e:
        return -1

    finally:
        if conn:
            conn.close()





