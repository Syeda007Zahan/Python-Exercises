# Exercise 7.7 - Most Common Product Category IDs
# AI usage: ChatGPT helped me understand and structure the code.

import json
import urllib.request

# Download the product data from the URL in the PDF
url = "https://jsonfakery.com/products"

# Create a request with a User-Agent header
req = urllib.request.Request(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

# Read and decode the JSON response
raw_data = urllib.request.urlopen(req).read().decode("UTF-8")
products = json.loads(raw_data)

# Create a dictionary to count category IDs
category_counts = {}

# Count occurrences of each product category ID
for product in products:
    category_id = product["product_category_id"]

    if category_id in category_counts:
        category_counts[category_id] += 1
    else:
        category_counts[category_id] = 1

# Sort the category IDs by their occurrence count
sorted_categories = sorted(
    category_counts.items(),
    key=lambda item: item[1],
    reverse=True
)

# Print the top 5 most common category IDs
print("Top 5 most common product category IDs:")

for category_id, count in sorted_categories[:5]:
    print(f"Category ID: {category_id}, Occurrences: {count}")

# Print the total number of products
print(f"Total products in the data: {len(products)}")