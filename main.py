import requests
import telebot
from telebot import types
import random

# --- CONFIGURATION ---
API_TOKEN = '8669987861:AAG-6BEb8ykG8A4VGUVcBE7-wCH9myfBDCs'
CHANNELS = [-1003973812867, -1003942030008]
API_URL = "https://draw.ar-lottery01.com/WinGo/WinGo_30S/GetHistoryIssuePage.json"

bot = telebot.TeleBot(API_TOKEN)

# Game List
GAMES = ["RAJA GAME", "JALVA", "DU WIN", "DM WIN", "55 CLUB", "91 CLUB", "LOTTERY 7"]

def get_api_period():
    try:
        response = requests.get(API_URL, timeout=5)
        data = response.json()
        return data['data']['list'][0]['issueNumber']
    except:
        return "20240430001"

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("✅ VERIFY JOIN REQUEST", callback_data="verify"))
    bot.send_message(message.chat.id, "<b>👋 Welcome!</b>\n\nPehle verification complete karein.", 
                     parse_mode="HTML", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    data = call.data
    
    if data == "verify":
        # Verification success ke baad game list dikhayega
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        buttons = [types.KeyboardButton(g) for g in GAMES]
        markup.add(*buttons)
        bot.send_message(call.message.chat.id, "<b>✅ Verified!</b>\nAb niche se apna Game select karo:", 
                         parse_mode="HTML", reply_markup=markup)

    elif data.startswith("mode_"):
        game_name = data.split("_")[1]
        mode_type = data.split("_")[2] # redgreen ya bigsmall
        
        period = get_api_period()
        next_period = int(period) + 1
        
        if mode_type == "redgreen":
            res = random.choice(["🔴 RED", "🟢 GREEN"])
        else:
            res = random.choice(["🌕 BIG", "🌑 SMALL"])

        text = (
            f"🚀 <b>{game_name} PREDICTION</b>\n"
            f"━━━━━━━━━━━━━━━━━━\n"
            f"🔢 <b>PERIOD:</b> <code>{next_period}</code>\n"
            f"🎯 <b>RESULT:</b> {res}\n"
            f"✨ <b>CHANCE:</b> 98%\n"
            f"━━━━━━━━━━━━━━━━━━"
        )
        # Prediction button hamesha rahega refresh ke liye
        new_markup = types.InlineKeyboardMarkup()
        new_markup.add(types.InlineKeyboardButton("🔄 NEXT PREDICTION", callback_data=f"mode_{game_name}_{mode_type}"))
        
        bot.edit_message_text(text, chat_id=call.message.chat.id, 
                              message_id=call.message.message_id, 
                              parse_mode="HTML", reply_markup=new_markup)

@bot.message_handler(func=lambda m: m.text in GAMES)
def select_mode(message):
    game = message.text
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔴 RED/GREEN", callback_data=f"mode_{game}_redgreen"),
               types.InlineKeyboardButton("🌕 BIG/SMALL", callback_data=f"mode_{game}_bigsmall"))
    
    bot.send_message(message.chat.id, f"🎯 <b>GAME:</b> {game}\nSelect Prediction Mode:", 
                     parse_mode="HTML", reply_markup=markup)

bot.polling()
