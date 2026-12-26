# مرورگر آناتومی — سورس کامل (Anatomy Browser)

آینه‌ی کاملِ **The Human Atlas**: همان برنامه‌ای که روی سایت اجرا می‌شود، این‌جا به‌صورت سورسِ قابل اجرا و قابل ادیت.

## ۱. باز کردن بسته
همه‌ی ۱۴ فایل `anatomy-browser-*.zip` را در **یک پوشه‌ی خالی** بریز و همه را با هم استخراج کن:
```bash
unzip -o 'anatomy-browser-*.zip'
```
نتیجه: پوشه‌ی `anatomy-browser/` (۳٬۱۳۶ فایل، ~۷۲۵ مگابایت برای هسته؛ با لایه میکروسکوپی ~۱٬۰۷۸ مگابایت).

- `part 01..09` = **هسته (اجباری)** — index.html، ۷۳۷ فایل JS/CSS، داده‌های graph/views/plates، فونت‌ها، سطوح بدن/دستگاه‌ها/اندام‌ها، ۱۲۰۰+ تصویر پلیت، ابزارها.
- `part 10..14` = **اختیاری** — لایه‌ی میکروسکوپی (`endoCell`, `glomerulus`, `acinus`, `molecular`).

> ویندوز: با 7-Zip «Extract Here» + «Yes to All» بزن تا همه در یک پوشه merge شوند (Explorer برای هر zip یک زیرپوشه می‌سازد).

## ۲. اجرا (۳۰ ثانیه)
```bash
cd anatomy-browser
python3 serve.py            # →  http://127.0.0.1:8000
```
بعد در مرورگر: `http://127.0.0.1:8000/`

> ⚠️ حتماً از http اجرا کن، نه `file://`. برنامه ES-Module + fetch واقعی دارد؛ مرورگرها روی `file://` خطای CORS می‌دهند. `serve.py` فقط پایتون ۳ می‌خواهد.
> روی سرور/سندباکس/کانتینر: `python3 serve.py --host 0.0.0.0 --port 8000`

## ۳. آدرس‌های مهم
| کار | آدرس |
|---|---|
| بدن کامل | `/?at=body` |
| یک اندام | `/?at=heart` ، `?at=lung` ، `?at=kidney` … |
| مدل زنانه | `/?model=female` |
| تور هدایت‌شده | `/?journey` |
| حالت تصویرسازی | `/?view=reader` |
| لایه‌های میکروسکوپی | `/?at=endoCell` ، `?at=glomerulus` ، `?at=acinus` |

## ۴. ساخت نسخه‌ی تک‌فایلی HTML از همین سورس
```bash
python3 tools/build-single-html.py                 # ~۹۵ مگابایت (assetهای هسته)
python3 tools/build-single-html.py --budget-mb 300  # بیشتر، اگر سیستم قوی داری
python3 tools/build-single-html.py --assets all     # همه‌چیز (~۱ گیگ — عملاً باز نمی‌شود)
```
نیاز: Node.js (esbuild را خودش با npx می‌آورد). خروجی `anatomy-browser.html` است که از `file://` هم بالا می‌آید (base64 + shim برای fetch/XHR/Image/link).

## ۵. برای ایجنت‌ها
```python
page.goto("http://127.0.0.1:8000/?at=heart")
page.wait_for_function("window.ready === true")
page.evaluate("() => document.documentElement.dataset.graphics")   # 'ready' | 'opening' | 'reader' | 'plates'
```
DOM کلیدی: `#world` (canvas)، `#panel`، `#modal`، `#timebar`، `#loading`.
اسکرین‌شات روی WebGL: اگر `page.screenshot()` گیر کرد از CDP `Page.captureScreenshot` با فلگ‌های `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader` استفاده کن.
تست آماده: `python3 tools/smoke-test.py`  /  صحت‌سنجی: `python3 tools/make-manifest.py`

## ۶. چه چیزی تست شده؟
روی **همین فایل‌های ZIP** (بعد از استخراج واقعی‌شان) در سندباکس با Chromium: `?at=body`، `?at=heart`، `?at=kidney`، `?at=lung`، `?model=female&at=body`، `?at=urethra` → همه `ready` در ۱–۵ ثانیه، **صفر درخواست ناموفق**.
قبلش هم ۴۴۹ مسیر (همه viewهای مرجع + همه ماژول‌ها + journey + reader) روی آینه اجرا شد: صفر ۴۰۴.

## ۷. چه چیزی نیست؟
- **کد TypeScript اصلیِ توسعه‌دهنده** هرگز منتشر نشده؛ این همان بیلدِ کامل و نهاییِ سایت است (خوانا، قابل فرمت، قابل پچ، قابل باندل مجدد).
- ۵۶۴ مسیر در فهرست داخلی برنامه هست که **در خود سایت مبدأ هم 404** است (نام‌های قدیمی/جایگزین). فهرستشان در `MISSING_AT_ORIGIN.txt` و در `MANIFEST.json`.
- محتوای آناتومی متعلق به سازنده‌ی اصلی The Human Atlas است؛ این آینه برای استفاده‌ی شخصی/آفلاین.

## فایل‌های کمکی
- `MANIFEST.json` (در ریشه‌ی پوشه و همان‌جا هم داخل part 01) — فهرست ۳٬۴۱۴ فایل با اندازه و sha256 برای صحت‌سنجی و ادیت دقیق.
