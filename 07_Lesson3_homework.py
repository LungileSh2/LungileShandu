# Function to calculate total height
def calculate_total_height(users):
    total_height = 0
    for user in users:
        total_height += user["height"]
    return total_height

# List to store user information
users = []

# Capture information for 2 users
for i in range(2):
    print(f"\nEnter details for User {i + 1}")

    name = input("Name: ")
    age = int(input("Age: "))
    height = float(input("Height (cm): "))

    # Store information in a dictionary
    user = {
        "name": name,
        "age": age,
        "height": height
    }

    # Add dictionary to list
    users.append(user)

# Display user information using a loop
print("\nUser Information:")
for user in users:
    print(
        f"{user['name']} is {user['age']} years old and "
        f"has a height of {user['height']} cm."
    )

# Calculate and display total combined height
total_height = calculate_total_height(users)

print(f"\nThe total combined height of both users is {total_height} cm.")