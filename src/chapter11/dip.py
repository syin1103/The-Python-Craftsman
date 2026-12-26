import requests
from lxml import etree
from typing import Dict
from collections import Counter
from abc import ABC, abstractmethod
from typing import Protocol

class HNWebPage(ABC):
    @abstractmethod
    def get_text(self) -> str:
        raise NotImplementedError()


class HNWebPage(Protocol):
    def get_text(self) -> str:
        ...


class RemoteHNWebPage(HNWebPage):
    def __init__(self, url: str):
        self.url = url

    def get_text(self) -> str:
        resp = requests.get(self.url)
        return resp.text

class LocalHNWebPage(HNWebPage):
    def __init__(self, path: str):
        self.path = path

    def get_text(self) -> str:
        with open(self.path, 'r') as fp:
            return fp.read()

class SiteSourceGrouper:
    def __init__(self, page: HNWebPage):
        self.page = page

    def get_groups(self) -> Dict[str, int]:
        html = etree.HTML(self.page.get_text())
        elems = html.xpath('//table[@class="itemlist"]//span[@class="sitestr"]')
        groups = Counter()
        for elem in elems:
            groups.update([elem.text])
        return groups

def main():
    page = RemoteHNWebPage(url="https://news.ycombinator.com/")
    grouper = SiteSourceGrouper(page).get_groups()
    for key, value in grouper.most_common(3):
        print(f'Site: {key} | Count: {value}')

    page = LocalHNWebPage(path="./static_hn.html")
    grouper = SiteSourceGrouper(page).get_groups()
    for key, value in grouper.most_common(3):
        print(f'Site: {key} | Count: {value}')

if __name__ == '__main__':
    main()