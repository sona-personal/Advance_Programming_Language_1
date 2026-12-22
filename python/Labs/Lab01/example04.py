# block
found = False

if found:
    print("Inside the condition block")
print("Outside the condition block")

# user input and currency conversion

EXCHANGE_RATE = 4100

amount_usd = float(input("Enter the amount in USD : "))
amount_reil = amount_usd * EXCHANGE_RATE

print(f"Total Amount : {amount_reil:,.2f} KHR")