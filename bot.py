from telethon import TelegramClient, events

# --- METTI QUI I TUOI DATI ---
API_ID = 30570926
API_HASH = "94bc7719a9bd79bae7e125afce2c380"
DEST_ID = "@imieisegnali_luigi"  # il tuo canale dove devono arrivare i segnali

# Lista dei canali da copiare - aggiungi tutti quelli che vuoi
SOURCE_IDS = [
    -1003698744912,  # Esempio: ELITE di Cedric
]

client = TelegramClient('sessione_luigi', API_ID, API_HASH)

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