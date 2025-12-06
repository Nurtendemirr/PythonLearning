import pyodbc

connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-CM25P3P\\SQLEXPRESS;"
    "Database=StudentSystemDB;"
    "Trusted_Connection=yes;",
    autocommit=True
)

cursor = connection.cursor()
cursor.execute("""
IF NOT EXISTS (SELECT * FROM sys.objects WHERE name = 'Courses' AND type = 'U')
BEGIN 
    CREATE TABLE Courses (
    CourseID INT IDENTITY(1,1) PRIMARY KEY ,
    CourseName VARCHAR(100),
    Credit INT
    );
END
 """)

print("courses table created")
cursor.close()
connection.close()
