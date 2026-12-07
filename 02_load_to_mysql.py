import pandas as pd
from sqlalchemy import create_engine, text, URL
from getpass import getpass
from pathlib import Path

username = "olist_user"
password = getpass("Enter MySQL password: ")

connection_url = URL.create(
    "mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    database="olist_analytics"
)

engine = create_engine(connection_url)

with engine.connect() as connection:
    result = connection.execute(text("SELECT 1"))
    print("MySQL connection successful!")



#connection of customers dataset to sql
customers=  pd.read_csv("data/cleaned/customers.csv")
customers.to_sql("customers", con=engine, if_exists="replace", index=False)

geolocation=  pd.read_csv("data/cleaned/geolocation.csv")
geolocation.to_sql("geolocation", con=engine, if_exists="replace", index=False)

order_items=  pd.read_csv("data/cleaned/order_items.csv")
order_items.to_sql("order_items", con=engine, if_exists="replace", index=False)

order_payments=  pd.read_csv("data/cleaned/order_payments.csv")
order_payments.to_sql("order_payments", con=engine, if_exists="replace",index=False)

order_reviews=  pd.read_csv("data/cleaned/order_reviews.csv")
print("Order reviews rows:", len(order_reviews))
order_reviews.to_sql("order_reviews", con=engine, if_exists="replace", index=False)

orders_df=  pd.read_csv("data/cleaned/orders.csv")
orders_df.to_sql("orders", con=engine, if_exists="replace", index=False)

products=  pd.read_csv("data/cleaned/products.csv")
products.to_sql("products", con=engine, if_exists="replace", index=False)

sellers=  pd.read_csv("data/cleaned/sellers.csv")
sellers.to_sql("sellers", con=engine, if_exists="replace", index=False)

product_category_name_translation=  pd.read_csv("data/cleaned/product_category_name_translation.csv")
product_category_name_translation.to_sql("product_category_name_translation", con=engine, if_exists="replace", index=False) 

