import os
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("8293373682:AAEr_QMC6Pz3vY223sZTHL05qQkUeiBr4U8", "").strip()
ADMIN_IDS = {
    int(x.strip()) for x in os.getenv("8422571304", "").split(",")
    if x.strip().isdigit()
}
DATABASE_PATH = os.getenv("DATABASE_PATH", "database/bot.db")
