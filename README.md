<<<<<<< HEAD
# Dev — Your Personal Study Buddy Telegram Bot

## What this bot does
- ☀️ Sends you a morning wake-up at 7:30 AM with today's study topic
- 📌 Sends a daily LeetCode problem at 8:30 AM with hints
- 💡 Sends one interview tip every afternoon at 1 PM
- 🌙 Evening reminder at 7 PM if you haven't studied yet
- 💼 Weekly job links every Monday (India + Foreign companies)
- 🎮 Buttons to log your study status anytime

---

## STEP 1 — Create your Telegram bot (2 minutes)

1. Open Telegram, search for **@BotFather**
2. Send: `/newbot`
3. Give it a name: `Dev Study Buddy`
4. Give it a username: `dev_study_buddy_yourname_bot`
5. BotFather will give you a **token** like: `7123456789:AAFxxxxxxxxxxxxxxxx`
6. Copy that token — you'll need it next

---

## STEP 2 — Get your Chat ID

1. Open Telegram, search for **@userinfobot**
2. Send any message to it
3. It will reply with your **ID** like: `123456789`
4. Copy that number

---

## STEP 3 — Add your token and chat ID to bot.py

Open `bot.py` and find these two lines near the top:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
YOUR_CHAT_ID = 123456789
```

Replace them:
```python
BOT_TOKEN = "7123456789:AAFxxxxxxxxxxxxxxxx"   # your actual token
YOUR_CHAT_ID = 987654321                        # your actual chat ID
```

---

## STEP 4 — Install Python and dependencies

Make sure Python 3.10+ is installed. Then:

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## STEP 5 — Run the bot on your laptop

```bash
python bot.py
```

You should see: `✅ Dev bot is running!`

Now open Telegram, search for your bot name, and send `/start`

---

## STEP 6 — Run 24/7 for free (so notifications work even when laptop is off)

### Option A: Railway.app (easiest, free)
1. Create account at https://railway.app
2. Click "New Project" → "Deploy from GitHub"
3. Push your bot folder to GitHub first:
   ```bash
   git init
   git add .
   git commit -m "study buddy bot"
   git push origin main
   ```
4. Connect Railway to your GitHub repo
5. Add environment variables in Railway:
   - `BOT_TOKEN` = your token
   - `YOUR_CHAT_ID` = your chat id
6. Railway will keep your bot running 24/7 for free!

### Option B: Keep laptop running
Just run `python bot.py` and don't close the terminal.
Works fine if your laptop is always on.

---

## All bot commands

| Command | What it does |
|---------|-------------|
| `/start` | Main menu with all buttons |
| `/today` | Today's study plan and tasks |
| `/problem` | Get a LeetCode problem with hint |
| `/solved` | Mark a problem as solved (+1 to count) |
| `/tip` | Get an interview tip |
| `/jobs` | See India + foreign job links |
| `/progress` | See your streak, sessions, problems solved |
| `/nextday` | Move to next day of the schedule |

---

## Scheduled notifications (IST times)

| Time | Notification |
|------|-------------|
| 7:30 AM | Morning wake-up + today's topic |
| 8:30 AM | Daily LeetCode problem |
| 1:00 PM | Interview tip of the day |
| 7:00 PM | Evening reminder (if not studied) |
| Monday 9:30 AM | Weekly job links digest |

---

## Customizing the bot

- **Add more topics**: Edit `DAILY_SCHEDULE` in `content.py`
- **Add more LeetCode problems**: Edit `LEETCODE_PROBLEMS` in `content.py`
- **Add more job links**: Edit `INDIA_JOB_LINKS` and `FOREIGN_JOB_LINKS` in `content.py`
- **Change notification times**: Edit the `job_queue.run_daily()` lines in `bot.py`
- **Change buddy's name/personality**: Edit the messages in `BUDDY_RESPONSES` in `content.py`

---

## This project on your resume!

You can add this to your resume as:

**Personal Study Bot (Python, Telegram API)**
- Built a Telegram bot using Python and python-telegram-bot library
- Implemented scheduled job queue for automated daily notifications
- Deployed on Railway.app for 24/7 uptime
- Features: study tracking, LeetCode problem delivery, interview tips, job board integration

This shows: Python, API integration, scheduling, deployment — all skills MNC and foreign companies love!
=======
# AI-Study-Buddy-Telegram-Bot
AI-powered Telegram Study Buddy Bot using Python and Telegram Bot API. Features daily reminders, LeetCode problems, interview tips, job alerts, streak tracking, progress monitoring, and automated notifications with interactive inline buttons. Supports deployment on Railway with dotenv environment management.
>>>>>>> 3422be995b14ccae70eb6eaae1dd63dc0180368c
