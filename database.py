import pymysql

connection = pymysql.connect(
    host="clouddesk-rds.cdyyca8mkk8p.ap-south-1.rds.amazonaws.com",
    user="admin",
    password="yuvacrazy",
    database="CloudDesk",
    port=3306
)


def create_table():

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tickets (

        ticket_id INT AUTO_INCREMENT PRIMARY KEY,

        employee_name VARCHAR(100),

        issue_title VARCHAR(200),

        description TEXT,

        priority VARCHAR(20),

        department VARCHAR(50),

        status VARCHAR(20),

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    connection.commit()

    print("Tickets table verified.")