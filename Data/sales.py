from database import conn

class Sales:
    def __init__(self):
        pass
    @staticmethod

    def create_table():
        cur=conn.cursor()
        cur.execute(
            """create table if not exists sales
            (id serial primary key,
            customer_id  integer not null,
            date date not null,
            total_amount decimal(10,2) not null,
            constraint fk_customer foreign key(customer_id) references customers(id)
            on delete cascade
            )"""
        )
        conn.commit()
        cur.close()
    @staticmethod

    def insert_sale(customer_id,date,total_amount):
        cur=conn.cursor()
        cur.execute(
            """insert into sales(customer_id,date,total_amount) values
            (%s,%s,%s)
            """,  
            (customer_id,date,total_amount),   
        )
        conn.commit()
        cur.close()


    @staticmethod
    def update_sales(sale_id,customer_id=None,date=None,total_amount=None):
        cur=conn.cursor()
        cur.execute("SELECT*FROM sales where sale_id=%s",(sale_id,))
        sale=cur.fetchone()
        if not sale:
            print(">>>> Sale Not Found!")
            cur.close()
            return
        update_fields=[]
        if customer_id:
            update_fields.append(f"customer_id={customer_id}")
        if date:
            update_fields.append(f"date='{date}'")
        if total_amount is not None:
            update_fields.append(f"total_amount={total_amount}")
        update_query = f"update sales set {','.join(update_fields)} where id= %s"
        cur.execute(update_query,(sale_id,))
        print(">>>>>>> Sale Updated Successfully!")
        conn.commit()
        cur.close()

    @staticmethod
    def delete_product(sale_id):
        cur=conn.cursor()
        cur.execute("DELETE FROM sales WHERE id=%s",(sale_id,))
        print(">>>>>>> Sale Deleted Successfully!")
        conn.commit()
        cur.close()

    @staticmethod
    def view_sales():
        cur=conn.cursor()
        cur.execute("SELECT * FROM sales")
        sales=cur.fetchall()
        cur.close()
        return sales
    
    @staticmethod
    def view_sale_id(sale_id):
        cur=conn.cursor()
        cur.execute("SELECT * FROM sales WHERE id=%s", (sale_id,))
        sale=cur.fetchone()
        cur.close()
        return sale
    

    # Analytical Queries
    @staticmethod
    def total_sale_by_date(start_date,end_date):
        cur=conn.cursor()
        cur.execute("Select sum(total_amount) from sales where date between %s and %s",(start_date,end_date))
        total_sales=cur.fetchone()
        cur.close()
        return total_sales
    @staticmethod
    def get_top_selling_products():
        cur=conn.cursor()
        cur.execute(
            """Select product_id,sum(quantity) as total_quantity 
            from sale_items 
            group by product_id
            order by total_quantity desc
            limit 5"""
        )
        total_products=cur.fetchall()
        cur.close()
        return total_products
    
    @staticmethod
    def get_sales_by_customer(customer_id):
        cur=conn.cursor()
        cur.execute("Select * from sales where customer_id = %s",(customer_id,))
        sales=cur.fetchall()
        cur.close()
        return sales




    def generate_bill(sale_id): 
        cur=conn.cursor()
        cur.execute("SELECT * FROM sales WHERE id=%s",(sale_id,))
        sale_items=cur.fetchall()
        total_amount=0
        for item in sale_items:
            total_amount+=item[4]*item[3]
        cur.close()
        return total_amount

    @staticmethod
    def sales_menu():
        s=Sales()
        while True:
           print("1. CREATE TABLE")
           print("2. INSERT SALE")
           print("3. UPDATE SALE")
           print("4. DELETE SALE")
           print("5. VIEW SALES")
           print("6. VIEW SALE BY ID")
           print("7. GENERATE BILL")
           print("8. TOTAL SALE BY DATE")
           print("9. TOP 5 SELLING PRODUCTS")
           print("10. SALES BY CUSTOMER")
           print("0. EXIT")
           choice=input("Enter Choice: ")
           if choice=="1":
               Sales().create_table()
               print("<<<<<<<< Sales Table Created !")
           elif choice=="2":
               customer_id=input("Enter customer_id: ")
               date =input("Enter Sales Date: ")
               total_amount=input("Enter Sale Amount: ")
               Sales().insert_sale(customer_id,date,total_amount)
               print("<<<<<<<< Sale Inserted !")
           elif choice=="3":
                 
                customer_id=input("Enter customer_id: ")
                date =input("Enter Sales Date: ")
                total_amount=input("Enter Sale Amount: ")
                Sales().update_sale(customer_id,date,total_amount)
                print("<<<<<<<< Sale Updated !")
           elif choice=="4":
                sale_id=input("Enter Sale ID: ")
                Sales().delete_sale(sale_id)
                print("<<<<<<<< Sale Deleted !")
           elif choice=="5":
                sales=Sales().view_sales()
                for sale in sales:
                    print(sale)
                print("<<<<<<<< Sales Fetched !")
           elif choice=="6":
                sale_id=input("Enter Sale ID: ")
                sale=Sales().view_sale_by_id(sale_id)
                if sale:
                    print(sale)
                else:
                    print("Sale not found!")
           elif choice=="7":
                sale_id=input("enter sale_id: ")
                bill=Sales().generate_bill(sale_id)
                print(f"Total Bill Amount: {bill}")
           elif choice=="8":
                start_date=input("Enter start date")
                end_date=input("Enter end date")
                sales=Sales().total_sale_by_date(start_date,end_date)
                print(f"Total Sales from {start_date} to {end_date}: {sales[0]}")

           elif choice=="9":
               products=Sales().get_top_selling_products()
               print(products)
               print("<<<<<<< Products Fetched ! ")
           elif choice=="10":
               customer_id=input("Enter Customer ID: ")
               sales=Sales().get_sales_by_customer(customer_id)
               print(sales)
               print("<<<<<<< Sales Fetched ! ")
           elif choice=="0":
               print("<<<<<< Exiting Product Menu !")
               break
           else:
               print("Invalid Choice . Please Try Again !")

#Sales().sales_menu()