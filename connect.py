import db

conn = db.get_connection()

cursor = conn.cursor()

print(type(cursor))

cursor.execute(
    "insert into student values(%s,%s)",(7,"xyz")
)

print(type(cursor.execute))
conn.commit()

cursor.execute("select * from student")

for row in cursor.fetchall():
    print(row)

print("Inserted successfully")

cursor.execute(
    "update student set name = %s where stu_id=%s",
    ("jkl",3)
)
conn.commit()

cursor.execute("select * from student")

for row in cursor.fetchall():
    print(row)

print("update successfully")

cursor.execute(
    "delete from student where stu_id=%s",(7,)
)

cursor.execute("select * from student")

for row in cursor.fetchall():
    print(row)

print("delete successfully")

conn.commit()

cursor.close()
conn.close()