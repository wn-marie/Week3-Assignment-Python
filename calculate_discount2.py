# Question 2: Using the calculate_discount function with user input and loop

# Function to calculate final price after applying discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price


# --- Main Program ---
while True:
    # Prompt the user for inputs
    original_price = float(input("\nEnter the original price of the item: "))
    discount = float(input("Enter the discount percentage: "))

    # Call the function
    final_price = calculate_discount(original_price, discount)

    # Display results in Kenyan shillings format
    if discount >= 20:
        print(f"Final price after {discount}% discount is: Ksh {final_price:.2f}")
    else:
        print(f"No discount applied. Price remains: Ksh {final_price:.2f}")

    

    
