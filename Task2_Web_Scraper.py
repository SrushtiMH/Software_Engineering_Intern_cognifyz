[5:16 PM, 8/27/2025] Srushti.M.H: from urllib.request import urlopen, Request
from bs4 import BeautifulSoup

DEFAULT_URL = "http://quotes.toscrape.com"

def fetch(url, timeout=10):
    # Set user-agent header to avoid blocking
    req = Request(url, headers={"User-Agent": "CognifyzScraper/1.0"})
    with urlopen(req, timeout=timeout) as resp:
        return resp.read()

def parse_quotes(html):
    soup = BeautifulSoup(html, "html.parser")
    quotes = soup.select("span.text")
    authors = soup.select("small.author")
    return [f"{q.get_text(strip=True)} — {a.get_text(strip=True)}" for q, a in zip(quotes, authors)]

def parse_generic(html, selector="h1, h2, h3, li, p"):
    soup = BeautifulSoup(html, "html.parser")
    items = []
    for tag in soup.select(selector)[:50]:
        t = tag.get_text(" ", strip=True)
        if t and len(t) > 2:
            items.append(t)
    return items or ["No readable items found. Try a different selector or page."]

def main():
    print("Task 6: Interactive Web Scraper (urllib)")
    url = input(f"Enter URL [default {DEFAULT_URL}]: ").strip() or DEFAULT_URL
    print("Scrape mode:")
    print("1) Quotes (site: quotes.toscrape.com)")
    print("2) Generic (choose CSS selector)")
    mode = input("Choose 1 or 2 [default 1]: ").strip() or "1"

    try:
        html = fetch(url)
    except Exception as e:
        print("❌ Failed to fetch URL:", e)
        return

    if mode == "1":
        try:
            items = parse_quotes(html)
            if not items:
                print("No quotes found. Try generic mode.")
            else:
                for i, it in enumerate(items, 1):
                    print(f"{i}. {it}")
        except Exception as e:
            print("Parsing error:", e)
    else:
        selector = input("Enter CSS selector (default 'h1, h2, h3, li'): ").strip() or "h1, h2, h3, li"
        try:
            items = parse_generic(html, selector)
            for i, it in enumerate(items, 1):
                print(f"{i}. {it}")
        except Exception as e:
            print("Parsing error:", e)

if _name_ == "_main_":
    main()
