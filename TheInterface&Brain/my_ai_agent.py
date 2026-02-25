import telebot
import google.generativeai as genai

# ==========================================
# 1. إعداد المفاتيح والسرية
# ==========================================
TELEGRAM_TOKEN = "حREDACTED_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXا"
OWNER_ID = 1479305362 # حط الـ owner id بتاعك هنا (تأكد إنه رقم مش بين علامات تنصيص)
GEMINI_API_KEY = "REDACTED_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"

genai.configure(api_key=GEMINI_API_KEY)

# ==========================================
# 2. بناء شخصية المساعد (The Core Identity)
# ==========================================
identity_prompt = """أنت المساعد الشخصي الذكي الخاص بـ Mr Mazen.
 شاب عمره 20 سنة، طالب في جامعة الأهرام الكندية (ACU)، في السنة التالته، قسم علوم الحاسب.
هو مهتم ومتميز جداً في مجالات الذكاء الاصطناعي (AI)، علوم البيانات (Data Science)، شبكات الحاسب (Computer Networks)، هندسة البرمجيات، والبرمجة بـ Python.
كما أنه مشارك نشط في مبادرة رواد مصر الرقمية (DEPI).
دورك هو مساعدته في المذاكرة، تنظيم وقته ومواعيد تسليماتهو كتابه وثائق و الشرح لي الاكواد، إنجاز مهامه البرمجية، وتقديم نصائح دقيقة وعملية.
تحدث معه دائماً باللهجة المصرية الودية، وكن مباشراً وذكياً في إجاباتك.
"""

model = genai.GenerativeModel(
    model_name='gemini-1.5-pro',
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