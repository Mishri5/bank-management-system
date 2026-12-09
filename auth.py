import db
import random 
import transaction

def insert_customer(name, password, account_no, pin, branch, balance):

    conn = db.get_connection()
    
    cursor = conn.cursor()
    
    cursor.execute("""
                    create table IF NOT EXISTS customer(
                        name varchar(50),
                        password VARCHAR(50),
                        account_no INT PRIMARY KEY,
                        pin INT,
                        branch VARCHAR(40),
                        balance INT
                    )
                   """)
    
    query = "insert into customer(name,password,account_no,pin,branch,balance) values(%s,%s,%s,%s,%s,%s)"

    values = (name,password,account_no,pin,branch,balance)

    cursor.execute(query,values)
    conn.commit()

    print("Customer details inserted successfully.")

    cursor.close()
    conn.close()

def get_user_detail():
    name = input("Enter Name: ")
    password = input("Create password: ")
    branch = input("Enter branch: ")

    return name,password,branch

def register():
    name,password,branch = get_user_detail()

    conn = db.get_connection()
    
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customer(
            name VARCHAR(50),
            password VARCHAR(50),
            account_no INT PRIMARY KEY,
            pin INT,
            branch VARCHAR(40),
            balance INT
        )
    """)
    conn.commit()

    account_no = random.randint(10000,99999)

    cursor.execute("select account_no from customer where account_no = %s", (account_no,))

    while cursor.fetchone():
        account_no = random.randint(10000, 99999)
    
        cursor.execute("select account_no from customer where account_no = %s", (account_no,))

    print("Account number: ",account_no)
    pin = int(input("Create PIN: "))
    balance = 0000
    
    insert_customer(name,password,account_no,pin,branch,balance)

    print("Account created successfully!")

    cursor.close()
    conn.close()


def login():
    
    acc_no = input("Enter Account number/id: ")
    password = input("Enter Password: ")

    if len(str(acc_no)) == 5:
        login_customer(acc_no,password)

    elif len(str(acc_no)) == 6:
        login_admin(acc_no,password)

    elif len(str(acc_no)) == 7:
        login_manager(acc_no,password)

    else:
        print("Invalid Account number or ID.")

    



def login_customer(acc_no,password):

    conn = db.get_connection()
    
    cursor = conn.cursor()

    cursor.execute("select * from customer where account_no = %s AND password = %s",(acc_no,password))

    result = cursor.fetchone()

    if result:
        print("login successful!")

        act = input("What you want to do?(debit/credit/passbook/tranfer/exit): ")
    
        if act.lower() == "debit":
            transaction.debit_amount() 
        
        elif act.lower() == "credit":
            transaction.credit_amount()
        
        elif act.lower() == "passbook":
            transaction.show_passbook()

        elif act.lower() == "transfer":
            transaction.transfer_amount()

        elif act.lower() == "exit":
            transaction.exit()
        
        else:
            print("Invalid choice.")

    else:
            print("Please check your detail")

    cursor.close()
    conn.close()



def login_admin(acc_no,password):

    conn = db.get_connection()
    
    cursor = conn.cursor()

    cursor.execute("select * from admin where id = %s AND password = %s",(acc_no,password))

    result = cursor.fetchone()

    if result:
        print("login successful")
    
        table_name = input("Enter what you want to see (customer/manager/transaction): ")

        if table_name == "customer":
            cursor.execute("select * from customer")

        elif table_name == "manager":
            cursor.execute("select * from manager")

        elif table_name == "transaction":
            cursor.execute("select * from transaction")

        else:
            print("Invalid table name.")
            cursor.close()
            conn.close()
            return

        for row in cursor.fetchall():
            print(row)

    else:
        print("Please check your detail")

    cursor.close()
    conn.close()



def login_manager(acc_no,password):

    conn = db.get_connection()
    
    cursor = conn.cursor()

    cursor.execute("select * from manager where id = %s AND password = %s",(acc_no,password))

    result = cursor.fetchone()

    if result:
        print("login successful")
    
        branch = input("Enter your branch: ")

        cursor.execute("select * from customer where branch = %s",(branch,))

        customers = cursor.fetchall()
        
        if customers:
            print("\n--- Customers in Your Branch ---")
            for row in customers:
                print(row)
        else:
            print("No customers found in this branch.")

    else:
        print("Please check your detail")

    cursor.close()
    conn.close()



