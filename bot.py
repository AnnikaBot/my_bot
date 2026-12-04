import telebot
from telebot import types

# تووکنی بۆتەکەی خۆت لێرە دابنە لە نێوان دووانەی کۆمادا
TOKEN = 919052137
bot = telebot.TeleBot(TOKEN)

# یوزەرنەیمی کەناڵەکەی خۆت لێرە دابنە
CHANNEL_USERNAME = '@me_la4a'

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    chat_id = message.chat.id
    check_and_response(chat_id, user_id)

def check_and_response(chat_id, user_id):
    try:
        chat_member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        if chat_member.status in ['member', 'administrator', 'creator']:
            bot.send_message(chat_id, "بەخێر هاتیت! تۆ جۆینی کەناڵەکەت کردووە و ئێستا دەتوانیت بۆتەکە بەکاربهێنیت.")
        else:
            send_join_request(chat_id)
    except Exception as e:
        bot.send_message(chat_id, "تکایە دڵنیابە کە بۆتەکە لە کەناڵەکەتدا بەڕێوەبەرە (Admin)ە.")

def send_join_request(chat_id):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn_channel = types.InlineKeyboardButton("📢 کەناڵی ئێمە", url=f"https://t.me/{CHANNEL_USERNAME.replace('@', '')}")
    btn_check = types.InlineKeyboardButton("🔄 پشکنینی جۆین کردن", callback_data="check_subscription")
    markup.add(btn_channel, btn_check)
    bot.send_message(chat_id, "سڵاو! بۆ بەکارهێنانی ئەم بۆتە، سەرەتا دەبێت جۆینی کەناڵەکەمان بکەیت پاشان کلیک لە پشکنین بکە:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == 'check_subscription')
def callback_inline(call):
    user_id = call.from_user.id
    chat_id = call.message.chat.id
    try:
        chat_member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        if chat_member.status in ['member', 'administrator', 'creator']:
            bot.answer_callback_query(call.id, "سوپاس، تۆ جۆینی کەناڵت کردووە! ✅")
            bot.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text="بەخێر هاتیت! ئێستا دەتوانیت بۆتەکە بەکاربهێنیت.")
        else:
            bot.answer_callback_query(call.id, "تکایە سەرەتا جۆینی کەناڵەکە بکە پاشان کلیک بکە! ❌", show_alert=True)
    except Exception as e:
        bot.answer_callback_query(call.id, "هەڵەیەک ڕوویدا.", show_alert=True)

bot.infinity_polling()
