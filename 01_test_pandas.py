import pandas as pd

print("Olist project ready!")
print(pd.__version__)


customers=pd.read_csv("data/olist_customers_dataset.csv")
geolocation=pd.read_csv("data/olist_geolocation_dataset.csv")
order_items=pd.read_csv("data/olist_order_items_dataset.csv")
order_payments=pd.read_csv("data/olist_order_payments_dataset.csv")
order_reviews=pd.read_csv("data/olist_order_reviews_dataset.csv")
orders_df=pd.read_csv("data/olist_orders_dataset.csv")
products=pd.read_csv("data/olist_products_dataset.csv")
sellers=pd.read_csv("data/olist_sellers_dataset.csv")
product_category_name_translation=pd.read_csv("data/product_category_name_translation.csv")

# Checking the first five rows in customers
print(customers.head())
#shape of customers
print(customers.shape)
#information about cutomers
print(customers.info())
print(customers.isnull().sum())


# For each of your 9 DataFrames, find:
# 1. Number of rows and columns.
# 2. Column names.
# 3. Data types.
# 4. Missing values.

print("Geolocation Dataframe:")
print(geolocation.shape)
print(geolocation.columns)
print(geolocation.dtypes)
print(geolocation.isnull().sum())

print("Order Items Dataframe:")
print(order_items.shape)
print(order_items.columns)
print(order_items.dtypes)
print(order_items.isnull().sum())

print("Order Payments Dataframe:")
print(order_payments.shape)
print(order_payments.columns)
print(order_payments.dtypes)
print(order_payments.isnull().sum())


print("Order reviews dataframe:")
print(order_reviews.shape)
print(order_reviews.columns)
print(order_reviews.dtypes)
print(order_reviews.isnull().sum())

print("Orders Dataframe:")
print(orders_df.shape)
print(orders_df.columns)
print(orders_df.dtypes)
print(orders_df.isnull().sum())

print("Products Dataframe:")
print(products.shape)
print(products.columns)
print(products.dtypes)
print(products.isnull().sum())

print("Sellers Dataframe:")
print(sellers.shape)
print(sellers.columns)
print(sellers.dtypes)
print(sellers.isnull().sum())

print("Product Category Name Translation Dataframe:")
print(product_category_name_translation.shape)
print(product_category_name_translation.columns)
print(product_category_name_translation.dtypes)
print(product_category_name_translation.isnull().sum())


#Check whether any dataframe have duplicate rows
print("Checking for duplicate rows in each dataframe:")
print("Customers:", customers.duplicated().sum())
print("Geolocation:", geolocation.duplicated().sum())
print("Order Items:", order_items.duplicated().sum())
print("Order Payments:", order_payments.duplicated().sum())
print("Order Reviews:", order_reviews.duplicated().sum())
print("Orders:", orders_df.duplicated().sum())
print("Products:", products.duplicated().sum())
print("Sellers:", sellers.duplicated().sum())
print("Product Category Name Translation:", product_category_name_translation.duplicated().sum())







#Convert 5 columns in orders_df to datetime format
orders_df['order_purchase_timestamp'] = pd.to_datetime(orders_df['order_purchase_timestamp'])
orders_df['order_approved_at'] = pd.to_datetime(orders_df['order_approved_at'])
orders_df['order_delivered_carrier_date'] = pd.to_datetime(orders_df['order_delivered_carrier_date'])
orders_df['order_delivered_customer_date'] = pd.to_datetime(orders_df['order_delivered_customer_date'])
orders_df['order_estimated_delivery_date'] =pd.to_datetime(orders_df['order_estimated_delivery_date'])



print(orders_df['order_purchase_timestamp'].dtype)
print(orders_df['order_approved_at'].dtype)
print(orders_df['order_delivered_carrier_date'].dtype)
print(orders_df['order_delivered_customer_date'].dtype)
print(orders_df['order_estimated_delivery_date'].dtype)



orders_df['Delivery days'] = orders_df['order_delivered_customer_date'] - orders_df['order_purchase_timestamp']
print(orders_df)

orders_df['Delivery delay'] = orders_df['order_delivered_customer_date'] - orders_df['order_estimated_delivery_date']
print(orders_df)


#Fill the null with "Unknown" in product_category_name_transalation
products['product_category_name'] = products['product_category_name'].fillna('Unknown')


#Now we work with the duplicate values in geolocation dataset.using the groupby method
geo_clean=geolocation.groupby(['geolocation_zip_code_prefix']).agg({
    'geolocation_lat': 'mean',
    'geolocation_lng': 'mean'
}).reset_index()
print(geo_clean.head())


#checking the dtype in the orders
print(orders_df.dtypes)

#checking the whether null values exist in the products dataset (in that name is filled with unknown)
print(products['product_category_name'].isnull().sum())



print(geolocation.shape)


print(geo_clean.shape)

print("Checking for duplicate rows in geolocation dataframe after cleaning:")
print("Geolocation (cleaned):", geo_clean.duplicated().sum())


print("Check delivery days and delay days columns exist:")
print(orders_df.columns)



#saving the cleaned all files to csv files
customers.to_csv("data/cleaned/customers.csv", index=False)
geo_clean.to_csv("data/cleaned/geolocation.csv", index=False)
order_items.to_csv("data/cleaned/order_items.csv", index=False)
order_payments.to_csv("data/cleaned/order_payments.csv", index=False)
order_reviews.to_csv("data/cleaned/order_reviews.csv", index=False)
orders_df.to_csv("data/cleaned/orders.csv", index=False)
products.to_csv("data/cleaned/products.csv", index=False)
sellers.to_csv("data/cleaned/sellers.csv", index=False)
product_category_name_translation.to_csv("data/cleaned/product_category_name_translation.csv", index=False)