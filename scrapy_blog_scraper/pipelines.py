# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import csv
import os

class ScrapyBlogScraperPipeline:
    def __init__(self):
        self.file_path = 'blog_posts.csv'
        self.file_exists = os.path.exists(self.file_path)
        self.file = open(self.file_path, 'a', newline='', encoding='utf-8-sig')
        self.writer = csv.writer(self.file)
        if not self.file_exists:
            self.writer.writerow(['date', 'title', 'url'])

    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        self.writer.writerow([adapter.get('date'), adapter.get('title'), adapter.get('url')])
        return item

    def close_spider(self, spider):
        self.file.close()