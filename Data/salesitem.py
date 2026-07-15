from database import conn
class SaleItems:

    @staticmethod
    def create_table():
        cur=conn.cursor()
        cur.execute(
            """create table if not exists sale_items
            (id serial primary key,
            sale_id integer not null,
            product_id integer not null,
            quantity integer not null,
            price decimal(10,2) not null,
            constraint fk_sale foreign key(sale_id) references sales(id),
            constraint fk_product foreign key(product_id) references products(id)
            on delete cascade
            )"""
        )
        conn.commit()
        cur.close()