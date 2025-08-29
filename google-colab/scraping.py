"""
Google Colab 上で Scrapy を使用したスクレイピングのサンプルコード
"""

import scrapy
from scrapy.crawler import CrawlerProcess
import pandas as pd
from datetime import datetime
import requests
import json
import os


class ProductHuntSpider(scrapy.Spider):
    name = 'product_hunt_spider'

    # スクレイピングするURL
    start_urls = ['https://www.producthunt.com/']

    def parse(self, response):
        """
        ページから記事のタイトルとURLを抽出する
        """
        # 今日の人気プロダクトを取得
        popular_products = response.css('div[data-test="homepage-section-popular"] div[data-test="post-item"]')[:20]
        
        for i, product in enumerate(popular_products, start=1):
            # 商品名
            name = product.css('h3[data-test="post-name"]::text').get()
            # フォーラム数
            forum = product.css('span[data-test="post-votes-count"]::text').get()
            # 概要
            description = product.css('p[data-test="post-description"]::text').get()
            
            # データを yield する
            yield {
                'name': name,
                'rating': i,  # 1位から20位の順位
                'forum': int(forum) if forum else 0,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'description': description
            }


def add_to_notion_db(data, notion_db_id, notion_api_key):
    """
    NotionDBにデータを追加する
    """
    url = f"https://api.notion.com/v1/pages"
    
    headers = {
        "Authorization": f"Bearer {notion_api_key}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    for item in data:
        payload = {
            "parent": {"database_id": notion_db_id},
            "properties": {
                "name": {
                    "title": [
                        {
                            "text": {
                                "content": item['name']
                            }
                        }
                    ]
                },
                "rating": {
                    "number": item['rating']
                },
                "forum": {
                    "number": item['forum']
                },
                "date": {
                    "date": {
                        "start": item['date']
                    }
                }
            }
        }
        
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        if response.status_code != 200:
            print(f"Failed to add item {item['name']} to Notion DB: {response.text}")


def run_spider():
    """
    スパイダーを実行する
    """
    # CrawlerProcess を使用してスパイダーを実行
    process = CrawlerProcess({
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    })

    process.crawl(ProductHuntSpider)
    process.start()  # ブロッキング呼び出し


if __name__ == '__main__':
    # スパイダーを実行してデータを取得
    run_spider()
    
    # 取得したデータを NotionDB に追加
    # ここでは仮のデータを使用します。実際にはスパイダーから取得したデータを使用してください。
    data = [
        {'name': 'Product 1', 'rating': 1, 'forum': 100, 'date': '2023-10-27'},
        {'name': 'Product 2', 'rating': 2, 'forum': 90, 'date': '2023-10-27'},
        # ... 他のデータ
    ]
    
    # 環境変数からAPIキーとデータベースIDを取得
    notion_db_id = os.environ.get('NOTION_DB_ID')
    notion_api_key = os.environ.get('NOTION_API_KEY')
    
    if notion_db_id and notion_api_key:
        add_to_notion_db(data, notion_db_id, notion_api_key)
    else:
        print("Notion API key or database ID not found in environment variables.")