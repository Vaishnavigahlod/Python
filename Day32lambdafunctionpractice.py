#1)Filtering Out Inactive Users
#Scenario: You have a list of user dictionaries, and you want to quickly filter out the users who are currently
#inactive.
users = [
    {"username": "alice", "active": True},
    {"username": "bob", "active": False},
    {"username": "charlie", "active": True},
    {"username": "diana", "active": False}
]

# Using lambda with filter()
active_users = list(filter(lambda user: user["active"], users))

print(active_users)
# Output: [{'username': 'alice', 'active': True}, {'username': 'charlie', 'active': True}]

#2)Sorting a List of Products by Price
#Scenario: You are building an e-commerce sorting feature and need to sort a list of products from cheapest
#to most expensive.

products = [
    {"name": "Laptop", "price": 999.99},
    {"name": "Mouse", "price": 25.50},
    {"name": "Keyboard", "price": 75.00}
]

# Using lambda as the sorting key
sorted_products = sorted(products, key=lambda p: p["price"])

print(sorted_products)
# Output: [{'name': 'Mouse', 'price': 25.5}, {'name': 'Keyboard', 'price': 75.0}, {'name': 'Laptop', 'price': 999.99}]

#.3) Conditional Formatting / Quick Inline Logic
#Scenario: You are generating a receipt summary and need a quick inline check to see if an order qualifies for free shipping (orders over $50).
# A lambda with a conditional (ternary) expression inside
shipping_status = lambda amount: "Free Shipping" if amount > 50 else "Standard Shipping ($5)"

print(shipping_status(35))
# Output: Standard Shipping ($5)

print(shipping_status(75))
# Output: Free Shipping

#4. Cleaning Up String Input (Stripping Whitespace)
#Scenario: Users typed extra spaces around their usernames in a form, and you want to clean them up instantly.

raw_inputs = ["  alice ", "bob   ", "  charlie  ", "diana"]

# Using lambda with map() to strip whitespace from each string
cleaned_inputs = list(map(lambda name: name.strip(), raw_inputs))

print(cleaned_inputs)
# Output: ['alice', 'bob', 'charlie', 'diana']
