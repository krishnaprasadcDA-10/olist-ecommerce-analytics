import sqlalchemy as sa
import os
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH")
def load(orders, customers, order_items, payments, reviews, products, sellers, geolocation, category):
    print("Starting data loading...")

    #create a connection to the SQLite database
    #sqlite:///../ecommerce.db
    engine = sa.create_engine(f"sqlite:///{DB_PATH}")

    #write each DataFrame to a SQL table!
    #if_exists= 'replace' ensures that if the script runs again, it replaces the old tables
    orders.to_sql("orders", engine, if_exists= "replace", index= False)
    customers.to_sql("customers", engine, if_exists="replace", index=False)
    order_items.to_sql("order_items", engine, if_exists="replace", index=False)
    payments.to_sql("payments", engine, if_exists="replace", index=False)
    reviews.to_sql("reviews", engine, if_exists="replace", index=False)
    products.to_sql("products", engine, if_exists="replace", index=False)
    sellers.to_sql("sellers", engine, if_exists="replace", index=False)
    geolocation.to_sql("geolocation", engine, if_exists="replace", index=False)
    category.to_sql("category_translation", engine, if_exists="replace", index=False)

    print("Data loading complete!")
    print(f"Database created at: {DB_PATH}")
    
    
    