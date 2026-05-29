import logging
import random
from datetime import time
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ContextTypes, MessageHandler, filters
)
from content import (
    DAILY_SCHEDULE, LEETCODE_PROBLEMS, INTERVIEW_TIPS,
    INDIA_JOB_LINKS, FOREIGN_JOB_LINKS, MORNING_MESSAGES,
    EVENING_MESSAGES, BUDDY_RESPONSES
)
import os
from dotenv import load_dotenv
load_dotenv()

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

# ── Replace with your actual token from @BotFather ──────────────────
BOT_TOKEN = os.getenv("BOT_TOKEN")
# ── Your Telegram user ID (get it from @userinfobot) ─────────────────
YOUR_CHAT_ID = os.getenv("MY_CHAT_ID")
# ─────────────────────────────────────────────────────────────────────

study_state = {
    "started": False,
    "day": 1,
    "streak": 0,
    "problems_solved": 0,
    "sessions_done": 0,
}


# ── /start ────────────────────────────────────────────────────────────
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("✅ I'm starting study!", callback_data="started")],
        [InlineKeyboardButton("💻 I'm coding now", callback_data="coding")],

        [InlineKeyboardButton("🤔 I'm stuck", callback_data="stuck")],
        [InlineKeyboardButton("✔️ Done for today!", callback_data="done")],
        [InlineKeyboardButton("☕ Taking a break", callback_data="break")],
        [InlineKeyboardButton("📊 My progress", callback_data="progress")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🎉 *Machan! Your study buddy is live!*\n\n"
        "I'll send you:\n"
        "• ☀️ Morning wake-up + today's topic\n"
        "• 📌 Daily LeetCode problem\n"
        "• 🌙 Evening reminder if you haven't studied\n"
        "• 💡 One interview tip daily\n"
        "• 💼 Weekly job links (India + foreign)\n\n"
        "Use the buttons below anytime to update me!",
        parse_mode="Markdown",
        reply_markup=reply_markup,
    )


# ── Button callbacks ──────────────────────────────────────────────────
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "started":
        study_state["started"] = True
        msg = random.choice(BUDDY_RESPONSES["start"])
        await query.message.reply_text(f"💪 {msg}")

    elif data == "coding":
        msg = random.choice(BUDDY_RESPONSES["coding"])
        await query.message.reply_text(f"👨‍💻 {msg}")

    elif data == "stuck":
        day = study_state["day"]
        topic = DAILY_SCHEDULE.get(day, {}).get("topic", "today's topic")
        msg = random.choice(BUDDY_RESPONSES["stuck"])
        await query.message.reply_text(
            f"🤔 {msg}\n\n"
            f"📌 *Hint for {topic}:*\n"
            f"1. Read the problem again slowly\n"
            f"2. Draw it on paper\n"
            f"3. Try with a small example first\n"
            f"4. Think: can a hashmap help here?\n\n"
            f"Type /hint for a specific hint!",
            parse_mode="Markdown",
        )

    elif data == "done":
        study_state["sessions_done"] += 1
        study_state["streak"] += 1
        study_state["started"] = False
        msg = random.choice(BUDDY_RESPONSES["done"])
        await query.message.reply_text(
            f"🎉 {msg}\n\n"
            f"📈 *Your stats:*\n"
            f"🔥 Streak: {study_state['streak']} days\n"
            f"✅ Sessions done: {study_state['sessions_done']}\n"
            f"🧠 Problems solved: {study_state['problems_solved']}\n\n"
            f"Before sleeping — write 3 things you learned today!",
            parse_mode="Markdown",
        )

    elif data == "break":
        msg = random.choice(BUDDY_RESPONSES["break"])
        await query.message.reply_text(f"☕ {msg}")

    elif data == "progress":
        await show_progress(query)

    elif data == "india_jobs":
        await send_india_jobs(query.message)

    elif data == "foreign_jobs":
        await send_foreign_jobs(query.message)

    elif data == "tip":
        await send_tip(query.message)

    elif data == "leetcode":
        await send_leetcode(query.message)


