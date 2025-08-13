# Question 1: Function to calculate final price after applying discount
def calculate_discount(price, discount_percent):
    """
    Returns final price after discount if discount_percent >= 20,
    otherwise returns original price.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Example test cases to demonstrate a for loop
test_cases = [
    (1000, 25),
    (500, 10),
    (750, 20),
    (1200, 15)
]

# Loop through each test case and print results
for price, discount in test_cases:
    final_price = calculate_discount(price, discount)
    if discount >= 20:
        print(f"Original Price: Ksh {price:.2f}, Discount: {discount}% → Final Price: Ksh {final_price:.2f}") 
    else:
        print(f"Original Price: Ksh {price:.2f}, Discount: {discount}% → No discount applied. Price remains: Ksh {final_price:.2f}")

# .2 → Show 2 decimal places and f → Format as a fixed-point number (regular decimal notation, not scientific).        
