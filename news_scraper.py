# news_scraper.py

import requests
from bs4 import BeautifulSoup


def fetch_headlines():
    url = "https://www.bbc.com/news"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers)

        # Check if request was successful
        if response.status_code == 200:
            print("Successfully connected to website.\n")
        else:
            print("Failed to retrieve page.")
            return

        soup = BeautifulSoup(response.text, "html.parser")

        # Find all h2 tags (commonly used for headlines)
        headlines = soup.find_all("h2")

        headline_list = []

        for headline in headlines:
            text = headline.get_text().strip()

            # Avoid empty or duplicate headlines
            if text and text not in headline_list:
                headline_list.append(text)

        # Save headlines to text file
        with open("headlines.txt", "w", encoding="utf-8") as file:
            for index, title in enumerate(headline_list, start=1):
                file.write(f"{index}. {title}\n")

        print("Headlines saved successfully in headlines.txt")

    except Exception as e:
        print("Error occurred:", e)


if __name__ == "__main__":
    fetch_headlines()
