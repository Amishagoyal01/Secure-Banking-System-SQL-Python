import pymysql
import hashlib

#---------------------------------------------------DATABASE CONNECTION-------------------------------------------------
db=pymysql.connect(
    host="localhost",
    user="root",
    password="password",
     port=3306,
     database="Bank_Management_System")

print(db)
cursor=db.cursor()
# cursor.execute("create database Bank_Management_System")
cursor.execute("use Bank_Management_System ")

# #------------------------------------------------------TABLE CREATION----------------------------------------------------
# cursor.execute("create table if not exists users(username varchar(50) primary key , password varchar(255))")
cursor.execute("create table if not exists accounts(accountno int primary key auto_increment,username varchar(50),pin varchar(255),balance decimal(15,2),foreign key (username) references users(username))")
cursor.execute("""CREATE TABLE IF NOT EXISTS transactions ( txn_id INT PRIMARY KEY AUTO_INCREMENT, accountno INT, txn_type VARCHAR(10), amount DECIMAL(15,2),  txn_time DATETIME DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY (accountno) REFERENCES accounts(accountno))""")
db.commit()

#------------------------------------------------------UTILITY FUNCTIONS-----------------------------------------------------
def hash_value(value):
    return hashlib.sha256(value.encode()).hexdigest()

def get_numeric_input(msg,is_float=False):
    while True:
        value=input(msg).strip()
        try:
            return float(value) if is_float else int(value)
        except:
            print("Please enter a valid number")

#-----------------------------------------------------SIGNUP-------------------------------------------------------------
def signup():
    print("-------------SIGNUP------------------")
    username = input("Enter username: ").strip()
    password = input("Create password: ").strip()

    try:
        cursor.execute(
            "INSERT INTO users(username,password) VALUES(%s,%s)",
            (username, hash_value(password))
        )
        db.commit()
        print("Signup successful! Please login")
    except:
        print("Username already exists.")



#-------------------------------------------------------LOGIN--------------------------------------------------------------
def login():
    print("-------------LOGIN-------------------")
    username=input("Enter username:").strip()
    password=input("Enter password:").strip()
    cursor.execute("select * from users where username=%s and password=%s",(username,hash_value(password)))
    if cursor.fetchone():
        print("Login Successful")
        account_menu(username)
    else:
        print("Wrong username or password.")

#--------------------------------------------------ACCOUNT MENU----------------------------------------------------------------
def account_menu(username):
    while True:
        print("------------------------ACCOUNT MENU-------------------------")
        print("1. Open account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Balance Enquiry")
        print("5. Transaction History")
        print("6. Logout")

        ch=input("Enter the choice:").strip()

        if ch=="1":
            open_account(username)
        elif ch=="2":
            deposit(username)
        elif ch=="3":
            withdraw(username)
        elif ch=="4":
            balance(username)
        elif ch=="5":
            transaction_history(username)
        elif ch=="6":
            print("Logged out")
            break
        else:
            print("Invalid choice.")

#-------------------------------------------OPEN ACCOUNT---------------------------------
def open_account(username):
    cursor.execute("select * from accounts where username=%s",(username,))
    if cursor.fetchone():
        print("Account already exists.")
        return
    
    PIN=input("Set a 4 digit PIN:").strip()

    cursor.execute("insert into accounts (username,PIN,balance)values(%s,%s,%s)",(username,hash_value(PIN),0.00))
    db.commit()

    cursor.execute("select accountno from accounts where username=%s",(username,))
    acc=cursor.fetchone()[0]
    print("Account opened successfully")
    print("Your account number:",acc)

#----------------------------------------------DEPOSIT---------------------------------------
def deposit(username):
    acc=get_numeric_input("Enter account number:")
    PIN=input("Enter PIN:").strip()
    amt=get_numeric_input("enter amount:",is_float=True)

    if amt<=0:
        print("Amount must be greater than zero!")
        return
    
    cursor.execute("select balance from accounts where accountno=%s and username=%s and PIN=%s",(acc,username,hash_value(PIN)))
    data=cursor.fetchone()
    if not data:
        print("Invalid account or PIN.")
        return
    
    cursor.execute("insert into transactions (accountno,txn_type,amount)values(%s,%s,%s)",(acc,"DEPOSIT",amt))
    cursor.execute("update accounts set balance = balance+%s where accountno=%s",(amt,acc))
    db.commit()
    print("Deposit successful and transaction recorded")

#---------------------------------------------------------WITHDRAW----------------------------------------------
def withdraw(username):
    acc=get_numeric_input("Enter account number:")
    PIN=input("Enter PIN:").strip()
    amt=get_numeric_input("enter amount:",is_float=True)
    if amt<=0:
        print("Amount must be greater than zero.")
        return
    
    cursor.execute("select balance from accounts where accountno=%s and username=%s and PIN=%s",(acc,username,hash_value(PIN)))
    data=cursor.fetchone()

    if not data:
        print("Invalid account or PIN.")
        return
    if amt>data[0]:
        print("Insufficient Balance")
        return
    
    cursor.execute("insert into transactions (accountno,txn_type,amount)values(%s,%s,%s)",(acc,"WITHDRAW",amt))
    cursor.execute("update accounts set balance=balance-%s where accountno=%s",(amt,acc))
    db.commit()
    print("Withdraw successfull and transaction recorded.")

#--------------------------------------------BALANCE-----------------------------------
def balance(username):
    acc=get_numeric_input("Enter acc no:")
    PIN=input("Enter PIN:").strip()
    cursor.execute("select balance from accounts where accountno=%s and username=%s and PIN=%s",(acc,username,hash_value(PIN)))
    data=cursor.fetchone()
    if data:
        print("Current balance: RS",data[0])
    else:
        print("Invalid account or PIN")

#---------------------------------------TRANSACTION HISTORY(SECURE)----------------------------------
def transaction_history(username):
    acc=get_numeric_input("Enter acc no:")
    PIN=input("Enter PIN:").strip()
    cursor.execute("select accountno from accounts where accountno=%s and username=%s and PIN=%s",(acc,username,hash_value(PIN)))

    if not cursor.fetchone():
        print("Invalid account or PIN")
        return
    cursor.execute("select txn_type,amount,txn_time from transactions where accountno=%s",(acc,))
    rows=cursor.fetchall()
    if not rows:
        print("No transaction found")
        return
    
    print("------------------TRANSACTION HISTORY-------------------")
    for r in rows:
        print(r[2],"|",r[0],"|Rs",r[1])

#--------------------------------------------MAIN FUNCTION---------------------------------------
while True:
    print("-------------------------------BANK MANAGEMENT SYSTEM---------------------------------")
    print("1. SIGNUP")
    print("2. LOGIN")
    print("3.EXIT")

    choice=input("Enter choice:")
    if choice=="1":
        signup()
    elif choice=="2":
        login()
    elif choice=="3":
        print("Thanks for using the system")
        break
    else:
        print("Invalid choice")






   








