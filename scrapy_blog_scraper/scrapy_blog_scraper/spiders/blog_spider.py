import scrapy


class BlogSpiderSpider(scrapy.Spider):
    name = "blog_spider"
    allowed_domains = ["blog.python.org"]
    start_urls = ["https://blog.python.org"]

    def parse(self, response):
        pass
