import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

try:
    # Send GET request
    response = requests.get(url, timeout=5)

    # Check response status
    response.raise_for_status()

    # Convert response into JSON
    users = response.json()

    # Print first 3 users
    print("First 3 Users:")

    for user in users[:3]:
        print("ID:", user.get("id"))
        print("Name:", user.get("name"))
        print("Email:", user.get("email"))
        print("----------------")

    # Read nested JSON using get()
    first_user = users[0]

    user_details = {
        "name": first_user.get("name"),
        "email": first_user.get("email"),
        "city": first_user.get("address", {}).get("city"),
        "company": first_user.get("company", {}).get("name")
    }

    # Save nested data into users.json
    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(user_details, file, indent=4)

    print("users.json created successfully!")

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.RequestException as error:
    print("Request Error:", error)


# Check 404 error
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not Found")
    else:
        response.raise_for_status()

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")