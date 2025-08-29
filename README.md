# Scrapy を使ったブログスクレイピング

このプロジェクトは、Scrapy を使用して [blog.python.org](https://blog.python.org/) からブログ記事をスクレイピングするサンプルです。

## 📁 プロジェクト構成

```
scrapy_blog_scraper/
├── scrapy_blog_scraper/
│   ├── spiders/
│   │   └── blog_spider.py  # スクレイピングロジック
│   ├── items.py            # データ構造の定義（未使用）
│   ├── pipelines.py        # データの処理と保存
│   └── settings.py         # 設定ファイル
├── scrapy.cfg              # Scrapy プロジェクト設定
└── requirements.txt        # 依存関係
```

## 🚀 実行方法

1. **依存関係のインストール**
   ```bash
   pip install -r requirements.txt
   ```

2. **スクレイピングの実行**
   ```bash
   cd scrapy_blog_scraper
   scrapy crawl blog_spider
   ```

3. **結果の確認**
   - `blog_posts.csv` にスクレイピング結果が保存されます。

## 📚 Scrapy 初学者向けガイド

### Scrapy とは？

Scrapy は、Python で書かれたオープンソースのウェブスクレイピングフレームワークです。  
以下のような特徴があります：

- **高速で効率的**: 非同期処理により高速なスクレイピングが可能
- **拡張性が高い**: Middleware、Pipeline などの仕組みで柔軟なカスタマイズが可能
- **堅牢な設計**: リトライ、プロキシ、ユーザーエージェントのローテーションなど、堅牢なスクレイピングをサポート

### 基本的なコンポーネント

1. **Spider**
   - スクレイピング対象のURLやデータの抽出方法を定義
   - `parse` メソッドでレスポンスを処理

2. **Item**
   - スクレイピングしたデータの構造を定義（型ヒントのような役割）

3. **Pipeline**
   - スクレイピングしたデータの処理（例: データベース保存、ファイル出力）

4. **Middleware**
   - リクエストやレスポンスの処理をカスタマイズ（例: プロキシ設定、ユーザーエージェントの変更）

### 実装例

#### Spider の基本構造

```python
import scrapy

class BlogSpider(scrapy.Spider):
    name = 'blog_spider'
    start_urls = ['https://example.com']

    def parse(self, response):
        # データの抽出
        yield {
            'title': response.css('h1::text').get(),
            'url': response.url
        }
```

#### Pipeline によるデータ保存

```python
class CsvPipeline:
    def open_spider(self, spider):
        self.file = open('output.csv', 'w')

    def close_spider(self, spider):
        self.file.close()

    def process_item(self, item, spider):
        # データをCSVに書き込み
        return item
```

### 高度なテクニック

- **ミドルウェアの活用**: リクエストヘッダのカスタマイズ、プロキシの設定
- **設定の最適化**: リクエスト間隔、並列処理数の調整
- **デバッグとロギング**: ログレベルの設定、エラーハンドリング

### 注意点

- **robots.txt の遵守**: `ROBOTSTXT_OBEY = True` で設定
- **過剰なリクエストの回避**: `DOWNLOAD_DELAY` でリクエスト間隔を設定
- **法的および倫理的な配慮**: スクレイピング対象の利用規約を確認

---

## 📦 依存関係

- Python 3.7+
- Scrapy 2.0+

詳細は [requirements.txt](file://c:\Users\wyosh\Downloads\WP-plugin\python-scrapy\scrapy_blog_scraper\requirements.txt) を参照。