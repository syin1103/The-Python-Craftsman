import requests
import datetime
from lxml import etree
from typing import Dict
from collections import Counter
from abc import abstractmethod, ABC


class ContentOnlyHNWebPage(ABC):
    @abstractmethod
    def get_text(self) -> str:
        raise NotImplementedError()


class HNWebPage(ABC):
    @abstractmethod
    def get_text(self) -> str:
        raise NotImplementedError()

    @abstractmethod
    def get_size(self) -> int:
        raise NotImplementedError()

    @abstractmethod
    def get_generated_at(self) -> datetime.datetime:
        raise NotImplementedError()


class RemoteHNWebPage(HNWebPage):
    def __init__(self, url: str):
        self.url = url
        self._resp = None
        self._generated_at = None

    def get_text(self) -> str:
        self._request_on_demand()
        return self._resp.text

    def get_size(self) -> int:
        return len(self.get_text())

    def get_generated_at(self) -> datetime.datetime:
        self._request_on_demand()
        return self._generated_at

    def _request_on_demand(self):
        if self._resp is None:
            self._resp = requests.get(self.url)
            self._generated_at = datetime.datetime.now()


class LocalHNWebPage(HNWebPage):
    """本地页面，根据本地文件返回页面内容"""

    def __init__(self, path: str):
        self.path = path

    def get_text(self) -> str:
        with open(self.path, 'r') as fp:
            return fp.read()

    def get_size(self) -> int:
        return 0

    def get_generated_at(self) -> datetime.datetime:
        raise NotImplementedError("local web page can not provide generate_at info")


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

class SiteAchiever:
    def save_page(self, page: HNWebPage):
        data = {
            "content": page.get_text(),
            "generated_at": page.get_generated_at(),
            "size": page.get_size(),
        }
        # 将 data 保存到数据库中
        # ...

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