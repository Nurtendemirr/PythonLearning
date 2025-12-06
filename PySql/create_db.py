import pyodbc


# 1) SQL Server'a bağlan
connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-CM25P3P\\SQLEXPRESS;"    # SSMS'teki sunucu adı
    "Database=master;"                       # master'a bağlanıyoruz
    "Trusted_Connection=yes;",
    autocommit=True                          # ÖNEMLİ: CREATE DATABASE için şart
)

print("SQL Server bağlantısı başarılı!")

cursor = connection.cursor()

# 2) Veritabanını oluştur
cursor.execute("CREATE DATABASE StudentSystemDB;")
connection.commit()

print("veri tabanı oluturuldu : StudentSystemDB")


# 3) Bağlantıyı kapat
cursor.close()
connection.close()
