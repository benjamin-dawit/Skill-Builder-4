# Initialize an empty list to store the prices
prices = []

# Start a loop that runs continuously until we break out of it
while True:
# Use try/except to handle potential typing mistakes
    try:
        # 1. Ask for the item price and try to convert it to a decimal number
        item_price = float(input("Please enter the price of the item: $"))

        # If the conversion succeeds, add the price to our list
        prices.append(item_price)

    except ValueError:
        # If the user typed letters, Python jumps straight here instead of crashing
        print("Error: Please enter a valid number (e.g., 10 or 5.99). Letters are not allowed.")
        continue # This skips the "Y/N" question and restarts the loop for a valid number

    # 3. Ask if they want to continue (this only runs if a valid number was entered)
    another = input("Would you like to enter another item? (Y/N): ")

    # 4. Check the user's answer
    if another.lower() == 'n':
        break  # This exits the loop immediately
    elif another.lower() == 'y':
        continue # This sends the program back to the top of the loop
    else:
        print("Invalid input, but let's keep going!")

# 5.  After the loop ends, calculate and print the total
total = sum(prices)
print(f"The total is: ${total:.2f}")