import os
import time
from dotenv import load_dotenv
from telethon import TelegramClient, events

load_dotenv()

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")

client = TelegramClient("session", api_id, api_hash)

AUTO_REPLY = "Asalomu alaykum, men hozir online emasman. Sizning xabaringizni ko'rishim bilanoq javob beraman."

cooldown = {}

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    if not event.is_private:
        return

    user_id = event.sender_id
    now = time.time()

    # spam bo'lmasligi uchun 1 soat cooldown
    if user_id in cooldown and now - cooldown[user_id] < 3600:
        return

    await event.reply(AUTO_REPLY)
    cooldown[user_id] = now

print("Auto reply ishlayapti...")

client.start()
client.run_until_disconnected()