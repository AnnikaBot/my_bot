import os
from telebot import TeleBot, types

TOKEN = os.environ.get("BOT_TOKEN")
bot = TeleBot(TOKEN)

 group_channels = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
            if message.chat.type == 'private':
                welcome_text = "بەخێربێیت! بۆتی فۆرس جۆین ئامادەیە. بۆ بەستنەوەی کەناڵ لە گروپدا `/setchannel @ناوی_کەناڵ` بنووسە."
                bot.send_message(message.chat.id, welcome_text)

@bot.message_handler(commands=['setchannel'])
def set_channel(message):
        if message.chat.type in ['group', 'supergroup']:
                args = message.text.split()
                            if len(args) > 1:
                        group_channels[message.chat.id] = args[1]
                        bot.reply_to(message, "✅ کەناڵ بە سەرکەوتوویی بۆ ئەم گروپە بەسترایەوە!")
@bot.message_handler(func=lambda message: True, content_types=['text', 'photo', 'video', 'sticker', 'document', 'audio'])
def check_force_join(message):
        if message.chat.type in ['group', 'supergroup']:
                chat_id = message.chat.id
                if chat_id not in group_channels:
                        return
                try:
                                            member = bot.get_chat_member(group_channels[chat_id], message.from_user.id)
                                            if member.status in ['left', 'kicked']:
                                bot.delete_message(chat_id, message.message_id)
                                warning = f"بەخێربێیت بۆ گروپەکەمان✨🩶\n\nسڵاو [{message.from_user.first_name}](tg://user?id={message.from_user.id})\nبۆ ئەوەی بتوانیت لە گروپەکەدا بەشداری بکەیت و نامە بنێریت، پێویستە سەرەتا جۆینی کەناڵەکە بکەیت.\n\n𓂃 تا جۆینی کەناڵ نەکەیت، ناتوانیت چات بکەیت یان بەشداری لە گفتوگۆکان بکەیت.\n\n✦ تکایە کرتە لەسەر لینکی خوارەوە بکە و جۆین ببە:\n{group_channels[chat_id]}"
                                bot.send_message(chat_id, warning, parse_mode="Markdown")
        except:
                        pass
bot.infinity_polling()
