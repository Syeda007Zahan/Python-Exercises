# Exercise 5.7 - Product Identifier List
# AI usage: ChatGPT helped me understand and structure the code.

# Create a list containing the product identifiers from the exercise
products = [
    "PHILIPS_Boiler_HD4646_2020_09_21_C_1",
    "KENWOOD_KitchenMachine_KVL8300S_2015_09_22_C_3",
    "BOSCH_Blender_MMB65G5M_2016_05_07_C_3",
    "WHIRLPOOL_Microwave_MCP345WH_2019_01_15_C_1",
    "ROSENLEW_Freezer_RPP2330_2017_01_29_C_2",
    "ELECTROLUX_Fridge_ERF4114AOW_2017_11_07_C_2"
]

# Create a list of category names
# Category numbers: 1 = Small electronics, 2 = Appliances, 3 = Blenders
categories = ["Other", "Small electronics", "Appliances", "Blenders"]

# Go through each product in the list
for product in products:

    # Split the product identifier into separate parts
    parts = product.split("_")

    # Store the product information in variables
    brand = parts[0]
    product_name = parts[1]
    model = parts[2]
    year = parts[3]
    month = parts[4]
    day = parts[5]
    category_number = int(parts[7])

    # Get the category name using the category number
    category = categories[category_number]

    # Print the product details in the required format
    print(f"Brand: {brand}")
    print(f"Name: {product_name} ({model})")
    print(f"Category: {category}")
    print(f"Addition date: {day}.{month}.{year}")

    # Print an empty line after each product
    print()
    year = parts[3]
    month = parts[4]
    day = parts[5]
    category_number = int(parts[7])

    category = categories[category_number]

    print(f"Brand: {brand}")
    print(f"Name: {product_name} ({model})")
    print(f"Category: {category}")
    print(f"Addition date: {day}.{month}.{year}")
    print()