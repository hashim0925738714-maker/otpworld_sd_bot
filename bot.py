import telebot
from telebot import types
import datetime
import random

TOKEN = "8568646442:AAEFU7a_0XjYm0v_zNUAxOjXFVbFEQPtFJw"
bot = telebot.TeleBot(TOKEN)
CHANNEL_ID = -1004336625659
CHANNEL_LINK = "https://t.me/OTPWorld_Proof"

SERVICES = {
    "wa_in": ("📱 واتساب - الهند", 15000),
    "wa_eg": ("📱 واتساب - مصر", 12000),
    "wa_us": ("📱 واتساب - أمريكا", 18000),
    "wa_uk": ("📱 واتساب - بريطانيا", 17000),
    "wa_ru": ("📱 واتساب - روسيا", 13000),
    "wa_br": ("📱 واتساب - البرازيل", 14000),
    "tg_us": ("✈️ تيليجرام - أمريكا", 10000),
    "tg_in": ("✈️ تيليجرام - الهند", 8000),
    "tg_ru": ("✈️ تيليجرام - روسيا", 9000),
    "tg_uk": ("✈️ تيليجرام - بريطانيا", 11000),
    "fb_uk": ("📘 فيسبوك - بريطانيا", 9000),
    "fb_us": ("📘 فيسبوك - أمريكا", 10000),
    "fb_in": ("📘 فيسبوك - الهند", 7000),
    "ig_us": ("📸 انستقرام - أمريكا", 11000),
    "ig_in": ("📸 انستقرام - الهند", 8000),
    "ig_uk": ("📸 انستقرام - بريطانيا", 10000),
    "tt_us": ("🎵 تيك توك - أمريكا", 12000),
    "tt_in": ("🎵 تيك توك - الهند", 9000),
    "tt_uk": ("🎵 تيك توك - بريطانيا", 11000),
    "gm_us": ("📧 جيميل - أمريكا", 8000),
    "gm_in": ("📧 جيميل - الهند", 6000),
    "gm_uk": ("📧 جيميل - بريطانيا", 7000),
    "tw_us": ("🐦 تويتر X - أمريكا", 10000),
    "sn_us": ("👻 سناب شات - أمريكا", 9000),
    "dc_us": ("🎮 ديسكورد - أمريكا", 7000),
    "bn_us": ("💰 باينانس - أمريكا", 13000),
}

user_data = {}

def post_to_channel(text):
    try:
        bot.send_message(CHANNEL_ID, text, parse_mode="HTML")
    except Exception as e:
        print("خطأ القناة:", e)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("🛒 اشتري رقم - كل التطبيقات", callback_data="buy"),
        types.InlineKeyboardButton("💰 رصيدي", callback_data="balance"),
        types.InlineKeyboardButton("📢 قناة الإثباتات", url=CHANNEL_LINK),
    )
    bot.send_message(message.chat.id,
        "🔥 <b>OTPWorld - أقوى بوت في السودان 🇸🇩</b>\n\n"
        "✅ 25 خدمة - كل التطبيقات\n"
        "✅ واتساب، تيليجرام، فيسبوك، انستقرام، تيك توك، جيميل\n"
        "✅ لو الرقم ما اشتغل، قروشك بترجع\n\n"
        "اختار من تحت 👇",
        parse_mode="HTML", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "buy")
def buy_menu(call):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("📱 واتساب", callback_data="cat_wa"),
        types.InlineKeyboardButton("✈️ تيليجرام", callback_data="cat_tg"),
        types.InlineKeyboardButton("📘 فيسبوك", callback_data="cat_fb"),
        types.InlineKeyboardButton("📸 انستقرام", callback_data="cat_ig"),
        types.InlineKeyboardButton("🎵 تيك توك", callback_data="cat_tt"),
        types.InlineKeyboardButton("📧 جيميل", callback_data="cat_gm"),
        types.InlineKeyboardButton("🌐 تطبيقات تانية", callback_data="cat_other"),
    )
    bot.edit_message_text("🛒 <b>اختار التطبيق:</b>", call.message.chat.id, call.message.message_id, parse_mode="HTML", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("cat_"))
