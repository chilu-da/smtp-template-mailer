# 定型メール送信アプリ

定型文の編集・保存と、入力した宛先へのSMTP送信を行うTkinterアプリです。

## 制作状況

開発版。定型文の管理を実装済み。SMTP接続と実送信は未検証です。

## 動作環境

Python 3.11 と Tkinter。Linuxで必要な場合はディストリビューションの Tkinter パッケージも導入してください。 実際に送信する場合はSTARTTLS対応のSMTPサーバーと自分の認証情報を設定します。

## 実行方法

環境変数 `SMTP_EMAIL`、`SMTP_PASSWORD` を設定して `python mail_app.py` を実行します。`SMTP_SERVER` の既定値は `smtp.gmail.com`、`SMTP_PORT` の既定値は `587` です。宛先は画面で入力します。

## 制約と残作業

認証情報を設定すると実際にメール送信が発生します。テンプレートは実行フォルダ内の templates.json に保存されます。
