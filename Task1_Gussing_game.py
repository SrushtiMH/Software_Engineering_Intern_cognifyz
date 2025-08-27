from urllib.request import urlopen, Request
from bs4 import BeautifulSoup

DEFAULT_URL = "http://quotes.toscrape.com"  # Default URL for quotes

def fetch(url, timeout=10):
    """
    Function to fetch the content of the given URL.
    """
    req = Request(url, headers={"User-Agent": "CognifyzScraper/1.0"})
    with urlopen(req, timeout=timeout) as resp:
        return resp.read()

def parse_quotes(html):
    """
    Function to parse quotes and authors from the HTML of the webpage.
    """
    soup = BeautifulSoup(html, "html.parser")
    quotes = soup.select("span.text")
    authors = soup.select("small.author")
    return [f"{q.get_text(strip=True)} — {a.get_text(strip=True)}" for q, a in zip(quotes, authors)]

def parse_generic(html, selector="h1, h2, h3, li, p"):
    """
    Function to scrape generic text based on a CSS selector.
    """
    soup = BeautifulSoup(html, "html.parser")
    items = []
    for tag in soup.select(selector)[:50]:  # Limit to 50 elements
        t = tag.get_text(" ", strip=True)
        if t and len(t) > 2:
            items.append(t)
    return items or ["No readable items found. Try a different selector or page."]

def main():
    """
    Main function that drives the interactive web scraper.
    """
    print("Task 6: Interactive Web Scraper (urllib)")

    # Get the URL from the user
    url = input(f"Enter URL [default {DEFAULT_URL}]: ").strip() or DEFAULT_URL

    # Choose scrape mode
    print("Scrape mode:")
    print("1) Quotes (site: quotes.toscrape.com)")
    print("2) Generic (choose CSS selector)")
    mode = input("Choose 1 or 2 [default 1]: ").strip() or "1"

    try:
        # Fetch HTML from the URL
        html = fetch(url)
    except Exception as e:
        print("❌ Failed to fetch URL:", e)
        return

    if mode == "1":
        try:
            # Parse quotes from the HTML
            items = parse_quotes(html)
            if not items:
                print("No quotes found. Try generic mode.")
            else:
                for i, it in enumerate(items, 1):
                    print(f"{i}. {it}")
        except Exception as e:
            print("Parsing error:", e)
    else:
        # User wants to scrape with a custom CSS selector
        selector = input("Enter CSS selector (default 'h1, h2, h3, li'): ").strip() or "h1, h2, h3, li"
        try:
            # Parse generic text based on selector
            items = parse_generic(html, selector)
            for i, it in enumerate(items, 1):
                print(f"{i}. {it}")
        except Exception as e:
            print("Parsing error:", e)

# Ensure this is the main script being run
if __name__ == "__main__":
    main()
