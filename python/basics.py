# Bill Calculator

product = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("\n--- BILL ---")
print(f"Product: {product}")
print(f"Price: Rs. {price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total Bill: Rs. {total:.2f}")