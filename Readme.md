<<<<<<< HEAD
# 🚀 WTS-AI-AGENT  
### Smart WhatsApp Automation System

---

## ⚠️ 🚨 MUST FOLLOW RULES (VERY IMPORTANT)

> ❌ NEVER send more than **10 messages in one run**  
> ⚠️ MAX **50 messages per day** (for normal WhatsApp numbers)  
> 🚫 Overuse = **HIGH RISK OF BAN**

---

## ✨ What This Bot Does

✔ Sends messages in **controlled batches (10 at a time)**  
✔ Waits **25–35 minutes automatically** between batches  
✔ Uses **human-like delays (10–25 sec)**  
✔ Rotates **multiple templates (anti-spam)**  
✔ Saves progress (resume anytime)  
✔ Logs every message (success/failure)

---

                                            ## 📁 Project Structure MUST KEEP IT LIKE THIS
                                            WTS-AI-AGENT/
                                            │
                                            ├── whatsapp_profile/ 🔐 (auto login storage)
                                            ├── contacts.csv 📞 (your contact list)
                                            ├── templates.json 💬 (message templates)
                                            ├── main.py 🧠 (main bot)
                                            ├── progress.json 📊 (auto-generated)
                                            ├── sent_log.csv 📄 (auto-generated)


---

## ⚙️ Setup Guide (Step-by-Step)

                                                ### 🧩 Step 1 — Install Dependencies

                                                ```bash(terminal of vs code)
                                                   click (ctrl + `)
                                                pip install selenium pandas webdriver-manager
📞 Step 2 — Create Contacts File
Create:

contacts.csv
Format:

name,number
Rahul,919000000001
Priya,919000000002


▶️ Step 3 — Run the Bot
python main.py
🔐 Login System
First run → Scan QR code

Next runs → ✅ Auto login

Stored in:

whatsapp_profile/
⏱️ How It Works
Feature	Behavior
Batch Size	10 messages
Delay (per message)	10–25 sec
Delay (per batch)	25–35 mins
Daily Limit	50 users
Templates	Rotating
Resume	From last index
📊 Logs & Tracking
📄 sent_log.csv
name

number

status → sent / failed / skipped

reason

timestamp

📊 progress.json
last_index

messages_sent_today

last_run_date

👉 Ensures resume without duplication

                                                            🔄 Restart / Fresh Start
                                                            To restart everything:

                                                            Delete:

                                                            progress.json
                                                            sent_log.csv
                                                            (Optional reset login):

                                                            whatsapp_profile/
                                                            DO NOT DELETE:

                                                            contacts.csv
                                                            templates.json
                                                            main.py
🧠 Anti-Ban Strategy (Built-in)
✔ Random delays
✔ Template rotation
✔ Batch control
✔ Daily cap
✔ Manual retry

💡 Best Practices
✅ Use real customer contacts
✅ Keep message tone natural
✅ Use multiple templates
❌ Don’t spam aggressively
❌ Don’t reduce delays

🔥 Pro Tips
Run bot 1–2 times/day max

Don’t open WhatsApp Web during execution

Keep templates slightly different

🎯 Status
✔ Rate-limited
✔ Resume-safe
✔ Anti-ban optimized
✔ Template-driven

🚀 Future Upgrades
Multi-number sending

Smart random templates

Emoji variation

GUI dashboard
=======
    ##MOST IMPORTANT RULE# DO NOT AUTOMATE 10+ MESSAGES AT A TIME
    

OPEN THE PYTHON WHATSAPP_BOT.PY

RUNT THIS COMMAND IN TERMINAL
pip install selenium pandas webdriver-manager

WAIT FOR INSTALLATION 

CREATE A CSV NAMED contacts.csv(or use the initialized one)

then run python whatsapp_bot.py

