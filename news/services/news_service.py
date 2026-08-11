import feedparser


def get_market_news():

    feed = feedparser.parse(
        "https://finance.yahoo.com/rss/topstories"
    )

    news_list = []

    for entry in feed.entries[:10]:

        news_list.append(
            {
                "title": entry.get(
                    "title",
                    "No Title"
                ),

                "summary": entry.get(
                    "summary",
                    "No summary available."
                ),

                "link": entry.get(
                    "link",
                    "#"
                ),
            }
        )

    return news_list