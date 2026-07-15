from database import conn

class Customer:
    def __init__(self):
        pass
    @staticmethod

    def create_table():
        cur=conn.cursor()
        cur.execute(
            """create table if not exists customers
            (id serial primary key,
            name varchar(100) not null,
            contact varchar(15) not null
            )"""
        )
        conn.commit()
        cur.close()
    @staticmethod

    def insert_customer(name,contact):
        cur=conn.cursor()
        cur.execute(
            """insert into customers(name,contact) values
            (%s,%s)
            """,  
            (name,contact),   
        )
        conn.commit()
        cur.close()


    @staticmethod
    def update_customer(customer_id,name=None,contact=None):
        cur=conn.cursor()
        cur.execute("SELECT*FROM customers where id=%s",(customer_id,))
        customer=cur.fetchone()
        if not customer:
            print(">>>> Customer Not Found!")
            cur.close()
            return
        update_fields=[]
        if name:
            update_fields.append(f"name='{name}'")
        if contact:
            update_fields.append(f"contact='{contact}'")
        update_query = f"update customers set {','.join(update_fields)} where id= %s"
        cur.execute(update_query,(customer_id,))
        
        conn.commit()
        cur.close()

    @staticmethod
    def delete_customer(customer_id):
        cur=conn.cursor()
        cur.execute("DELETE FROM customers WHERE id=%s",(customer_id,))
        conn.commit()
        cur.close()

    @staticmethod
    def get_all_customers():
        cur=conn.cursor()
        cur.execute("SELECT * FROM customers")
        customers=cur.fetchall()
        cur.close()
        return customers

    @staticmethod
    def customer_menu():
        c=Customer()
        while True:
           print("1. CREATE TABLE")
           print("2. INSERT CUSTOMER")
           print("3. UPDATE CUSTOMER")
           print("4. DELETE CUSTOMER")
           print("5. VIEW CUSTOMERS")
           print("0. EXIT")
           choice=input("Enter Choice: ")
           if choice=="1":
               c.create_table()
               print("<<<<<<<< Customer Table Created !")
           elif choice=="2":
               name=input("Enter Name: ")
               contact=input("Enter Contact: ")
               c.insert_customer(name,contact)
               print("<<<<<<<< Customer Inserted !")
           elif choice=="3":
                customer_id=input("Enter Customer ID: ")
                name=input("Enter Name (leave blank to skip): ")
                contact=input("Enter Contact (leave blank to skip): ")
                c.update_customer(customer_id,name if name else None,contact if contact else None)
                print("<<<<<<<< Customer Updated !")
           elif choice=="4":
                customer_id=input("Enter Customer ID: ")
                c.delete_customer(customer_id)
                print("<<<<<<<< Customer Deleted !")
           elif choice=="5":
                customers=c.get_all_customers()
                for customer in customers:
                    print(customer)
                print("<<<<<<<< Customers Fetched !")
           elif choice=="0":
               print("<<<<<< Exiting Customer Menu !")
               break
           else:
               print("Invalid Choice . Please Try Again !")

#Customer().customer_menu()