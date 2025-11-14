from newsapi import NewsApiClient

class JobKaiNewsAPI:
    def __init__(self, api_key):
        self.api = NewsApiClient(api_key=api_key)

    def fetch_news(self, query: str, language='en', limit=5):
        response = self.api.get_everything(
            q=query,
            language=language,
            sort_by='publishedAt',
            page_size=limit
        )
        return response.get("articles", [])
    
    
    '''
    top_headlines_tech = newsapi.get_top_headlines(q='technology',
                                                category='technology',
                                                language='en')
    print(f"Success: Found {len(top_headlines_tech['articles'])} articles")
    all_articles_ai = newsapi.get_everything(q='AI',
                                            sources='bbc-news',
                                            language='en',
                                            sort_by='publishedAt')
    print(f"Success: Found {len(all_articles_ai['articles'])} articles")

    all_articles_python = newsapi.get_everything(q='python',
                                                domains='techcrunch.com',
                                                language='en',
                                                sort_by='relevancy')
    print(f"Success: Found {len(all_articles_python['articles'])} articles")

    sources = newsapi.get_sources()
    print(f"Success: Found {len(sources['sources'])} sources")

    top_headlines = self.newsapi.get_top_headlines(q=query,
                                                category=category,
                                                language=language,
                                                page_size=page_size,
                                                country='us')
        print(f"Success: Found {len(top_headlines['articles'])} articles")
        return top_headlines

    invalid_newsapi = NewsApiClient(api_key='invalid_key')
    invalid_headlines = invalid_newsapi.get_top_headlines(q='test')
    print("Unexpected success with invalid key")

    sample_headlines = newsapi.get_top_headlines(q='test', category='general')
    if 'articles' in sample_headlines and isinstance(sample_headlines['articles'], list):
        if sample_headlines['articles']:
            article = sample_headlines['articles'][0]
            required_keys = ['title', 'description', 'url', 'publishedAt', 'source']
            missing_keys = [key for key in required_keys if key not in article]
            if not missing_keys:
                print("Output format correct: All required keys present")
            else:
                print(f"Output format issue: Missing keys {missing_keys}")
        else:
            print("No articles found, but format is correct")
    else:
        print("Output format issue: 'articles' key missing or not a list")
'''