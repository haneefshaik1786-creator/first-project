username = input("Enter your username: ")
password = input("Enter your password: ")
age = int(input("Enter your age: "))
plan = input("Enter your subscription plan (Basic/Standard/Premium): ")

if username == "Haneef" and password == "password123":
    print("Login Successful!")
else:
    print("Wrong credentials, access denied")
    exit()

if plan not in ["Basic", "Standard", "Premium"]:
    print("Invalid subscription plan. Choose Basic, Standard, or Premium.")
    exit()

if age < 13:
    category = "Child"
elif age < 18:
    category = "Teenager"
else:
    category = "Adult"

hd = "Yes" if plan in ["Standard", "Premium"] else "No"

match plan:
    case "Basic":
        screens = 1
        price = 99
    case "Standard":
        screens = 2
        price = 199
    case "Premium":
        screens = 4
        price = 299

print(f"Welcome {username}")
print(f"Plan: {plan.upper()} | ₹{price}/month")
print(f"Screens: {screens} | HD: {hd}")
print(f"Content Category: {category}")