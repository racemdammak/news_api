import sys
sys.path.append('.')

from news_api import JobKaiNewsAPI

api = JobKaiNewsAPI("racemdammak81@gmail.com")
result = api.fetch_news(query='cybersecurity', language='en')
result_articles = result['articles'][:5]
for i, article in enumerate(result_articles, start=1):
   print(article['title'],article['url'])


'''for i,article in enumerate(result['articles']):
    print(i,article['title'])
    print(article['url'])
    print('---')'''

