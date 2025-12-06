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
IF NOT EXISTS(SELECT * FROM sys.objects WHERE name = 'Grades' AND type= 'U')
BEGIN
    CREATE TABLE Grades (
        GradeID INT IDENTITY(1,1) PRIMARY KEY ,
        StudentID INT,
        CourseID INT,
        Grade DECIMAL(5,2)
    
        CONSTRAINT FK_Grades_Students FOREIGN KEY (StudentID)
            REFERENCES Students(StudentID),

        CONSTRAINT FK_Grades_Courses FOREIGN KEY (CourseID)
            REFERENCES Courses(CourseID)
    );
END
""")

print("grade table created successfully")
cursor.close()
connection.close()