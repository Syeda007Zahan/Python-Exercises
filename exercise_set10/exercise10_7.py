
# Exercise 10.7: Data Management (CRUD)
# Project: Product Management System
#
# Description:
# This program manages products using CRUD operations:
# Create, Read, Update, and Delete.
# Product information is stored in a text file called products.txt.
#
# AI Usage:
# ChatGPT was used as a learning assistant to help understand
# Python functions, CRUD operations, file handling, and code comments.
# The code was reviewed and adapted by the student for the assignment.


# --------------------------------------------------
# READ: Read products from the text file.
# This function opens products.txt and reads product data.
# Each product contains a name, category, and price.
# The data is stored in a list of dictionaries.
# --------------------------------------------------
def read_products():
    products = []

    # Open the text file in read mode.
    file = open("products.txt", "r", encoding="utf-8")

    # Read each line from the file.
    for line in file:

        # Remove extra spaces and split the data using commas.
        data = line.strip().split(",")

        # Create a dictionary for the product.
        product = {
            "name": data[0],
            "category": data[1],
            "price": float(data[2])
        }

        # Add the product dictionary to the list.
        products.append(product)

    # Close the file after reading.
    file.close()

    # Return the list of products.
    return products


# --------------------------------------------------
# SAVE: Save products to the text file.
# This function writes all products to products.txt.
# It is called when the user exits the program.
# --------------------------------------------------
def save_products(products):

    # Open the text file in write mode.
    # Write mode replaces the old file contents.
    file = open("products.txt", "w", encoding="utf-8")

    # Loop through all products in the list.
    for product in products:

        # Write product information to the file.
        # Each product is stored on a separate line.
        file.write(
            product["name"] + "," +
            product["category"] + "," +
            str(product["price"]) + "\n"
        )

    # Close the file after saving.
    file.close()


# --------------------------------------------------
# READ: Display all products.
# This function prints the products with their numbers,
# names, categories, and prices.
# --------------------------------------------------
def show_products(products):

    # Enumerate gives each product a number starting from 1.
    for i, product in enumerate(products, start=1):

        # Print the product information.
        print(
            str(i) + ". " +
            product["name"] + " | " +
            product["category"] + " | €" +
            str(product["price"])
        )


# --------------------------------------------------
# MAIN PROGRAM
# Read the products from the text file when the program starts.
# --------------------------------------------------
products = read_products()


# --------------------------------------------------
# MENU SYSTEM
# The while loop keeps the program running until the user exits.
# --------------------------------------------------
while True:

    # Display the product management menu.
    print("\nPRODUCT MANAGEMENT")
    print("1. Show products")
    print("2. Modify a product")
    print("3. Add a product")
    print("4. Delete a product")
    print("5. Exit")

    # Ask the user to select an option.
    choice = input("Choose an option: ")


    # --------------------------------------------------
    # OPTION 1: READ
    # Display all products.
    # --------------------------------------------------
    if choice == "1":

        # Call the function to show products.
        show_products(products)


    # --------------------------------------------------
    # OPTION 2: UPDATE
    # Modify an existing product.
    # --------------------------------------------------
    elif choice == "2":

        # Display the products before modification.
        show_products(products)

        # Ask the user which product to modify.
        number = int(input("Enter the product number to modify: "))

        # Check whether the product number is valid.
        if 1 <= number <= len(products):

            # Select the product using its list index.
            # Subtract 1 because Python indexing starts from 0.
            product = products[number - 1]

            # Ask for the new product information.
            product["name"] = input("New product name: ")
            product["category"] = input("New category: ")
            product["price"] = float(input("New price: "))

            # Inform the user that the product was modified.
            print("Product modified.")

        else:

            # Display an error if the product number is invalid.
            print("Invalid product number.")


    # --------------------------------------------------
    # OPTION 3: CREATE
    # Add a new product to the list.
    # --------------------------------------------------
    elif choice == "3":

        # Ask the user to enter the new product information.
        name = input("Product name: ")
        category = input("Product category: ")
        price = float(input("Product price: "))

        # Create a dictionary for the new product.
        product = {
            "name": name,
            "category": category,
            "price": price
        }

        # Add the new product to the products list.
        products.append(product)

        # Inform the user that the product was added.
        print("Product added.")


    # --------------------------------------------------
    # OPTION 4: DELETE
    # Remove a product from the list.
    # --------------------------------------------------
    elif choice == "4":

        # Display all products before deletion.
        show_products(products)

        # Ask the user which product to delete.
        number = int(input("Enter the product number to delete: "))

        # Check whether the product number is valid.
        if 1 <= number <= len(products):

            # Remove the selected product from the list.
            # Subtract 1 because Python indexing starts from 0.
            products.pop(number - 1)

            # Inform the user that the product was deleted.
            print("Product deleted.")

        else:

            # Display an error if the product number is invalid.
            print("Invalid product number.")


    # --------------------------------------------------
    # OPTION 5: EXIT
    # Save all changes and stop the program.
    # --------------------------------------------------
    elif choice == "5":

        # Save the updated product list to the text file.
        save_products(products)

        # Display a goodbye message.
        print("Products saved. Goodbye!")

        # Stop the while loop.
        break


    # --------------------------------------------------
    # INVALID OPTION
    # Display an error if the user enters an incorrect choice.
    # --------------------------------------------------
    else:

        # Inform the user that the menu choice is invalid.
        print("Invalid choice.")