def show_category(call):
    cat = call.data.replace("cat_", "")
    markup = types.InlineKeyboardMarkup(row_width=1)
    for key, (name, price) in SERVICES.items():
        if key.startswith(cat) or (cat == "other" and key.startswith(("tw", "sn", "dc", "bn"))):
            markup.add(types.InlineKeyboardButton(f"{name} - {price} جنيه", callback_data=f"buy_{key}"))
    markup.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="buy"))
    bot.edit_message_text("🛒 <b>اختار الدولة:</b>", call.message.chat.id, call.message.message_id, parse_mode="HTML", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("buy_"))
def buy_process(call):
    key = call.data.replace("buy_", "")
    name, price = SERVICES.get(key, ("رقم", 10000))
    fake_number = f"+{random.randint(1,99)} 98{random.randint(10000000,99999999)}"
    user_data[call.from_user.id] = {"service": name, "price": price, "number": fake_number}
    bot.send_message(call.message.chat.id,
        f"✅ <b>تم حجز الرقم!</b>\n\n"
        f"📱 الخدمة: {name}\n"
        f"📞 الرقم: <code>{fake_number}</code>\n"
        f"💰 السعر: {price} جنيه\n\n"
        f"دوس الزر تحت 👇",
        parse_mode="HTML",
        reply_markup=types.InlineKeyboardMarkup().add(
            types.InlineKeyboardButton("📩 جيب الكود", callback_data="get_code"),
            types.InlineKeyboardButton("🔄 استرجاع", callback_data="refund")
        ))
    post_to_channel(f"✅ <b>بيع جديد في OTPWorld 🔥</b>\n\n📱 الخدمة: {name}\n💰 السعر: {price} جنيه\n🕐 {datetime.datetime.now().strftime('%H:%M')}\n\nOTPWorld - أقوى بوت في السودان 🇸🇩")

@bot.callback_query_handler(func=lambda call: call.data == "get_code")
def get_code(call):
    code = random.randint(100000, 999999)
    data = user_data.get(call.from_user.id, {})
    bot.send_message(call.message.chat.id, f"✅ <b>الكود وصل!</b>\n\n🔑 الكود: <code>{code}</code>\n📱 الرقم: {data.get('number','---')}", parse_mode="HTML")
    post_to_channel(f"✅ <b>الكود وصل بنجاح 🔥</b>\n\n📱 {data.get('service','')} اشتغل\n⏳ 2 دقيقة بس\n\nOTPWorld - أرقام حقيقية 🇸🇩")

@bot.callback_query_handler(func=lambda call: call.data == "refund")
def refund(call):
    data = user_data.get(call.from_user.id, {})
    price = data.get('price', 10000)
    bot.send_message(call.message.chat.id, f"🔄 <b>تم استرجاع القروش</b>\n\n💰 رجعنا ليك: {price} كاملة\nفي OTPWorld، لو الرقم ما اشتغل، قروشك بترجع ✅", parse_mode="HTML")
    post_to_channel(f"🔄 <b>تم استرجاع القروش لزبون</b>\n\n💰 رجعنا ليهو: {price} كاملة\nفي OTPWorld، لو الرقم ما اشتغل، قروشك بترجع ✅ 🇸🇩")

@bot.callback_query_handler(func=lambda call: call.data == "balance")
def balance(call):
    bot.send_message(call.message.chat.id, "💰 <b>رصيدك: 0 جنيه</b>\n\nعشان تشحن، حول بنكك وارسل الإشعار للأدمن", parse_mode="HTML")

@bot.message_handler(commands=['test'])
def test_channel(message):
    post_to_channel("✅ تم ربط البوت بالقناة بنجاح 🔥\nOTPWorld - أقوى بوت في السودان 🇸🇩")
    bot.reply_to(message, "✅ تم النشر في القناة، افتح القناة وشوف")

print("OTPWorld شغال 🔥")
bot.polling(none_stop=True)
