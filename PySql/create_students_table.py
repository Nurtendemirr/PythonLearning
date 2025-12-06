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
IF NOT EXISTS (SELECT * FROM sys.objects WHERE name='Students' AND type='U')
BEGIN
    CREATE TABLE Students (
        StudentID INT IDENTITY(1,1) PRIMARY KEY,
        FirstName NVARCHAR(50),
        LastName NVARCHAR(50),
        BirthDate DATE,
        Email NVARCHAR(100)
    );
END
""")

print("Students tablo oluşturma işlemi tamamlandı!")

cursor.close()
connection.close()
