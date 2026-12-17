# 定型メール送信アプリ

何度も使う文面を保存しておき、宛先を入れて送るための小さなメールアプリです。文面は画面から編集でき、`templates.json` に保存されます。

## 起動と送信

Python 3.11とTkinterが必要です。

```sh
python mail_app.py
```

送信するには、起動前に環境変数 `SMTP_EMAIL` と `SMTP_PASSWORD` を設定します。初期設定は `smtp.gmail.com:587`（STARTTLS）です。別のサーバーを使う場合は `SMTP_SERVER` と `SMTP_PORT` を指定してください。SMTPでの実送信は未検証です。
