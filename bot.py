from fastapi import FastAPI, Request
from telegram import Bot, Update
from telegram.ext import Dispatcher, CommandHandler
import os

app = FastAPI()

# Replace with your real Telegram bot token
TOKEN = "8796195769:AAGRhHyvOQ5fdxlJo6SU2msaHGDVzMTRkYM"

bot = Bot(token=TOKEN)
dispatcher = Dispatcher(bot, None, use_context=True)

async def start(update, context):
    await update.message.reply_text(
        "Welcome to IQSafeBot! 🚀\nSafer OTC analysis for IQ Option.\nUse /help for commands."
    )

dispatcher.add_handler(CommandHandler("start", start))

@app.post("/webhook")
async def webhook(request: Request):
    update = Update.de_json(await request.json(), bot)
    await dispatcher.process_update(update)
    return {"ok": True}

@app.get("/")
async def root():
    return {"message": "IQSafeBot is running on Cloudflare!"}
