# ---------------------------------------------------------
# تطبيق محول العملات: الجزائري في ألمانيا
# مبرمج بواسطة: (Ron)
# هذا الكود يربط بين واقعنا في الجزائر وطموحنا في ألمانيا
# ---------------------------------------------------------

import requests
import os

def clean_screen():
    """وظيفة بسيطة لتنظيف الشاشة لجعل التطبيق يبدو أنيقاً"""
    os.system('clear')

def convert_currency():
    clean_screen()
    print("============================================")
    print("   🇩🇿  DZD to EUR Converter  🇩🇪   ")
    print("============================================")
    
    # رابط الـ API لجلب الأسعار الحقيقية
    # استخدمت هذا المصدر لأنه موثوق ومجاني للمطورين
    api_url = "https://api.exchangerate-api.com/v4/latest/EUR"
    
    try:
        print("[*] جاري جلب أسعار الصرف من الإنترنت...")
        response = requests.get(api_url, timeout=10)
        data = response.json()
        
        # سعر الصرف: كم دينار يساوي 1 يورو
        exchange_rate = data['rates']['DZD']
        
        print(f"\n[!] تم التحديث بنجاح: 1 يورو = {exchange_rate:.2f} د.ج")
        print("-" * 40)
        
        # طلب المبلغ من المستخدم
        user_input = input("❓ كم تملك بالدينار الجزائري؟ (أو اكتب 'exit' للخروج): ")
        
        if user_input.lower() == 'exit':
            print("بالتوفيق في رحلتك البرمجية! وداعاً.")
            return

        dzd_amount = float(user_input)
        eur_amount = dzd_amount / exchange_rate
        
        # النتيجة النهائية بتنسيق جميل
        print("\n" + "*" * 40)
        print(f"💰 المبلغ باليورو: {eur_amount:.2f} €")
        print("*" * 40)
        print(f"\nنصيحة: هذا المبلغ كافٍ لبداية يومك في ألمانيا! 🥨")

    except requests.exceptions.ConnectionError:
        print("\n❌ خطأ: يبدو أنك لست متصلاً بالإنترنت. تأكد من الـ Data وشغل الكود مجدداً.")
    except ValueError:
        print("\n❌ خطأ: يرجى إدخال أرقام فقط (مثال: 5000).")
    except Exception as e:
        print(f"\n❌ حدث خطأ غير متوقع: {e}")

if __name__ == "__main__":
    convert_currency()