# ── /problem ──────────────────────────────────────────────────────────
async def problem_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_leetcode(update.message)


async def send_leetcode(message):
    day = study_state["day"]
    week = (day - 1) // 7 + 1
    problems = LEETCODE_PROBLEMS.get(week, LEETCODE_PROBLEMS[1])
    p = random.choice(problems)
    keyboard = [[InlineKeyboardButton("✅ Solved it!", callback_data="solved")]]
    await message.reply_text(
        f"📌 *Today's LeetCode Problem*\n\n"
        f"*{p['name']}* (#{p['number']})\n"
        f"Difficulty: {p['difficulty']}\n"
        f"Pattern: `{p['pattern']}`\n\n"
        f"💡 *Hint:* {p['hint']}\n\n"
        f"🔗 [Solve on LeetCode]({p['url']})\n"
        f"📺 [NeetCode Solution](https://neetcode.io/practice)",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
        disable_web_page_preview=True,
    )


# ── /solved ───────────────────────────────────────────────────────────
async def solved_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    study_state["problems_solved"] += 1
    n = study_state["problems_solved"]
    msgs = [
        f"AYOOO! Problem #{n} done! You're getting sharper da!",
        f"Yes! #{n} solved! Each problem = one step closer to that MNC job!",
        f"Look at you go! #{n} problems and counting. Keep it up machan!",
    ]
    await update.message.reply_text(f"🏆 {random.choice(msgs)}\n\n"
                                    f"Total solved: *{n} problems* 🎯", parse_mode="Markdown")


# ── /tip ──────────────────────────────────────────────────────────────
async def tip_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_tip(update.message)


async def send_tip(message):
    tip = random.choice(INTERVIEW_TIPS)
    await message.reply_text(
        f"💡 *Interview Tip of the Day*\n\n"
        f"*{tip['title']}*\n\n"
        f"{tip['detail']}\n\n"
        f"📌 Category: `{tip['category']}`",
        parse_mode="Markdown",
    )


