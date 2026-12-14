import smtplib
import random
import time
import threading
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

SMTP_SERVERS = [{"host": "smtp.gmail.com", "port": 587}]
SENDER_ACCOUNTS = [{"email": "akunlo@gmail.com", "password": "app_password_lo_disini"}]
SUBJECTS = ["Pemberitahuan Penting", "Update Sistem"]
BODIES = ["Harap periksa informasi terbaru.", "Ada aktivitas mencurigakan."]
DELAY_MIN = 2
DELAY_MAX = 5

class SpamApp(App):
    def build(self):
        self.title = "NexusSpamer: ALL-IN-ONE"
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        layout.add_widget(Label(text="Target Emails (pisahkan dengan koma):", size_hint_y=None, height=30))
        self.target_input = TextInput(text="target1@gmail.com, target2@gmail.com", multiline=False, size_hint_y=None, height=40)
        layout.add_widget(self.target_input)
        
        self.btn_start = Button(text="MULAI SPAM", size_hint_y=None, height=50, background_color=(1, 0, 0, 1))
        self.btn_start.bind(on_press=self.start_spam)
        layout.add_widget(self.btn_start)
        
        self.scroll = ScrollView()
        self.log_label = Label(text="Log:\n", size_hint_y=None, halign="left", valign="top")
        self.log_label.bind(texture_size=self.log_label.setter('size'))
        self.scroll.add_widget(self.log_label)
        layout.add_widget(self.scroll)
        
        return layout

    def log(self, message):
        self.log_label.text += f"{message}\n"

    def start_spam(self, instance):
        self.btn_start.disabled = True
        targets = [t.strip() for t in self.target_input.text.split(",") if t.strip()]
        threading.Thread(target=self.run_spam, args=(targets,)).start()

    def run_spam(self, targets):
        self.log(f"Memulai spam ke {len(targets)} target...")
        for account in SENDER_ACCOUNTS:
            for target in targets:
                try:
                    smtp = smtplib.SMTP(SMTP_SERVERS[0]["host"], SMTP_SERVERS[0]["port"], timeout=15)
                    smtp.starttls()
                    smtp.login(account["email"], account["password"])
                    
                    msg = MIMEMultipart()
                    msg["From"] = account["email"]
                    msg["To"] = target
                    msg["Subject"] = Header(random.choice(SUBJECTS), "utf-8")
                    msg.attach(MIMEText(random.choice(BODIES), "plain", "utf-8"))
                    
                    smtp.sendmail(account["email"], target, msg.as_string())
                    smtp.quit()
                    
                    self.log(f"[+] Sukses ke {target}")
                    time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))
                except Exception as e:
                    self.log(f"[-] Gagal ke {target}: {str(e)}")
        self.log("[*] Selesai.")
        self.btn_start.disabled = False

if __name__ == "__main__":
    SpamApp().run()
