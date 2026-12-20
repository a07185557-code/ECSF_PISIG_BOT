import logging
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters
from config import BOT_TOKEN
from handlers.start import start, help_command, menu
from handlers.scanner import scan
from handlers.reports import report
from handlers.admin import stats
from handlers.callbacks import button_handler
from services.database import init_db

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

async def on_startup(app):
    await init_db()
    logger.info("EMON Security Bot started.")

def main():
    if not BOT_TOKEN:
        raise RuntimeError("8293373682:AAEr_QMC6Pz3vY223sZTHL05qQkUeiBr4U8")
    app = Application.builder().token(BOT_TOKEN).post_init(on_startup).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("menu", menu))
    app.add_handler(CommandHandler("scan", scan))
    app.add_handler(CommandHandler("report", report))
    app.add_handler(CommandHandler("stats", stats))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, scan))
    app.run_polling(allowed_updates=["message", "callback_query"])

if __name__ == "__main__":
    main()
