
import requests
from html.parser import HTMLParser
from urllib.parse import quote_plus


class SearchParser(HTMLParser):

    def __init__(self):

        super().__init__()

        self.results = []
        self.current = None
        self.capture = False

    def handle_starttag(self, tag, attrs):

        attrs = dict(attrs)

        if tag == "a" and "result__a" in attrs.get("class", ""):

            self.current = {
                "title": "",
                "url": attrs.get("href", "")
            }

            self.capture = True

        elif (
            tag == "a"
            and "result__snippet" in attrs.get("class", "")
            and self.results
        ):
            self.capture = True
            self.current = self.results[-1]

    def handle_data(self, data):

        if self.capture and self.current:
            self.current["title"] += data.strip() + " "

    def handle_endtag(self, tag):

        if tag == "a" and self.current:

            if self.current not in self.results:
                self.results.append(self.current)

            self.current = None
            self.capture = False


class WebSearch:

    def search(self, query):

        if not query.strip():
            return ""

        try:

            url = (
                "https://html.duckduckgo.com/html/?q="
                + quote_plus(query)
            )

            response = requests.get(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0"
                },
                timeout=12
            )

            response.raise_for_status()

            parser = SearchParser()
            parser.feed(response.text)

            results = []

            for item in parser.results[:6]:

                title = item["title"].strip()
                link = item["url"].strip()

                if title and link:
                    results.append(
                        f"Title: {title}\nLink: {link}"
                    )

            return "\n\n".join(results)

        except Exception as error:
            return f"Online search error: {error}"
