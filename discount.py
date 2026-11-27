# Discount Calculator with GST

amount = float(input("Enter purchase amount: Rs. "))

# Calculate discount
if amount < 2000:
    discount = amount * 0.05
elif amount <= 5000:
    discount = amount * 0.10
else:
    discount = amount * 0.15

# Apply discount
discounted_amount = amount - discount

# Calculate 5% GST after discount
gst = discounted_amount * 0.05

# Calculate final bill
final_amount = discounted_amount + gst

print("\n----- FINAL BILL -----")
print("Purchase Amount: Rs.", amount)
print("Discount: Rs.", discount)
print("Amount after Discount: Rs.", discounted_amount)
print("GST (5%): Rs.", gst)
print("Final Bill Amount: Rs.", final_amount)