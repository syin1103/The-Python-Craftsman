
import io
import sys
from typing import TextIO, Iterable, List, Optional
from urllib import parse

import requests
from lxml import etree

class Post:
    def __init__(self, title: str, link: str, points: str, comments_cnt: str):
        self.title = title
        self.link = link
        self.points = int(points)
        self.comments_cnt = int(comments_cnt)


from abc import ABC, abstractmethod

class PostFilter(ABC):
    @abstractmethod
    def validate(self, post: Post) -> bool:
        pass

class DefaultPostFilter(PostFilter):
    def validate(self, post: Post) -> bool:
        return True

class GithubPostFilter(PostFilter):
    def validate(self, post: Post) -> bool:
        parsed_link = parse.urlparse(post.link)
        return parsed_link.netloc == 'github.com'

class GithubNBloomPostFilter(PostFilter):
    def validate(self, post: Post) -> bool:
        parsed_link = parse.urlparse(post.link)
        return parsed_link.netloc in ('github.com', 'bloomberg.com')

class HNTopPostsSpider:
    items_url = 'https://news.ycombinator.com/'

    def __init__(self, limit: int = 5, post_filter: Optional[PostFilter] = None):
        self.limit = limit
        self.post_filter = post_filter or DefaultPostFilter()

    def fetch(self) -> Iterable[Post]:
        resp = requests.get(self.items_url)
        html = etree.HTML(resp.text)
        items = html.xpath('//table[@class="itemlist"]/tr[@class="athing"]')
        counter = 0
        for item in items:
            if counter >= self.limit:
                break

            node_title = item.xpath('./td[@class="title"]/a')[0]
            node_detail = item.getnext()
            points_text = node_detail.xpath('.//span[@class="score"]/text()')
            comments_text = node_detail.xpath('.//td/a[last()]/text()')[0]
            link = node_title.get('href')

            post = Post(
                title=node_title.text,
                link=link,
                points=points_text[0].split()[0] if points_text else '0',
                comments_cnt=comments_text.split()[0] if comments_text.endswith('comments') else '0',
            )
            if self.post_filter.validate(post):
                counter += 1
                yield post

def write_posts_to_file(posts: List[Post], fp: TextIO, title: str):
    fp.write(f'# {title}\n\n')
    for i, post in enumerate(posts, 1):
        fp.write(f'> TOP {i}: {post.title}\n')
        fp.write(f'> 分数：{post.points} 评论数：{post.comments_cnt}\n')
        fp.write(f'> 地址：{post.link}\n')
        fp.write('------\n')

def get_hn_top_posts(fp: Optional[TextIO] = None):
    dest_fp = fp or sys.stdout
    # crawler = HNTopPostsSpider()
    # crawler = HNTopPostsSpider(post_filter=GithubPostFilter())
    crawler = HNTopPostsSpider(post_filter=GithubNBloomPostFilter())
    write_posts_to_file(list(crawler.fetch()), dest_fp, title='Top news on HN')

def main():
    get_hn_top_posts()

if __name__ == '__main__':
    main()