# ── /jobs ─────────────────────────────────────────────────────────────
async def jobs_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🇮🇳 India MNC Jobs", callback_data="india_jobs")],
        [InlineKeyboardButton("🌍 Foreign / Remote Jobs", callback_data="foreign_jobs")],
    ]
    await update.message.reply_text(
        "💼 *Which jobs do you want?*",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def send_india_jobs(message):
    jobs_text = "🇮🇳 *Top India MNC Job Links This Week*\n\n"
    for j in INDIA_JOB_LINKS:
        jobs_text += f"🏢 *{j['company']}*\n"
        jobs_text += f"Role: {j['role']}\n"
        jobs_text += f"🔗 [Apply Here]({j['url']})\n\n"
    jobs_text += "💡 Tip: Apply with a referral if possible — 80% of hires happen through referrals!"
    await message.reply_text(jobs_text, parse_mode="Markdown", disable_web_page_preview=True)


async def send_foreign_jobs(message):
    jobs_text = "🌍 *Foreign / Remote Job Links This Week*\n\n"
    for j in FOREIGN_JOB_LINKS:
        jobs_text += f"🌐 *{j['company']}*\n"
        jobs_text += f"Role: {j['role']} | 💰 {j['salary']}\n"
        jobs_text += f"🔗 [Apply Here]({j['url']})\n\n"
    jobs_text += (
        "✅ *How to get selected in foreign companies:*\n"
        "1. Apply directly on company website\n"
        "2. Message Indian employees at that company on LinkedIn for referral\n"
        "3. Rounds: Coding → System Design → Behavioral → HR\n"
        "4. Think out loud while coding — they want to hear your thought process!\n"
        "5. For remote: salary paid in USD via Deel/Wise 💵"
    )
    await message.reply_text(jobs_text, parse_mode="Markdown", disable_web_page_preview=True)


# ── /today ────────────────────────────────────────────────────────────
async def today_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    day = study_state["day"]
    schedule = DAILY_SCHEDULE.get(day, {"topic": "Python basics", "tasks": ["Study and practice!"], "duration": "2.5 hours"})
    tasks_text = "\n".join([f"  • {t}" for t in schedule["tasks"]])
    await update.message.reply_text(
        f"📅 *Day {day} — Study Plan*\n\n"
        f"📌 *Topic:* {schedule['topic']}\n"
        f"⏱ *Duration:* {schedule['duration']}\n\n"
        f"✅ *Tasks:*\n{tasks_text}\n\n"
        f"💪 You got this machan! One day at a time.",
        parse_mode="Markdown",
    )


# ── /progress ─────────────────────────────────────────────────────────
async def progress_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_progress_msg(update.message)


async def show_progress(query):
    await show_progress_msg(query.message)


async def show_progress_msg(message):
    streak = study_state["streak"]
    sessions = study_state["sessions_done"]
    problems = study_state["problems_solved"]
    day = study_state["day"]
    total_days = 90
    percent = round((day / total_days) * 100)
    bar_filled = round(percent / 5)
    bar = "█" * bar_filled + "░" * (20 - bar_filled)
    await message.reply_text(
        f"📊 *Your Progress*\n\n"
        f"📅 Day: {day} / {total_days}\n"
        f"[{bar}] {percent}%\n\n"
        f"🔥 Streak: {streak} days\n"
        f"✅ Sessions: {sessions}\n"
        f"🧠 Problems solved: {problems}\n\n"
        f"{'🚀 Crushing it machan! Keep going!' if streak >= 5 else '💪 Build that streak — consistency wins!'}\n\n"
        f"3 months = MNC job + possible foreign company 🌍",
        parse_mode="Markdown",
    )


# ── /nextday ──────────────────────────────────────────────────────────
async def nextday_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    study_state["day"] = min(study_state["day"] + 1, 90)
    await update.message.reply_text(
        f"✅ Day {study_state['day'] - 1} completed! Now on Day {study_state['day']}.\n"
        f"Type /today to see today's plan!",
    )


# ── Scheduled jobs ─────────────────────────────────────────────────────
async def morning_reminder(context: ContextTypes.DEFAULT_TYPE):
    day = study_state["day"]
    schedule = DAILY_SCHEDULE.get(day, {"topic": "Python + DSA", "tasks": [], "duration": "2.5 hours"})
    msg = random.choice(MORNING_MESSAGES)
    keyboard = [
        [InlineKeyboardButton("✅ Starting now!", callback_data="started")],
        [InlineKeyboardButton("📌 Today's LeetCode", callback_data="leetcode")],
        [InlineKeyboardButton("💡 Interview tip", callback_data="tip")],
    ]
    await context.bot.send_message(
        chat_id=YOUR_CHAT_ID,
        text=(
            f"☀️ *Good Morning Machan!*\n\n"
            f"{msg}\n\n"
            f"📅 *Day {day} Plan:* {schedule['topic']}\n"
            f"⏱ Target: {schedule['duration']}\n\n"
            f"Remember: Every day you study = one step closer to that foreign company! 🌍"
        ),
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def evening_reminder(context: ContextTypes.DEFAULT_TYPE):
    if not study_state["started"] and study_state["sessions_done"] == 0:
        msg = random.choice(EVENING_MESSAGES)
        keyboard = [
            [InlineKeyboardButton("✅ Starting NOW!", callback_data="started")],
            [InlineKeyboardButton("📊 My progress", callback_data="progress")],
        ]
        await context.bot.send_message(
            chat_id=YOUR_CHAT_ID,
            text=(
                f"🌙 *Evening Check-in*\n\n"
                f"{msg}\n\n"
                f"Even 1 hour is better than 0 da. Open that laptop now!"
            ),
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )


async def daily_problem(context: ContextTypes.DEFAULT_TYPE):
    day = study_state["day"]
    week = (day - 1) // 7 + 1
    problems = LEETCODE_PROBLEMS.get(week, LEETCODE_PROBLEMS[1])
    p = random.choice(problems)
    await context.bot.send_message(
        chat_id=YOUR_CHAT_ID,
        text=(
            f"🧠 *Daily LeetCode Challenge*\n\n"
            f"*{p['name']}* (#{p['number']})\n"
            f"Difficulty: {p['difficulty']} | Pattern: `{p['pattern']}`\n\n"
            f"💡 Hint: {p['hint']}\n\n"
            f"🔗 [Open Problem]({p['url']})\n\n"
            f"Once done, type /solved to log it! 🏆"
        ),
        parse_mode="Markdown",
        disable_web_page_preview=True,
    )


async def weekly_jobs(context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=YOUR_CHAT_ID,
        text=(
            "💼 *Weekly Job Digest!*\n\n"
            "New job links are ready for you!\n"
            "Type /jobs to see this week's India + foreign openings 🚀"
        ),
        parse_mode="Markdown",
    )


async def daily_tip(context: ContextTypes.DEFAULT_TYPE):
    tip = random.choice(INTERVIEW_TIPS)
    await context.bot.send_message(
        chat_id=YOUR_CHAT_ID,
        text=(
            f"💡 *Daily Interview Tip*\n\n"
            f"*{tip['title']}*\n\n"
            f"{tip['detail']}\n\n"
            f"Category: `{tip['category']}`"
        ),
        parse_mode="Markdown",
    )


# ── Echo for unrecognized messages ────────────────────────────────────
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if any(w in text for w in ["stuck", "help", "confused", "don't understand", "dont understand"]):
        await update.message.reply_text(
            "🤔 Stuck ah? Tell me exactly which topic or problem!\n\n"
            "Or type /today to see today's plan and /problem for a hint on the LeetCode problem."
        )
    elif any(w in text for w in ["job", "jobs", "apply", "hire"]):
        await jobs_command(update, context)
    elif any(w in text for w in ["tip", "trick", "interview"]):
        await tip_command(update, context)
    else:
        await update.message.reply_text(
            "Machan use these commands:\n"
            "/start — Main menu\n"
            "/today — Today's study plan\n"
            "/problem — Get a LeetCode problem\n"
            "/solved — Mark problem as solved\n"
            "/tip — Get an interview tip\n"
            "/jobs — See job links\n"
            "/progress — Your stats\n"
            "/nextday — Move to next day"
        )


# ── Main ──────────────────────────────────────────────────────────────
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("today", today_command))
    app.add_handler(CommandHandler("problem", problem_command))
    app.add_handler(CommandHandler("solved", solved_command))
    app.add_handler(CommandHandler("tip", tip_command))
    app.add_handler(CommandHandler("jobs", jobs_command))
    app.add_handler(CommandHandler("progress", progress_command))
    app.add_handler(CommandHandler("nextday", nextday_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Scheduled notifications (IST = UTC+5:30)
    job_queue = app.job_queue
    job_queue.run_daily(morning_reminder, time=time(2, 0))   # 7:30 AM IST
    job_queue.run_daily(daily_problem,    time=time(3, 0))   # 8:30 AM IST
    job_queue.run_daily(daily_tip,        time=time(7, 30))  # 1:00 PM IST
    job_queue.run_daily(evening_reminder, time=time(13, 30)) # 7:00 PM IST
    # job_queue.run_weekly(weekly_jobs,     time=time(4, 0), days=(0,))  # Mon 9:30 AM IST
    job_queue.run_daily(weekly_jobs, time=time(4, 0))

    print("✅ Dev bot is running! Press Ctrl+C to stop.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
