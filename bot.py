import os

import google.generativeai as genai
import telebot

# Settings come from environment variables. Never write keys in this file.
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
OWNER_ID = int(os.environ["TELEGRAM_OWNER_ID"])
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-1.5-pro")

genai.configure(api_key=GEMINI_API_KEY)

# ==========================================
# 2. بناء شخصية المساعد (The Core Identity)
# ==========================================
identity_prompt = os.getenv(
    "ASSISTANT_PROMPT",
    "أنت مساعد شخصي ذكي. ساعد المستخدم في المذاكرة وتنظيم الوقت، وتحدث باللهجة المصرية بشكل ودي ومباشر.",
)

model = genai.GenerativeModel(
    model_name=MODEL_NAME,
    system_instruction=identity_prompt
)

bot = telebot.TeleBot(TELEGRAM_TOKEN)
user_sessions = {}

def get_or_create_session(chat_id):
    if chat_id not in user_sessions:
        user_sessions[chat_id] = model.start_chat(history=[])
    return user_sessions[chat_id]

# ==========================================
# 3. استقبال الرسايل والرد عليها (مع الحماية)
# ==========================================
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    chat_id = message.chat.id
    user_text = message.text
    
    # 🛡️ الحماية: لو اللي بيكلم البوت شخص غريب، البوت هيرفض يتعامل معاه
    if chat_id != OWNER_ID:
        bot.reply_to(message, "عفواً، أنا المساعد الشخصي الخاص بـ Mr Mazen فقط، ولا أستطيع التحدث مع أشخاص آخرين. 🔒")
        print(f"⚠️ محاولة دخول غير مصرح بها من حساب رقم: {chat_id}")
        return

    # لو إنت اللي بتبعت، البوت هيكمل عادي
    processing_msg = bot.reply_to(message, "بفكر يا ميزو ، ثواني...")
    
    try:
        chat_session = get_or_create_session(chat_id)
        response = chat_session.send_message(user_text)
        bot.edit_message_text(chat_id=chat_id, message_id=processing_msg.message_id, text=response.text)
        
    except Exception as e:
        bot.edit_message_text(chat_id=chat_id, message_id=processing_msg.message_id, text=f"حصلت مشكلة وأنا بجاوبك: {e}")

# ==========================================
# 4. تشغيل البوت
# ==========================================
print("المايسترو شغال وآمن 100%... مستني  رسايلك يا ميزو. 🎶")
bot.polling(non_stop=True)