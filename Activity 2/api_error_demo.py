import requests

url = "https://jsonplaceholder.typicode.com/invalid-endpoint-12345"

response = requests.get(url)

print("API URL:", url)
print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 404:
    print("Error: API endpoint not found!")