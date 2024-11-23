import requests
from twilio.rest import Client

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

# Replace with your actual API keys
alpha_vantage_api_key = 'YOUR_ALPHA_VANTAGE_API_KEY'
news_api_key = 'YOUR_NEWS_API_KEY'

# Alpha Vantage URL for stock prices
url_price = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={STOCK_NAME}&apikey={alpha_vantage_api_key}'
response_price = requests.get(url_price)
data_price = response_price.json()

# Check for valid response
if 'Time Series (Daily)' not in data_price:
    print("Error fetching stock data:", data_price.get("Error Message", "Unknown error"))
else:
    yesterday_date = list(data_price['Time Series (Daily)'].keys())[1]
    yesterday_close = float(data_price['Time Series (Daily)'][yesterday_date]['4. close'])

    before_yesterday_date = list(data_price['Time Series (Daily)'].keys())[2]
    before_yesterday_close = float(data_price['Time Series (Daily)'][before_yesterday_date]['4. close'])

    difference = abs(before_yesterday_close - yesterday_close)
    percentage_difference = (difference / before_yesterday_close) * 100

    if percentage_difference > 5:
        url_news = f'https://newsapi.org/v2/everything?q=tesla&language=en&pageSize=3&sortBy=publishedAt&apiKey={news_api_key}'
        response_news = requests.get(url_news)
        data_news = response_news.json()

        if 'articles' in data_news and len(data_news['articles']) > 0:
            articles = data_news['articles'][:3]
        else:
            print("No articles found or error fetching news:", data_news.get("message", "Unknown error"))
            articles = []
    else:
        print("Percentage difference is not greater than 5%. No messages will be sent.")
        articles = []


twilio_account_sid = 'YOUR_TWILIO_ACCOUNT_SID'
twilio_auth_token = 'YOUR_TWILIO_AUTH_TOKEN'
twilio_phone_number = 'YOUR_TWILIO_PHONE_NUMBER'
your_phone_number = 'YOUR_PHONE_NUMBER'

client = Client(twilio_account_sid, twilio_auth_token)


for article in articles:
    title = article['title']
    description = article['description']
    
    direction_symbol = "🔺" if percentage_difference > 0 else "🔻"
    message_body = f"{STOCK_NAME}: {direction_symbol}{percentage_difference:.2f}%\nHeadline: {title}\nBrief: {description}"

    message = client.messages.create(
        body=message_body,
        from_=twilio_phone_number,
        to=your_phone_number
    )
    
    print(f"Sent message: {message_body}")