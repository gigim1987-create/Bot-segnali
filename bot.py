import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
SESSION_STRING = os.getenv("SESSION_STRING", "")

DEST_ID = "@imieisegnali_luigi"
SOURCE_IDS = [
    -1003698744912,
]

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

@client.on(events.NewMessage(chats=SOURCE_IDS))
async def copia(event):
    try:
        await client.send_message(DEST_ID, event.message)
        print(f"Copiato da {event.chat_id}")
    except Exception as e:
        print(f"Errore: {e}")

print("Bot acceso - ascolto tutti i canali...")
client.start()
client.run_until_disconnected()
