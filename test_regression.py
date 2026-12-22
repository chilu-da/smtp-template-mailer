import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
import mail_app

class MailTests(unittest.TestCase):
    def setUp(self):
        self.app=mail_app.MailApp.__new__(mail_app.MailApp)
        self.app.recipient_email_var=Mock(get=Mock(return_value='receiver@example.test'))
        self.app.sender_email='sender@example.test'
        self.app.sender_password='test-only'
        self.app.smtp_server='smtp.example.test'
        self.app.smtp_port=587
    def test_template_round_trip(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(mail_app,'JSON_FILE',str(Path(temp)/'templates.json')):
            self.app.templates={'挨拶':'こんにちは'}
            self.app.save_templates()
            self.assertEqual(self.app.load_templates(),self.app.templates)
    def test_send_uses_tls_and_correct_message(self):
        with patch.object(mail_app.smtplib,'SMTP') as smtp, patch.object(mail_app,'messagebox'):
            self.app.send_email('hello','subject')
            client=smtp.return_value
            client.starttls.assert_called_once()
            client.login.assert_called_once_with('sender@example.test','test-only')
            msg=client.send_message.call_args.args[0]
            self.assertEqual(msg['To'],'receiver@example.test')
            self.assertEqual(msg['Subject'],'subject')
            self.assertEqual(msg.get_payload()[0].get_payload(decode=True),b'hello')
            client.quit.assert_called_once()
    def test_missing_recipient_never_connects(self):
        self.app.recipient_email_var.get.return_value=''
        with patch.object(mail_app.smtplib,'SMTP') as smtp, patch.object(mail_app,'messagebox') as dialog:
            self.app.send_email('hello','subject')
            smtp.assert_not_called()
            dialog.showerror.assert_called_once()
