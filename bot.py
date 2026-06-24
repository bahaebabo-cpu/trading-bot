import time
import urllib.request
import os

# استخدام المفاتيح التي سنضعها في إعدادات Render لاحقاً (بأمان)
TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def send_msg(text):
    # تحويل النص ليتناسب مع رابط تليجرام
    encoded_text = text.replace(" ", "%20")
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={CHAT_ID}&text={encoded_text}"
    urllib.request.urlopen(url)

print("البوت بدأ العمل...")
send_msg("🚀 تم تشغيل البوت بنجاح على سيرفر Render.")

while True:
    # هنا سيعمل التحليل مستقبلاً
    send_msg("🔎 البوت يعمل، جاري فحص السوق...")
    
    # انتظار 20 دقيقة (1200 ثانية)
    time.sleep(1200)
