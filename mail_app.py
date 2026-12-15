import tkinter as tk
from tkinter import messagebox, simpledialog
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import json
import os

# ファイルパスを mail_app.py と同じディレクトリにする
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_FILE = os.path.join(BASE_DIR, "templates.json")

class MailApp:
    def __init__(self, master):
        self.master = master
        master.title("定型メール送信アプリ")
        master.geometry("450x450")
        master.configure(bg="white")

        # SMTP設定
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.sender_email = os.getenv("SMTP_EMAIL", "")
        self.sender_password = os.getenv("SMTP_PASSWORD", "")

        # 受信者Email入力欄（初期値あり・変更可能）
        tk.Label(master, text="送信先メールアドレス", font=("IBM Plex Sans JP", 13), bg="white").pack(pady=(10,0))
        self.recipient_email_var = tk.StringVar()
        self.recipient_entry = tk.Entry(master, textvariable=self.recipient_email_var, font=("IBM Plex Sans JP", 13), bg="white", width=30)
        self.recipient_entry.pack(pady=(0,10))

        # 定型文ロード
        self.templates = self.load_templates()

        # UI構築
        tk.Label(master, text="送信したいメールを選択してください", font=("IBM Plex Sans JP", 17), bg="white").pack(pady=10)

        self.button_frame = tk.Frame(master, bg="white")
        self.button_frame.pack(pady=10, fill="both", expand=True)

        self.render_buttons()

        # 追加ボタン
        add_btn = tk.Button(master, text="定型文を追加", font=("IBM Plex Sans JP", 14), bg="lightblue",
                            command=self.add_template)
        add_btn.pack(pady=10)

    def load_templates(self):
        if os.path.exists(JSON_FILE):
            with open(JSON_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        else:
            # 初期テンプレート
            return {"PCをしている": "", "本を読んでいる": "", "絵を描いている": ""}

    def save_templates(self):
        with open(JSON_FILE, "w", encoding="utf-8") as f:
            json.dump(self.templates, f, ensure_ascii=False, indent=2)

    def render_buttons(self):
        # 既存ボタンをクリア
        for widget in self.button_frame.winfo_children():
            widget.destroy()

        for name, body in self.templates.items():
            frame = tk.Frame(self.button_frame, bg="white")
            frame.pack(pady=5, fill="x", padx=50)

            btn = tk.Button(frame, text=name, font=("IBM Plex Sans JP", 16),
                            bg="white", activebackground="white",
                            command=lambda b=body, n=name: self.send_email(b, n))
            btn.pack(side="left", fill="x", expand=True)

            edit_btn = tk.Button(frame, text="編集", font=("IBM Plex Sans JP", 12),
                                 bg="lightgreen", command=lambda n=name: self.edit_template(n))
            edit_btn.pack(side="left", padx=5)

            del_btn = tk.Button(frame, text="削除", font=("IBM Plex Sans JP", 12),
                                bg="salmon", command=lambda n=name: self.delete_template(n))
            del_btn.pack(side="left")

    def send_email(self, body, template_name):
        try:
            recipient_email = self.recipient_email_var.get().strip()
            if not recipient_email:
                messagebox.showerror("エラー", "送信先メールアドレスを入力してください。")
                return

            if not self.sender_email or not self.sender_password:
                messagebox.showerror("設定が必要です", "SMTP_EMAIL と SMTP_PASSWORD を設定してください。")
                return

            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient_email
            msg['Subject'] = template_name
            msg.attach(MIMEText(body, 'plain'))

            server = smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=30)
            server.starttls()
            server.login(self.sender_email, self.sender_password)
            server.send_message(msg)
            server.quit()

            messagebox.showinfo("成功", f"'{template_name}' を送信しました！")
        except Exception as e:
            messagebox.showerror("エラー", f"メール送信に失敗しました: {e}")

    def add_template(self):
        name = simpledialog.askstring("追加", "ボタン名を入力してください:", parent=self.master)
        if not name:
            return
        if name in self.templates:
            messagebox.showwarning("警告", "同名のテンプレートが既に存在します")
            return
        body = simpledialog.askstring("追加", "定型文を入力してください:", parent=self.master)
        self.templates[name] = body or ""
        self.save_templates()
        self.render_buttons()

    def edit_template(self, name):
        body = simpledialog.askstring("編集", f"'{name}' の定型文を編集してください:", initialvalue=self.templates[name], parent=self.master)
        if body is not None:
            self.templates[name] = body
            self.save_templates()
            self.render_buttons()

    def delete_template(self, name):
        if messagebox.askyesno("確認", f"'{name}' を削除しますか？"):
            del self.templates[name]
            self.save_templates()
            self.render_buttons()

if __name__ == "__main__":
    root = tk.Tk()
    app = MailApp(root)
    root.mainloop()
