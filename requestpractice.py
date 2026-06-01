import requests
# response = requests.get("https://api.github.com")
# #print(response)
# if response.status_code == 200:
#     print("Success!")
# elif response.status_code == 404:
#     print("Not Found.")


# import requests
# from requests.exceptions import HTTPError

# URLS = ["https://api.github.com",
#  "https://api.github.com/invalid"]

# for url in URLS:
#     try:
#         response = requests.get(url)
#         response.raise_for_status()
#     except HTTPError as http_err:
#         print(f"HTTP error occurred: {http_err}")
#     except Exception as err:
#         print("Other error occurred:",{err})
#     else:
#         print("Successsssssssss!")

# response = requests.get("https://api.github.com")
# print(response.text)
# print(type(response.text))

# response  = requests.get("https://api.github.com")
# print(response.json())
# print(type(response.json()))


# response = requests.get("https://api.github.com")
# print(response.headers["Content-Type"])



# response = requests.get(
#     "https://api.github.com/search/repositories",
#     params={"q": "language:python", "sort": "stars", "order": "desc"},
# )

# json_response = response.json()
# popular_repositories = json_response["items"]
# for repo in popular_repositories[:5]:
#     print(f"Name: {repo['name']}")
#     print(f"Description: {repo['description']}")
#     print(f"Stars: {repo['stargazers_count']}\n")
#     print(response.status_code)



# response = requests.get(
#     "https://api.github.com/search/repositories",
#     params={"q": '"realpython"'},
#     headers={"Accept": "application/vnd.github.text-match+json"},
# )
# print(response.status_code)

# json_response = response.json()
# first_repository = json_response["items"][0]
# print(first_repository["text_matches"][0]["matches"])



import requests

city = input("Enter the city :")

url = f"https://wttr.in/{city}?format=j1"

response = requests.get(url)

data = response.json()

temp = data["current_condition"][0]["temp_C"]
humi = data["current_condition"][0]["humidity"]

print("Temperature:", temp, "°C")
print("Humidity:" ,humi, "%")

# requests.get() → fetches API data
# response.json() → converts JSON into Python dictionary

# import requests

# url = "https://randomuser.me/api/"

# response = requests.get(url)

# data = response.json()

# user = data["results"][0]

# name = user["name"]["first"]
# email = user["email"]
# country = user["location"]["country"]

# print("Name:", name)
# print("Email:", email)
# print("Country:", country)