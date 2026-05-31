import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = os.getenv("DATA_PATH")

def extract():
    print("Starting data extraction...")

    orders = pd.read_csv(DATA_PATH + "olist_orders_dataset.csv")
    customers = pd.read_csv(DATA_PATH + "olist_customers_dataset.csv")
    order_items = pd.read_csv(DATA_PATH + "olist_order_items_dataset.csv")
    payments = pd.read_csv(DATA_PATH + "olist_order_payments_dataset.csv")
    reviews = pd.read_csv(DATA_PATH + "olist_order_reviews_dataset.csv")
    products = pd.read_csv(DATA_PATH + "olist_products_dataset.csv")
    sellers = pd.read_csv(DATA_PATH + "olist_sellers_dataset.csv")
    geolocation = pd.read_csv(DATA_PATH + "olist_geolocation_dataset.csv")
    category = pd.read_csv(DATA_PATH + "product_category_name_translation.csv") 


    print("Extraction complete!")
    print(f"Orders loaded: {len(orders)} rows")
    return orders, customers, order_items, payments, reviews, products, sellers, geolocation, category