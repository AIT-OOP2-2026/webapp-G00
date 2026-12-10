# アプリ名: Read Log

> アプリ名は、プロジェクトの顔でもあるので、適切な命名を行ってください。

---

概要:
> 概要には、このアプリで何ができるのかを簡潔に書きましょう。

講義内資料サンプルコード

ユーザー、製品、注文のデータ登録を行う簡易アプリケーション

データをデータベース(SQLite)に保管するためのサンプルコードを見せつつ外部ライブラリの使用方法について学ばせるためのサンプルです。
グループワークの際に、このリポジトリを各グループのOrganizationにてforkしてもらい、開発を進めます。

## アピールポイント

この部分に、発表に替わる内容を書きます。
アプリケーション動作のサンプル動画などを貼り付けられると良いです。
※動画の貼り付けは、GIFアニメーションなどでも可です。

## 動作条件: require

> 動作に必要な条件を書いてください。

```bash
python 3.14 or higher

# python lib
Flask==3.1.3
peewee==4.5.3
```

## 使い方: usage

> このリポジトリのアプリを動作させるために行う手順を詳細に書いてください。

```bash
$ python app.py
# Try accessing "http://localhost:8080" in your browser.
```

## 決め事

### ファイル構成

###　ブランチの切り方
- 作業ブランチ feature/K99999-機能名
- README等編集 docs/K99999-readmeとか
- バグ修正　fix/K99999-バグ名

### 内容
- 本を記録する
- 登録内容：ジャンル、タイトル、年齢、性別

### 担当
表示担当（K25045 一覧・トップ画面）
HTML（templates/）:
index.html
order_list.html
product_list.html
user_list.html
ルート処理（routes/）:
order.py、product.py、user.py の中にある 一覧表示（list など） の処理

登録担当（K25043 新規作成・フォーム送信）
HTML（templates/）:
order_add.html
product_add.html
user_add.html
ルート処理（routes/）:
order.py、product.py、user.py の中にある 新規追加（add など、GET表示＋POST登録） の処理

編集担当（K25067 既存データの変更・保存）
HTML（templates/）:
order_edit.html
product_edit.html
user_edit.html
ルート処理（routes/）:
order.py、product.py、user.py の中にある 編集（edit など、GET表示＋POST更新） の処理