# 環境設定手順

## 1. Python のインストール

- Python がまだインストールされていない場合は、[Python 公式サイト](https://www.python.org/downloads/)から最新の Python をダウンロードし、インストールしてください。
- インストール時に「Add Python to PATH」にチェックを入れてください。

## 2. Poetry のインストール

- Poetry がまだインストールされていない場合は、以下のコマンドで Poetry をインストールしてください。
  ```bash
  pip install poetry
  ```

## 3. Poetry の PATH 設定

- Poetry は `C:\Users\wyosh\AppData\Roaming\Python\Python311\site-packages` にインストールされています。
- 以下のコマンドで Poetry の場所を確認してください。
  ```bash
  pip show poetry
  ```
- Windows の場合、`Scripts` ディレクトリは通常 `C:\Users\<ユーザー名>\AppData\Roaming\Python\Scripts` にあります。
- 以下のコマンドで PATH を追加してください。
  ```bash
  set PATH=%PATH%;C:\Users\<ユーザー名>\AppData\Roaming\Python\Scripts
  ```
- PowerShell の場合、以下のコマンドで PATH を追加してください。
  ```powershell
  $env:PATH += ";C:\Users\<ユーザー名>\AppData\Roaming\Python\Scripts"
  ```
  ※実行できない場合は、
    ```powershell
    # どこにインストールされたのかを確認するコマンド
    pip show poetry
    # 絶対パスを指定して再インストール
  C:\Users\<ユーザー名>\AppData\Roaming\Python\Python311\Scripts\poetry.exe install
  ```

## 4. Poetry の初期化

- 以下のコマンドで Poetry を初期化してください。
  ```bash
  poetry init
  ```

## 5. 依存関係の追加

- 以下のコマンドで Scrapy を依存関係として追加してください。
  ```bash
  poetry add scrapy
  ```

## 6. 仮想環境の有効化

- 以下のコマンドで仮想環境を有効化してください。
  ```bash
  poetry shell
  ```

## 7. 依存関係の解決

- 以下のコマンドで依存関係を解決してください。
  ```bash
  poetry install
  ```

## 8. Git リポジトリの初期化

- 以下のコマンドで Git リポジトリを初期化してください。
  ```bash
  git init
  ```

## 9. ファイルのステージング

- 以下のコマンドで全ファイルをステージングしてください。
  ```bash
  git add .
  ```

## 10. 初回コミット

- 以下のコマンドで初回コミットを行ってください。
  ```bash
  git commit -m "Initial commit"
  ```

## 11. リモートリポジトリの設定

- 以下のコマンドでリモートリポジトリを設定してください。
  ```bash
  git remote add origin <リモートリポジトリのURL>
  ```

## 12. プッシュ

- 以下のコマンドでリモートリポジトリにプッシュしてください。
  ```bash
  git push -u origin master
  ```

# どうしてもpoetryをインストールしてもパスを通してもうまくいかない場合
1. インストールした場所を確認する
2. プロジェクトフォルダーに移動する
3. インストールされた場所の絶対パスを使用して再インストールする
4. 絶対パスを使用して初期化を行う

# poetryのパスを確認する
pip show poetry 
# 絶対パスを確認する（winはappdata/roming/python/配下にいることが多い）
Get-ChildItem -Path C:\Users\<ユーザー名>\AppData\Roaming\Python -Recurse -Name poetry*
# 念のため環境変数を追加する（パスを通す）
$env:PATH += ";C:\Users\<ユーザー名>\AppData\Roaming\Python\Scripts"
# プロジェクトフォルダーに移動し、絶対パスを使用してshellを実行
cd c:\Users\<ユーザー名>\<プロジェクトフォルダー名> && C:\Users\<ユーザー名>\AppData\Roaming\Python\Python311\Scripts\poetry.exe shell