import requests
from bs4 import BeautifulSoup # type: ignore

def fetch_news_headlines():
    url = "https://www.bbc.com/news"

    try:
        print("\nFetching latest news... Please wait...\n")
        
        # Send HTTP GET request
        response = requests.get(url)
        response.raise_for_status()  # Raise error if request failed

        # Parse the webpage content
        soup = BeautifulSoup(response.text, "html.parser")

        # Collect headlines (BBC uses <h2> tags for news titles)
        headlines = soup.find_all("h2")

        print("📰 Latest BBC News Headlines:\n")

        count = 1
        for h in headlines:
            text = h.get_text(strip=True)

            # Only print meaningful headlines
            if text and len(text) > 10:
                print(f"{count}. {text}")
                count += 1

            if count > 10:  # Stop after showing 10 headlines
                break

        if count == 1:
            print("⚠ No headlines found. Website structure may have changed.")

    except requests.exceptions.RequestException as e:
        print("❌ Error fetching data:", e)

# Call the function
fetch_news_headlines()
