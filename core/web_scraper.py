import requests
from bs4 import BeautifulSoup

from core.logger import ActivityLogger


class WebScraper:
    """Simple web scraper."""

    logger = ActivityLogger()

    @staticmethod
    def scrape(url):

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/138.0 Safari/537.36"
            )
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        title = (
            soup.title.string.strip()
            if soup.title and soup.title.string
            else "No Title"
        )

        headings = [
            h.get_text(strip=True)
            for h in soup.find_all(
                ["h1", "h2", "h3", "h4", "h5", "h6"]
            )
        ]

        links = []

        for link in soup.find_all("a", href=True):

            links.append(
                link["href"]
            )

        images = soup.find_all("img")

        result = {
            "title": title,
            "url": url,
            "headings": headings,
            "links": links,
            "image_count": len(images)
        }

        WebScraper.logger.log(
            "Web Scraper",
            (
                f"URL: {url}\n"
                f"Title: {title}\n"
                f"Headings: {len(headings)}\n"
                f"Links: {len(links)}\n"
                f"Images: {len(images)}"
            )
        )

        return result