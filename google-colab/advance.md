# Google Colab 上で Scrapy を使用した実運用コード

## 概要

このドキュメントでは、Google Colab 上で Scrapy を使用した実運用コードについて説明します。

## 基本的なスクレイピング

[scraping.py](file:///c%3A/Users/wyosh/Downloads/WP-plugin/python-scrapy/google-colab/scraping.py) には、基本的なスクレイピングのサンプルコードが含まれています。

### 主な機能

- プロダクトハントのHPをクロール
- 今日の人気プロダクトを1位から20位の商品名、フォーラム数、概要、取得日を取得
- NotionDBにデータを追加

### 使用方法

1. Google Colab で [scraping.py](file:///c%3A/Users/wyosh/Downloads/WP-plugin/python-scrapy/google-colab/scraping.py) をアップロード
2. 以下のコマンドを実行して Scrapy をインストール

```bash
!pip install scrapy pandas requests
```

3. 以下のコマンドを実行してスクリプトを実行

```bash
!python scraping.py
```

## 上級テクニック

[advance.py](file:///c%3A/Users/wyosh/Downloads/WP-plugin/python-scrapy/google-colab/advance.py) には、上級テクニックや実用的なテクニック集が含まれています。

### 主な機能

- リクエスト間の遅延設定
- 同時リクエスト数の制御
- robots.txt の遵守
- 抽出データのJSONおよびCSV形式での保存
- NotionDBへのデータ追加

### 使用方法

1. Google Colab で [advance.py](file:///c%3A/Users/wyosh/Downloads/WP-plugin/python-scrapy/google-colab/advance.py) をアップロード
2. 以下のコマンドを実行して Scrapy をインストール

```bash
!pip install scrapy pandas requests
```

3. 以下のコマンドを実行してスクリプトを実行

```bash
!python advance.py
```

## NotionDB へのデータ追加

NotionDB へのデータ追加は、以下の手順で行います。

1. NotionAPIキーを取得
2. NotionDBのIDを取得
3. [scraping.py](file:///c%3A/Users/wyosh/Downloads/WP-plugin/python-scrapy/google-colab/scraping.py) または [advance.py](file:///c%3A/Users/wyosh/Downloads/WP-plugin/python-scrapy/google-colab/advance.py) の `notion_db_id` と `notion_api_key` を修正

## 実運用における注意点

- スクレイピングするWebサイトの利用規約を必ず確認してください。
- 過度なリクエストはサーバーに負荷をかける可能性があるため、適切な遅延を設定してください。
- robots.txt を遵守してください。
- 抽出データの保存形式は、用途に応じてJSONやCSVなど適切な形式を選択してください。
- NotionAPIキーは、Google Colab のシークレット機能を使用して設定してください。