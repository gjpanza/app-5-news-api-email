import requests
from send_email import send_email

topic = "SpaceX"
# url = "https://finance.yahoo.com"
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
# }
# response = requests.get(url, headers=headers)
url = ("https://newsapi.org/v2/everything?"
       f"q={topic}&" 
       "from=2026-08-01&sortBy=publishedAt&apiKey=" 
       "e145ca2aa8034c6dadc05b8ca0ff18ec&"
       "language=en")
api_key="e145ca2aa8034c6dadc05b8ca0ff18ec"

# Make a request
response = requests.get(url)

# Get a dictionary with data (Using json)
content = response.json()

# Access the article titles and description
body = f"Subject: Today's news for {topic}" + "\n"
for article in content["articles"][0:20]:
    if article["title"] is not None and article["description"] is not None:
        body =  body + article["title"] + "\n" + article["description"] \
        + "\n" + article["url"] + 2*"\n"

# print(body)
body = body.encode("utf-8")
send_email(body)
