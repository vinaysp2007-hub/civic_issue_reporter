from database import get_db

conn = get_db()

conn.execute("""
INSERT INTO users(name,email,password,role)
VALUES(%s,%s,%s,%s)
""",
(
    "Administrator",
    "admin@gmail.com",
    "admin123",
    "admin"
))

conn.commit()
conn.close()

print("Admin Created Successfully")