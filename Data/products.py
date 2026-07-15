from database import conn

class Products:
    def __init__(self):
        pass
    @staticmethod

    def create_table():
        cur=conn.cursor()
        cur.execute(
            """create table if not exists products
            (id serial primary key,
            name varchar(100) not null,
            description text not null,
            price decimal(10,2) not null,
            quantity integer not null
            )"""
        )
        conn.commit()
        cur.close()
    @staticmethod

    def insert_product(name,description,price,quantity):
        cur=conn.cursor()
        cur.execute(
            """insert into products(name,description,price,quantity) values
            (%s,%s,%s,%s)
            """,  
            (name,description,price,quantity),   
        )
        conn.commit()
        cur.close()


    @staticmethod
    def update_product(product_id,name=None,description=None,price=None,quantity=None):
        cur=conn.cursor()
        cur.execute("SELECT*FROM products where id=%s",(product_id,))
        product=cur.fetchone()
        if not product:
            print(">>>> Product Not Found!")
            cur.close()
            return
        update_fields=[]
        if name:
            update_fields.append(f"name='{name}'")
        if description:
            update_fields.append(f"description='{description}'")
        if price is not None:
            update_fields.append(f"price={price}")
        if quantity is not None:
            update_fields.append(f"quantity={quantity}")
        update_query = f"update products set {','.join(update_fields)} where id= %s"
        cur.execute(update_query,(product_id,))
        print(">>>>>>> Product Updated Successfully!")
        conn.commit()
        cur.close()

    @staticmethod
    def delete_product(product_id):
        cur=conn.cursor()
        cur.execute("DELETE FROM products WHERE id=%s",(product_id,))
        print(">>>>>>> Product Deleted Successfully!")
        conn.commit()
        cur.close()

    @staticmethod
    def view_products():
        cur=conn.cursor()
        cur.execute("SELECT * FROM products")
        products=cur.fetchall()
        cur.close()
        return products
    
    @staticmethod
    def view_products_id(product_id):
        cur=conn.cursor()
        cur.execute("SELECT * FROM products WHERE id=%s", (product_id,))
        product=cur.fetchone()
        cur.close()
        return product

    @staticmethod
    def product_menu():
        p=Products()
        while True:
           print("1. CREATE TABLE")
           print("2. INSERT PRODUCT")
           print("3. UPDATE PRODUCT")
           print("4. DELETE PRODUCT")
           print("5. VIEW PRODUCTS")
           print("6. VIEW PRODUCT BY ID")
           print("0. EXIT")
           choice=input("Enter Choice: ")
           if choice=="1":
               p.create_table()
               print("<<<<<<<< Product Table Created !")
           elif choice=="2":
               name=input("Enter Name: ")
               description=input("Enter Description: ")
               price=input("Enter Price: ")
               quantity=input("Enter Quantity: ")
               p.insert_product(name,description,price,quantity)
               print("<<<<<<<< Product Inserted !")
           elif choice=="3":
                product_id=input("Enter Product ID: ")
                name=input("Enter Name (leave blank to skip): ")
                description=input("Enter Description (leave blank to skip): ")
                price=input("Enter Price (leave blank to skip): ")
                quantity=input("Enter Quantity (leave blank to skip): ")
                p.update_product(product_id,name if name else None,description if description else None,price if price else None,quantity if quantity else None)
                print("<<<<<<<< Product Updated !")
           elif choice=="4":
                product_id=input("Enter Product ID: ")
                p.delete_product(product_id)
                print("<<<<<<<< Product Deleted !")
           elif choice=="5":
                products=p.view_products()
                for product in products:
                    print(product)
                print("<<<<<<<< Products Fetched !")
           elif choice=="6":
                product_id=input("Enter Product ID: ")
                product=p.view_products_id(product_id)
                if product:
                    print(product)
                else:
                    print("Product not found!")
           elif choice=="0":
               print("<<<<<< Exiting Product Menu !")
               break
           else:
               print("Invalid Choice . Please Try Again !")

#Products().product_menu()