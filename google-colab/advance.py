"""
Google Colab 上で Scrapy を使用した上級テクニックや実用的なテクニック集
"""

import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
import pandas as pd
import json
import logging
from datetime import datetime
import requests
import os


class AdvancedProductHuntSpider(scrapy.Spider):
    name = 'advanced_product_hunt_spider'

    # スクレイピングするURL
    start_urls = ['https://www.producthunt.com/']

    # カスタム設定
    custom_settings = {
        'DOWNLOAD_DELAY': 1,  # リクエスト間の遅延（秒）
        'RANDOMIZE_DOWNLOAD_DELAY': 0.5,  # 遅延のランダム化
        'CONCURRENT_REQUESTS': 16,  # 同時リクエスト数
        'CONCURRENT_REQUESTS_PER_DOMAIN': 8,  # ドメインごとの同時リクエスト数
        'ROBOTSTXT_OBEY': True,  # robots.txt を遵守
    }

    def __init__(self):
        """
        初期化処理
        """
        self.items = []

    def parse(self, response):
        """
        ページから記事のタイトル、URL、本文を抽出する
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
            
            item = {
                'name': name,
                'rating': i,  # 1位から20位の順位
                'forum': int(forum) if forum else 0,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'description': description
            }
            self.items.append(item)
            yield item

    def closed(self, reason):
        """
        スパイダーが終了したときに呼び出される
        """
        # データをJSONファイルに保存
        with open('scraped_data.json', 'w', encoding='utf-8') as f:
            json.dump(self.items, f, ensure_ascii=False, indent=4)

        # データをCSVファイルに保存
        df = pd.DataFrame(self.items)
        df.to_csv('scraped_data.csv', index=False)
        
        # NotionDBにデータを追加
        add_to_notion_db(self.items)


def add_to_notion_db(data):
    """
    NotionDBにデータを追加する
    """
    # 環境変数からAPIキーとデータベースIDを取得
    notion_db_id = os.environ.get('NOTION_DB_ID')
    notion_api_key = os.environ.get('NOTION_API_KEY')
    
    if not notion_db_id or not notion_api_key:
        print("Notion API key or database ID not found in environment variables.")
        return
    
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


def run_advanced_spider():
    """
    上級スパイダーを実行する
    """
    # ログレベルを設定
    logging.basicConfig(level=logging.INFO)

    # CrawlerProcess を使用してスパイダーを実行
    process = CrawlerProcess({
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    })

    process.crawl(AdvancedProductHuntSpider)
    process.start()  # ブロッキング呼び出し


if __name__ == '__main__':
    run_advanced_spider()