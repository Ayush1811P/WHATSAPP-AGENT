<<<<<<< HEAD
import os
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# =========================
# PATH FIX (IMPORTANT)
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

csv_path = os.path.join(BASE_DIR, "contacts.csv")
profile_path = os.path.join(BASE_DIR, "whatsapp_profile")

# Load CSV
df = pd.read_csv(csv_path)

print("✅ CSV Loaded:", len(df), "contacts")

# =========================
# CHROME SETUP (PERSISTENT LOGIN)
# =========================

options = Options()

# 🔥 This keeps you logged in (no QR every time)
options.add_argument(f"user-data-dir={profile_path}")

# Optional stability flags
options.add_argument("--start-maximized")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

# Auto driver install
service = Service(ChromeDriverManager().install())

driver = webdriver.Chrome(service=service, options=options)

# =========================
# OPEN WHATSAPP
# =========================

driver.get("https://web.whatsapp.com")

print("Waiting for WhatsApp login...")

input("👉 First time: Scan QR | Next time: auto login\nPress Enter when ready...")

print("✅ WhatsApp Ready!")
=======
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service = Service("chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://web.whatsapp.com")

input("Scan QR and press Enter...")
>>>>>>> 99ef3dc0f176a22ea5e3e038adce2f69eb152a58
