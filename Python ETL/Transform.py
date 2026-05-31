import pandas as pd

def transform(orders, customers, order_items, payments, reviews, products, sellers, geolocation, category):
    print("Starting Data Transformation") 

    #1. Convert timestamp columns to datetime in orders DataFrame
    datetime_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
    for col in datetime_cols:
        orders[col] = pd.to_datetime(orders[col])

    #2. Fill missing product categories and descriptions with defaults
    products["product_category_name"] = products["product_category_name"].fillna("unknown")

    #3. Clean up the geolocation data (remove duplilcated zip codes to speed up operations)
    geolocation = geolocation.drop_duplicates(subset= ["geolocation_zip_code_prefix"])

    print("Transformation complete!")
    return orders, customers, order_items, payments, reviews, products, sellers, geolocation, category