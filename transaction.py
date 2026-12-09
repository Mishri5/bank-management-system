import db
import csv

def debit_amount():

    conn = db.get_connection()
    
    cursor = conn.cursor()

    credit = 0

    acc_no = int(input("Enter your Account number:"))
    pin = int(input("Enter PIN:"))

    cursor.execute("select * from customer where account_no = %s AND pin = %s",(acc_no,pin))

    result = cursor.fetchone()

    if result:

        debit = int(input("Enter amount: "))
        
        cursor.execute("select balance from customer where account_no = %s",(acc_no,))
        balance = cursor.fetchone()
        balance = balance[0]

        if debit <= 0:
            print("Please enter a valid amount.")

        elif debit > balance:
            print("Insufficient Balance!")

        else:
            total_amount = balance - debit

            insert_transaction(acc_no,debit,credit,total_amount)

            cursor.execute("update customer set balance = %s where account_no = %s",(total_amount,acc_no))
            conn.commit()

            print("Withdrawal successful!")
            print("Current Balance:", total_amount)

    else:
        print("Please check your detail")

    cursor.close()
    conn.close()



def credit_amount():

    conn = db.get_connection()
    
    cursor = conn.cursor()

    debit = 0

    acc_no = int(input("Enter your Account number:"))
    pin = int(input("Enter PIN:"))

    cursor.execute("select * from customer where account_no = %s AND pin = %s",(acc_no,pin))

    result = cursor.fetchone()

    if result:

        credit = int(input("Enter amount: "))

        cursor.execute("select balance from customer where account_no = %s",(acc_no,))
        balance = cursor.fetchone()
        balance = balance[0]

        if credit <= 0:
            print("Please enter a valid amount.")

        else:
            total_amount = balance + credit
        
            insert_transaction(acc_no,debit,credit,total_amount)

            cursor.execute("update customer set balance = %s where account_no = %s",(total_amount,acc_no))
            conn.commit()

            print("Deposit successful!")
            print("Current Balance:", total_amount)

    else:
        print("Please check your detail")

    
    cursor.close()
    conn.close()



def create_transaction_table():

    conn = db.get_connection()
    cursor = conn.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS transaction (
        account_no INT,
        debit INT,
        credit INT,
        total_amount INT
    )
    """

    cursor.execute(query)

    conn.commit()
    cursor.close()
    conn.close()




def transfer_amount():

    create_transaction_table()

    conn = db.get_connection()
    cursor = conn.cursor()

    sender_acc = int(input("Enter your account number: "))
    sender_pin = int(input("Enter your PIN: "))

    cursor.execute(
        "SELECT balance FROM customer WHERE account_no=%s AND pin=%s",
        (sender_acc, sender_pin)
    )

    sender = cursor.fetchone()
    sender = sender[0]

    if sender is None:
        print("Invalid account number or PIN")

    else:
        receiver_acc = int(input("Enter receiver account number: "))

        if sender_acc == receiver_acc:
            print("You cannot transfer money to your own account")

        else:
            cursor.execute(
                "SELECT balance FROM customer WHERE account_no=%s",
                (receiver_acc,)
            )

            receiver = cursor.fetchone()
            receiver = receiver[0]

            if receiver is None:
                print("Receiver account not found")

            else:
                amount = int(input("Enter transfer amount: "))

                if amount <= 0:
                    print("Enter a valid amount")

                elif sender < amount:
                    print("Insufficient balance")

                else:
                    sender_balance = sender - amount
                    receiver_balance = receiver + amount

                    try:
                        cursor.execute(
                            "UPDATE customer SET balance=%s WHERE account_no=%s",
                            (sender_balance, sender_acc)
                        )

                        cursor.execute(
                            "UPDATE customer SET balance=%s WHERE account_no=%s",
                            (receiver_balance, receiver_acc)
                        )


                        cursor.execute(
                            "INSERT INTO `transaction` VALUES(%s,%s,%s,%s)",
                            (sender_acc, amount, 0, sender_balance)
                        )

                        
                        cursor.execute(
                            "INSERT INTO `transaction` VALUES(%s,%s,%s,%s)",
                            (receiver_acc, 0, amount, receiver_balance)
                        )

                        conn.commit()

                        print("Money transferred successfully!")
                        print("Remaining balance:", sender_balance)

                    except Exception as e:
                        conn.rollback()
                        print("Transfer failed:", e)

    cursor.close()
    conn.close()




def show_passbook():

    conn = db.get_connection()
    
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transaction(
            account_no INT,
            debit INT,
            credit INT,
            total_amount INT
        )
    """)
    conn.commit()

    acc_no = int(input("Enter your Account number:"))
    pin = int(input("Enter PIN:"))

    cursor.execute("select * from customer where account_no = %s AND pin = %s",(acc_no,pin))

    result = cursor.fetchone()

    if result:
        
        cursor.execute("select * from transaction where account_no = %s",(acc_no,))

        transactions = cursor.fetchall()
        
        if transactions:
            print("\n--- Passbook ---")
            print("Account No | Debit | Credit | Total Balance")
        
            for row in transactions:
                print(row)

        else:
            print("No transactions found.")
        
        with open("passbook.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Acc_no", "Debit", "Credit", "Total_amount"])
            writer.writerows(transactions)
        
        print("Passbook saved successfully in passbook.csv")

    else:
        print("Please check your detail")

    cursor.close()
    conn.close()


    
def exit():
    print("Thank you!")



def insert_transaction(acc_no,debit,credit,total_amount):

    conn = db.get_connection()
    
    cursor = conn.cursor()
    
    cursor.execute("""
                    create table IF NOT EXISTS transaction(
                        account_no int,
                        debit int,
                        credit int,
                        total_amount int
                    )
                   """)
    
    query = "insert into transaction(account_no,debit,credit,total_amount) values(%s,%s,%s,%s)"
    values = (acc_no,debit,credit,total_amount)

    cursor.execute(query,values)
    conn.commit()

    print("Transaction Completed Successfully")

    cursor.close()
    conn.close()
