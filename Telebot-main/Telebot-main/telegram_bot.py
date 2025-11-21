from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram.constants import ParseMode
import os
import core_logic

# --- CONFIGURATION ---
# The token is loaded from environment variables
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

# --- COMMAND HANDLERS ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Hello! I'm your Prodigal AI Bot.\nType /help to see commands.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "📋 *Available Commands:*\n"
        "/getmonthlyreport <startup> - Get report summary & document link.\n"
        "/checkcompliance <startup> <username> - Check status & get document link.\n"
        "/refreshdata - Force a refresh of the data from S3."
    )
    await update.message.reply_text(help_text, parse_mode=ParseMode.MARKDOWN)

async def refresh_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Forces a refetch of data from S3."""
    core_logic.get_s3_data(force_refresh=True)
    await update.message.reply_text("🔄 Data has been refreshed from S3.")

async def get_monthly_report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 1:
        await update.message.reply_text("❗ Usage: /getmonthlyreport <startup_name>")
        return
    
    response_text, url = core_logic.get_monthly_report_data(context.args[0])
    
    if url:
        response_text += f"\n\n📎 [Download Report]({url})"
        
    await update.message.reply_text(response_text, parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True)

async def check_compliance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 2:
        await update.message.reply_text("❗ Usage: /checkcompliance <startup_name> <username>")
        return
    
    status_message, url = core_logic.check_compliance_logic(context.args[0], context.args[1])
    
    if url:
        status_message += f"\n\n📎 [Download Compliance Document]({url})"

    await update.message.reply_text(status_message, parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True)

def run_bot():
    """Initializes and runs the Telegram bot."""
    if not TOKEN:
        print("🚨 CRITICAL: TELEGRAM_BOT_TOKEN not found. Make sure it's set as an environment variable.")
        return
        
    print("🚀 Initializing Telegram Bot...")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("refreshdata", refresh_data))
    app.add_handler(CommandHandler("getmonthlyreport", get_monthly_report))
    app.add_handler(CommandHandler("checkcompliance", check_compliance))

    print("✅ Telegram Bot is running...")
    app.run_polling()
