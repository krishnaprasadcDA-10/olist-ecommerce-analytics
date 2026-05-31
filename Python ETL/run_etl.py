from Extract import extract
from Transform import transform
from Load import load

def run_etl():
    print("==ETL Pipeline Started ===")

    #step 1 : Extract
    orders, customers, order_items, payments, reviews, products, sellers, geolocation, category = extract()


    # Step 2: Transform
    orders, customers, order_items, payments, reviews, products, sellers, geolocation, category = transform(
        orders, customers, order_items, payments, reviews, products, sellers, geolocation, category
    )


    # Step 3: Load
    load(orders, customers, order_items, payments, reviews, products, sellers, geolocation, category)


    print("=== ETL Pipeline Complete ===")


if __name__ == "__main__":
    run_etl()







        
        