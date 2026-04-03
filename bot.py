import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "حط_التوكن_هنا"
ADMIN_ID = 123456789  # حط ايديك هنا

bot = telebot.TeleBot(TOKEN)

# 📦 المنتجات
products = {
    "1": {"name": "🔥 شدات ببجي 60 UC", "price": "50 جنيه"},
    "2": {"name": "💎 جواهر فري فاير 110", "price": "30 جنيه"},
    "3": {"name": "⭐ 50 نجمة تلجرام", "price": "10 جنيه"}
}

# 🟢 /start
@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton("🛒 المنتجات", callback_data="products"),
        InlineKeyboardButton("📞 الدعم", url="https://t.me/username")
    )
    bot.send_message(message.chat.id, "👑 مرحبًا بيك في المتجر", reply_markup=markup)

# 📦 عرض المنتجات
@bot.callback_query_handler(func=lambda call: call.data == "products")
def show_products(call):
    markup = InlineKeyboardMarkup()
    
    for pid, p in products.items():
        markup.add(InlineKeyboardButton(
            f"{p['name']} - {p['price']}",
            callback_data=f"view_{pid}"
        ))
    
    bot.edit_message_text("📦 اختر منتج:", call.message.chat.id, call.message.message_id, reply_markup=markup)

# 👁 عرض المنتج
@bot.callback_query_handler(func=lambda call: call.data.startswith("view_"))
def view_product(call):
    pid = call.data.split("_")[1]
    product = products[pid]

    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton("🛒 شراء", callback_data=f"buy_{pid}"),
        InlineKeyboardButton("🔙 رجوع", callback_data="products")
    )

    text = f"""
📦 المنتج: {product['name']}
💰 السعر: {product['price']}

اضغط شراء لإتمام الطلب
"""
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=markup)

# 🛒 تأكيد الشراء
@bot.callback_query_handler(func=lambda call: call.data.startswith("buy_"))
def confirm_buy(call):
    pid = call.data.split("_")[1]
    product = products[pid]

    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton("✅ تأكيد الطلب", callback_data=f"confirm_{pid}"),
        InlineKeyboardButton("❌ إلغاء", callback_data="products")
    )

    bot.edit_message_text(
        f"⚠️ تأكيد شراء:\n\n{product['name']}\n💰 {product['price']}",
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup
    )

# ✅ تنفيذ الطلب
@bot.callback_query_handler(func=lambda call: call.data.startswith("confirm_"))
def done_order(call):
    pid = call.data.split("_")[1]
    product = products[pid]

    user = call.from_user

    # رسالة للإدارة
    bot.send_message(ADMIN_ID, f"""
📥 طلب جديد

👤 الاسم: {user.first_name}
🆔 ID: {user.id}

📦 المنتج: {product['name']}
💰 السعر: {product['price']}
""")

    # رسالة للعميل
    bot.edit_message_text(
        "✅ تم إرسال طلبك بنجاح\n📞 سيتم التواصل معك قريبًا",
        call.message.chat.id,
        call.message.message_id
    )

# ▶️ تشغيل
bot.infinity_polling()
