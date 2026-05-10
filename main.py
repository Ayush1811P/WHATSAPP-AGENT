import os
import pandas as pd
import time
import json
import random
import urllib.parse
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# =========================
# CONFIG
# =========================
BATCH_SIZE = 10
DAILY_LIMIT = 50

# =========================
# PATH SETUP
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TEMPLATE_FILE = os.path.join(BASE_DIR, "templates.json")
PROGRESS_FILE = os.path.join(BASE_DIR, "progress.json")
LOG_FILE = os.path.join(BASE_DIR, "sent_log.csv")
PROFILE_PATH = os.path.join(BASE_DIR, "whatsapp_profile")

# =========================
# FILE SELECTOR
# =========================
def get_data_file():
    files = []

    for f in os.listdir(BASE_DIR):
        if f.startswith("_"):
            continue
        if f.endswith(".json"):
            continue
        if f in ["progress.json", "sent_log.csv", "templates.json"]:
            continue

        if f.endswith(".csv") or f.endswith(".xlsx"):
            files.append(f)

    if not files:
        print("❌ No CSV or Excel files found!")
        exit()

    while True:
        print("\n📂 Select your data file:\n")

        for i, file in enumerate(files, 1):
            print(f"{i}. {file}")

        try:
            choice = int(input("\nEnter file number: ").strip())

            if 1 <= choice <= len(files):
                selected_file = files[choice - 1]
                print(f"\n✅ Selected: {selected_file}\n")
                return os.path.join(BASE_DIR, selected_file)
            else:
                print("❌ Invalid number, try again.\n")

        except:
            print("❌ Please enter a valid number.\n")

# =========================
# LOAD DATA FILE
# =========================
file_path = get_data_file()

if file_path.endswith(".csv"):
    df = pd.read_csv(file_path)
else:
    df = pd.read_excel(file_path)

# Clean column names
df.columns = df.columns.str.strip().str.lower()

print("Detected columns:", df.columns.tolist())

# Validate columns
if "name" not in df.columns or "number" not in df.columns:
    print("❌ File must contain 'name' and 'number' columns.")
    input("Press Enter to exit...")
    exit()

# =========================
# LOAD TEMPLATES
# =========================
with open(TEMPLATE_FILE, "r", encoding="utf-8") as f:
    templates = json.load(f)

# =========================
# LOAD PROGRESS
# =========================
if os.path.exists(PROGRESS_FILE):
    with open(PROGRESS_FILE, "r") as f:
        progress = json.load(f)
else:
    progress = {
        "last_index": 0,
        "messages_sent_today": 0,
        "last_run_date": str(datetime.now().date())
    }

# Reset daily
today = str(datetime.now().date())
if progress["last_run_date"] != today:
    progress["messages_sent_today"] = 0
    progress["last_run_date"] = today

# =========================
# SAVE FUNCTIONS
# =========================
def save_progress():
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f)

def log_entry(row, status, reason):
    data = row.to_dict()
    data["status"] = status
    data["reason"] = reason
    data["timestamp"] = datetime.now()

    df_log = pd.DataFrame([data])

    if not os.path.exists(LOG_FILE):
        df_log.to_csv(LOG_FILE, index=False)
    else:
        df_log.to_csv(LOG_FILE, mode='a', header=False, index=False)

# =========================
# COUNTDOWN
# =========================
def countdown(seconds):
    while seconds > 0:
        hrs = seconds // 3600
        mins = (seconds % 3600) // 60
        secs = seconds % 60
        print(f"Next batch in: {hrs:02}:{mins:02}:{secs:02}", end="\r")
        time.sleep(1)
        seconds -= 1
    print()

# =========================
# BROWSER SETUP
# =========================
options = Options()

options.add_argument(f"user-data-dir={PROFILE_PATH}")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--remote-debugging-port=9222")
options.add_argument("--start-maximized")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

# =========================
# OPEN WHATSAPP
# =========================
driver.get("https://web.whatsapp.com")

print("Waiting for WhatsApp login...")

while True:
    try:
        driver.find_element(By.XPATH, '//div[@id="pane-side"]')
        print("✅ WhatsApp Loaded")
        break
    except:
        time.sleep(2)

# =========================
# MAIN LOOP
# =========================
index = progress["last_index"]

while index < len(df):

    if progress["messages_sent_today"] >= DAILY_LIMIT:
        print("🚫 Daily limit reached (50).")
        break

    batch_count = 0

    while batch_count < BATCH_SIZE and index < len(df):

        row = df.iloc[index]
        name = str(row["name"])
        number = str(row["number"])

        template = templates[index % len(templates)]["message"]
        message = template.format(name=name)
        encoded_message = urllib.parse.quote(message)

        print(f"\nSending to {name}")

        try:
            driver.get(f"https://web.whatsapp.com/send?phone={number}&text={encoded_message}")

            wait = WebDriverWait(driver, 40)
            message_box = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, '//div[@contenteditable="true"]')
                )
            )

            time.sleep(random.randint(2, 5))
            message_box.send_keys(Keys.ENTER)

            print(f"✅ Sent to {name}")
            log_entry(row, "sent", "")

        except Exception as e:
            print(f"❌ Failed for {name}: {e}")
            log_entry(row, "failed", str(e))

            print(f"Retrying {name} in 10 seconds...")
            time.sleep(10)
            choice = input("Y = retry / N = skip: ").lower()

            if choice == "y":
                continue
            else:
                log_entry(row, "skipped", "manual")

        index += 1
        batch_count += 1
        progress["messages_sent_today"] += 1
        progress["last_index"] = index
        save_progress()

        delay = random.randint(10, 25)
        print(f"Waiting {delay}s...")
        time.sleep(delay)

    if index < len(df):
        wait_time = random.randint(1500, 2100)
        countdown(wait_time)

print("\n🎉 Done!")
driver.quit()