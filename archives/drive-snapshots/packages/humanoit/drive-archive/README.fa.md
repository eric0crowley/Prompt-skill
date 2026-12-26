# انسان + ایجنت — کیت آفلاین Humanoit (نسخه ۲)

فایل اصلی: **humanoit-offline-v2.zip** (۸۳.۳ مگابایت، ۴۸۹ فایل). نسخه‌ی ۱ به سطل زباله رفت.

تغییر نسخه ۲: پوشه‌ی `app/licenses/` اضافه شد (متن کامل مجوزها و اعلان‌ها، شامل Unreal-Engine.txt).

## اجرا (انسان)
ویندوز: START-WINDOWS.bat — مک: START-MAC.command — لینوکس: ./start-linux.sh
مرورگر باز می‌شود: http://127.0.0.1:8137/ → New Project
پیش‌نیاز: Python 3 + کروم/اج دسکتاپ. اینترنت لازم نیست.

## اجرا (ایجنت)
pip install playwright && python -m playwright install chromium
python3 agent/drive.py --json
سوییچ‌ها: --deep (همه پنل‌ها) · --no-export · --url · --out

## محتوا
app/ (ادیتور + پک کاراکتر ۸۵.۹ مگابایتی + licenses/) · serve.py · فایل‌های استارت · agent/drive.py · skills/ (۱۲ راهنمای ایجنت) · docs/agent-demo.png · MANIFEST.json (فهرست + چکسام)

## محدودیت‌ها
1) Companion (برنامه‌ی جانبی برای پارچه/موی سنگین/اسکن) در بسته نیست.
2) داده‌ی کاراکتر از MetaHuman شرکت Epic است؛ برای استفاده‌ی شخصی آزاد، برای پخش عمومی مجوز جدا لازم دارد. کد MIT.
3) بسته به‌روزرسانی خودکار ندارد (snapshot از نسخه‌ی v1.2).

راهنمای کامل و دقیق داخل خود زیپ، فایل README.fa.md است.
