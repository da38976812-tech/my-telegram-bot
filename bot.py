from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import ContextTypes

# Hier gibst du deinen Token ein
TOKEN = 'DEIN_TOKEN_HIER'

# Funktion für den /start Befehl
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Die Buttons für das Menü
    keyboard = [
        ['Play Ludo 🎲', 'Play Bingo 1234'],
        ['Deposit 💰', 'Withdraw 💰'],
        ['Transfer ↔️', 'My Profile 👤'],
        ['Transactions 📜', 'Balance 💰']
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        "Hallo! Willkommen bei deinem Bot. Wähle eine Option aus dem Menü:", 
        reply_markup=reply_markup
    )

# Funktion, um auf Klicks zu reagieren
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == 'Play Ludo 🎲':
        await update.message.reply_text('Ludo wird gestartet... (Hier müsstest du deine Spiellogik einbauen)')
    elif text == 'My Profile 👤':
        await update.message.reply_text('Dies ist dein Profil.')
    else:
        await update.message.reply_text(f'Du hast gewählt: {text}')

if __name__ == '__main__':
    # Initialisierung des Bots
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Befehle hinzufügen
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Bot läuft...")
    app.run_polling()
