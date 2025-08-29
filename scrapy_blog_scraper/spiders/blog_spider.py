import scrapy
from datetime import datetime

class BlogPostItem(scrapy.Item):
    date = scrapy.Field()
    title = scrapy.Field()
    url = scrapy.Field()

class BlogSpiderSpider(scrapy.Spider):
    name = "blog_spider"
    allowed_domains = ["blog.python.org"]
    start_urls = ["https://blog.python.org/"]

    def parse(self, response):
        # 各記事のリンクを取得
        for post in response.css('.date-outer'):
            item = BlogPostItem()
            item['date'] = self.format_date(post.css('h2.date-header span::text').get())
            item['title'] = post.css('h3.post-title a::text').get()
            item['url'] = response.urljoin(post.css('h3.post-title a::attr(href)').get())
            yield item
        
        # 次のページがあれば遷移
        next_page = response.css('#Blog1_blog-pager-older-link::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)
    
    def format_date(self, date_str):
        """日付をYYYY-MM-DD形式に変換"""
        if not date_str:
            return "日付不明"
        try:
            date_obj = datetime.strptime(date_str, "%A, %B %d, %Y")
            return date_obj.strftime("%Y-%m-%d")
        except ValueError:
            return date_str