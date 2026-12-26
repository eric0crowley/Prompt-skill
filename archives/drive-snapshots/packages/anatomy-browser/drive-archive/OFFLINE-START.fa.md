# مرورگر آناتومی — راهنمای راه‌اندازی آفلاین

این پوشه شامل ۱۴ بخش زیپ است (بین ۳۰ تا ۸۶ مگابایت) که با هم یک برنامه‌ی کامل می‌سازند.
هیچ نصبی لازم نیست؛ فقط استخراج و اجرا.

## ۱) دانلود
هر ۱۴ فایل را دانلود کن:
`anatomy-browser-01of14-part.zip` تا `...09of14-part.zip`
و `anatomy-browser-10of14-micro-part.zip` تا `...14of14-micro-part.zip`

## ۲) استخراج (به ترتیب شماره)
روی ویندوز: همه را انتخاب کن → راست‌کلیک → Extract Here (یا با 7-Zip → Extract to "anatomy-browser\\")
روی مک/لینوکس:
```bash
mkdir -p anatomy-browser && cd anatomy-browser
for f in ../anatomy-browser-*.zip; do unzip -o "$f"; done
```
هشدار: استخراج نامرتب (یا رد کردن یک بخش) باعث می‌شود برنامه ناقص بالا بیاید.

## ۳) اجرا برای انسان
```bash
python3 serve.py          # سپس در مرورگر: http://127.0.0.1:8000
```
یا فایل HTML آماده را دابل‌کلیک کن (اگر در بسته هست).

## ۴) اجرا برای ایجنت (headless)
- سرور: `python3 serve.py` و سپس با هر ابزار HTTP/CDP قابل خواندن است.
- تست سلامت: `python3 tools/smoke-test.py` (اگر موجود باشد) — قبلاً PASS شد: ۶ مسیر، صفر ۴۰۴.
- ساخت مجدد فایل تک‌فایلی HTML: طبق `README.fa.md` داخل بسته.

## ۵) صحت بسته
فهرست کامل فایل‌ها با اندازه و هش در `MANIFEST.json` است. برای بررسی:
```bash
python3 - <<'PY'
import json
m=json.load(open("MANIFEST.json"))
print(m.get("counts", m if isinstance(m,dict) else ""))
PY
```

## نکته
`MISSING_AT_ORIGIN.txt` فهرست مسیرهایی است که در منبع اصلی هم وجود نداشتند (۵۶۴ مسیر) — طبیعی است و به اجرا مربوط نیست.
