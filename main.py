import requests


# url = "https://finance.yahoo.com"
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
# }
# response = requests.get(url, headers=headers)
url = ("https://newsapi.org/v2/everything?q=tesla&" \
       "from=2026-08-01&sortBy=publishedAt&apiKey=" \
       "e145ca2aa8034c6dadc05b8ca0ff18ec")
api_key="e145ca2aa8034c6dadc05b8ca0ff18ec"

# Make a request
response = requests.get(url)

# Get a dictionary with data (Using json)
content = response.json()

# Access the article titles and description
for article in content["articles"]:
       print(article["title"])
       print(article["description"])

# print(content['articles'])