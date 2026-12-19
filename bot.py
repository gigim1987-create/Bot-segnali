import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot attivo")
    def log_message(self, *args):
        pass

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

keep_alive()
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
