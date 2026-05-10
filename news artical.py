import requests 

query = input("What type of news are you interested in today : ")
api = "1e2b4e65b9674fd392689945ace111d3"

url = f"https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&apiKey={api}"

print(url)
r =  requests.get(url)

data = r.json()
articles = data["articles"]

for index, article in enumerate(articles):
    print(index + 1, article["title"], article["url"])
    print("\n****************************************\n")