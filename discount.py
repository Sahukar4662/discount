# Discount Calculator

amount = float(input("Enter purchase amount: Rs. "))

# Calculate discount
if amount < 2000:
    discount = amount * 0.05
elif amount <= 5000:
    discount = amount * 0.10
else:
    discount = amount * 0.15

# Calculate final amount
discounted_amount = amount - discount

print("\n----- BILL DETAILS -----")
print("Purchase Amount: Rs.", amount)
print("Discount: Rs.", discount)
print("Final Amount: Rs.", discounted_amount)