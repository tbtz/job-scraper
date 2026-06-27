import requests

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}


class Job:
    def __init__(self, title, company, location, link, source, keyword):
        self.title = title
        self.company = company
        self.location = location
        self.link = link
        self.source = source
        self.keyword = keyword

    def to_dict(self):
        return {
            "title": self.title,
            "company": self.company,
            "location": self.location,
            "link": self.link,
            "source": self.source,
            "keyword": self.keyword,
        }


def get(url, params=None, timeout=15):
    return requests.get(url, headers=HEADERS, params=params, timeout=timeout)
