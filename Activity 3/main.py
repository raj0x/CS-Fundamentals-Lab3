import requests

# Step 1: Select a public API
url = "https://jsonplaceholder.typicode.com/posts"

# Step 2: Send GET request
response = requests.get(url)

# Step 3: Check HTTP status
print("Status Code:", response.status_code)

# Step 4: Convert JSON into Python data
posts = response.json()

# Step 5: Display total records
print("Total Posts:", len(posts))

# Step 6: Display first five posts
print("\nFirst Five Posts:")

for post in posts[:5]:
    print("\nPost ID:", post["id"])
    print("User ID:", post["userId"])
    print("Title:", post["title"])

# Step 7: Display analysis
print("\nAPI Analysis")
print("Total Records:", len(posts))
print("Available Fields:", list(posts[0].keys()))