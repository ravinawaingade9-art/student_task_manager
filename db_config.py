import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "GgHy97cATuc3p28.root",
        password = "CqpDqf1PCrAxKAes",
        database = "student_task_manager"

    )

    return connection