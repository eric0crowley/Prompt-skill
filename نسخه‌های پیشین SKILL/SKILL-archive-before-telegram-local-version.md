---
name: farhanglex-maintenance
description: Maintain, verify and rebuild the complete offline FarhangLex Android app without changing its storage identity, release key or historical evidence.
---

# راهنمای عامل فرهنگ‌لکس

## شروع برای عامل بعدی — پچ جدید و هر دو برنامه

کاربر ادامهٔ ساخت APK را به عامل دیگری سپرده است. برای **فرهنگ‌لکس پچ‌شده** از `FarhangLex-3.11.4-Complete-Source-PATCHED-20261102.zip` در محیط همان عامل استفاده کن، نه از ZIP قدیمی این پوشه. SHA-256 اعلام‌شدهٔ پچ `d11338e568ff9a72572ac10ef4204297fb9e0df93c6669e1d76d8d8f44cf85f7` است؛ این فایل در محیط این عامل یا Drive هنگام بررسی پیدا نشد و این هش اینجا تأیید نشده است. فایل و کتاب‌های `books1405` را از محیط عامل پچ یا مالک دریافت کن. ZIP قدیمی این پوشه فقط پایهٔ مقایسه است.

- کلید و اطلاعات امضای **فرهنگ‌لکس**: [پوشهٔ خصوصی امضا](https://drive.google.com/drive/folders/1nDpTlas-mjOISt__WLNcR_SD4u1rgDYc)، دسترسی فقط مالک. فایل `historical-build_apk-CONTAINS-SIGNING-SECRET.sh` محرمانه است و نباید مستقیم اجرا یا منتشر شود.
- سورس **فرهنگ‌گرام**: [ZIP خصوصی](https://drive.google.com/file/d/1-BoqVAv8EGO8UQNYxHI_J7VVzIIxZgV7/view) و [پوشهٔ خصوصی کلید فرهنگ‌گرام](https://drive.google.com/drive/folders/1pBw_JIkicLLXGp3BoSN2VICVIZ9u9_an). این دو کلید برای دو برنامه متفاوت‌اند؛ از کلید جایگزین استفاده نکن. [APK موجود فرهنگ‌گرام 2.17.0](https://drive.google.com/file/d/14sB0B_8JHsl8db981BZO0L8LVpG7MTYr/view) قبلاً ساخته شده و جدیداً فقط امضا و ۱۷ دارایی آن بررسی شد؛ آن را ساخت جدید معرفی نکن.
- ZIPهای پایهٔ موجود Gradle wrapper ندارند و ساخت امتحان‌شدهٔ آن‌ها با JDK 11، Android SDK 34، `aapt2`، `javac`، `d8`، `zipalign` و `apksigner` است. اگر ZIP پچ‌شده واقعاً wrapper دارد پس از بررسی از آن استفاده کن. SDK و Java در بستهٔ سورس نیستند و باید از منابع رسمی در محیط توسعه آماده شوند.
- گیت تاریخی v52 برای **نسخهٔ دقیق و بی‌پچ** قفل است و تغییرات پچ را ممکن است رد کند. اصل آزمون‌ها و شواهد را حفظ کن؛ برای نسخهٔ جدید فقط با مستندسازی تفاوت‌های مجاز و کنترل کامل سایر فایل‌ها، گیت هم‌قدرت یا قوی‌تر بساز. هیچ آزمونی را صرفاً برای سبزشدن حذف یا تضعیف نکن.
- نصب/ارتقا و صوت و لرزش در گوشی فیزیکی، و تطبیق صوت رسمی از داخل ایران در این محیط انجام نشده‌اند. بدون مدرک ادعای تأیید تلفظ، ترتیب رسمی یا موفقیت دستگاه نکن.

## مأموریت و وضعیت

این فایل را همراه `FarhangLex-3.11.4-Complete-Source.zip` به عامل بعدی بدهید. بسته، **سورس فعال نسخهٔ 3.11.4/43 به‌همراه همهٔ رسانه‌های نهایی آفلاین** است، نه APK و نه کلید خصوصی. SHA-256 آرشیو:

```text
c470745611d981332746f5e23f8c6935c11496d0a454bd8bf26e0e226c1459bb
```

برنامهٔ موجود `ir.farhanglex.app`، نسخهٔ 3.11.4/43، minSdk 24 و targetSdk 34 است. معماری آن Android/Java + WebView و اجرای آن آفلاین است؛ تنها مجوز `VIBRATE` دارد، بدون تبلیغ، ردیاب یا permission اینترنت. قبل از هر تغییر سازگاری ذخیره‌سازی و پشتیبان را حفظ کن؛ بازنویسی framework یا تغییر بدون migration ممنوع است. ورود بستهٔ واژگان دبیر از رابط و bridge حذف شده، اما داده‌های قدیمی و وارد/خارج‌کردن نسخهٔ پشتیبان باید محفوظ بمانند. نام گردآورنده در رابط Further حذف شده ولی منشأ و توضیح غیررسمی‌بودن متن/صوت حفظ شده‌اند.

محتوا: ۳۳۸ رکورد، ۳۲۸ فایل جملهٔ متمایز برای هر لهجه، ۲۹ متن Further و دو لهجه؛ ۴٬۸۳۸ فایل WWW در بستهٔ نهایی. گیت صوت مسیرهای واژه، جمله، متن و بانک token را کنترل می‌کند؛ این کنترل **تأیید شنیداری یا تلفظ نیست**. صدای US با `voice-00` و UK با `voice-02`؛ گفت‌وگوهای دوگوینده US با `voice-00/01` و UK با `voice-02/03` تولید شده‌اند. هدف فایل‌ها MP3 تک‌کاناله با ABR حدود ۳۳ kbps است. ۶۹۷ صوت قبلی فقط تبدیل شدند، نه بازضبط. صوت سالم را صرفاً به‌علت اختلاف ASR بازضبط نکن.

## اختلاف منبع: دست‌کاری حدسی نکن

PDF پیوست‌شده در `evidence/` فهرست لینک است، نه متن کامل صوت. پیش‌نمایش بعضی پست‌های مرتبط در ترتیب Further درس دوم دوازدهم با برنامه اختلاف دارند، ولی صوت رسمی و ترتیب قطعی احراز نشده است. کاربر انتخاب کرده **این ترتیب فعلاً تغییر نکند** و فقط خطاهای واقعاً اثبات‌شده اصلاح شوند. فهرست ۱۶ اختلاف واژه‌ای هم به‌تنهایی سند مطابقت یا عدم مطابقت با صوت رسمی نیست. گزارش و پیش‌نمایش‌ها در `evidence/further_mabazel_index_check_20261102.md` و پوشهٔ مجاور آن هستند. هیچ ISBN، منبع یا تأیید شنیداری ساختگی اضافه نکن.

## محتویات آرشیو

- `source/`: پروژهٔ فعال، کد Android و Web، تمام تصاویر و صداهای نهایی، آزمون‌ها و `build_apk.sh` قابل‌حمل و بدون رمز داخلی.
- `qa/release/`: گیت‌های اصلی و وابستگی‌های کوچکشان، بدون تغییر در شرط‌ها؛ `qa/run_release_gate.py` فقط مسیرهای تاریخی را به داخل بسته منتقل می‌کند. گیت علاوه بر کنترل native، ۴٬۸۳۶ دارایی بدون تغییر را با APK نسخهٔ قبل **بایت‌به‌بایت** مقایسه می‌کند.
- `reference/v51/`: منابع native و دو فایل UI پایهٔ 3.11.3؛ بقیهٔ دارایی‌های قدیمی در صورت لزوم از APK قدیمیِ سنجاق‌شده بازیابی می‌شوند.
- `historical/original-android/`: پروژهٔ قدیمی برای حفظ تاریخچه و ورودی مقایسهٔ native؛ فایل keystore عمداً وجود ندارد و رمزهای builder قدیمی حذف شده‌اند. از این پوشه به‌عنوان پروژهٔ فعال استفاده نکن.
- `evidence/`: رسیدها، نتایج QA، منبع‌های Further و PDF فهرست ارسالی کاربر. منابع صوت خام تاریخی در پوشهٔ خصوصی قدیمی Drive باقی مانده‌اند؛ لازم نیست برای پخش نسخهٔ نهایی دوباره ضبط شوند.
- `verify_package.py` و `SHA256SUMS.json`: تأیید محتوا پس از استخراج. `qa/README.md` محدودیت آزمون‌های قدیمی را توضیح می‌دهد.

## بازیابی، ورودی‌ها و کلید

```bash
unzip FarhangLex-3.11.4-Complete-Source.zip -d FarhangLex-source
cd FarhangLex-source
python3 verify_package.py
```

ساخت و گیت دقیق نسخهٔ 3.11.4 به **JDK 11، Android SDK Platform 34، Build Tools 34.0.0، Node 20+، Python 3 و ابزار `zip`** نیاز دارد. این ابزارها داخل ZIP نیستند؛ نصب آن‌ها می‌تواند اینترنت بخواهد، اما برنامهٔ نهایی آفلاین است. APK قبلی برای گیت، جداگانه حفظ شده و باید دقیقاً این فایل باشد:

- [APK خصوصی 3.11.3/42](https://drive.google.com/file/d/1m4p5uZGpCUywxROypUYjF1iSVT4rCIze/view)
- SHA-256: `5d4a6244e88615d7cb62e95e17bbb3c8a3b9750d5fe6153a5b76fcbe75f89195`
- APK نهایی تحویل‌شدهٔ [3.11.4/43](https://drive.google.com/file/d/1mP1GIm1drzuuKJYOXpqC6iURogpwrpAp/view)، SHA-256: `acb250b79ae0ff8cd22b47c02618f824057e221c3dc14ca9240c950d369c0212`.

**به‌روزرسانی:** به درخواست مالک، کلید اصلی و اسکریپت قدیمیِ حاوی اطلاعات امضا اکنون در [پوشهٔ خصوصی امضای فرهنگ‌لکس](https://drive.google.com/drive/folders/1nDpTlas-mjOISt__WLNcR_SD4u1rgDYc) در همین Drive هستند؛ در ZIP سورس نیستند. دسترسی پوشه فقط مالک است. نام فایل اسکریپت شامل `CONTAINS-SIGNING-SECRET` است؛ رمز داخل آن محرمانه است و اسکریپت مسیرهای تاریخی دارد، آن را مستقیم اجرا نکن. رمز و کلید را در چت، مخزن، ZIP یا فضای کار اشتراکی قرار نده؛ امضا را در محیط خصوصی مورد اعتماد مالک انجام بده. کلید جایگزین نساز. اثر انگشت SHA-256 گواهی مجاز:

```text
f09b2a664d7e895a788ebe805ee4f451056b7b30938eda5642348495dcf3e2df
```

## کنترل و ساخت نسخهٔ موجود

از ریشهٔ آرشیو استخراج‌شده، پس از تهیهٔ APK قبلی:

```bash
export PYTHONDONTWRITEBYTECODE=1
node source/tests/validate_lex.js --strict
node qa/release/check_complete_recorded_structure_v1.js source/app/src/main/assets/www
python3 qa/run_release_gate.py --baseline-apk /path/to/FarhangLex-v3.11.3-offline.apk
python3 qa/run_portable_unit_tests.py --baseline-apk /path/to/FarhangLex-v3.11.3-offline.apk
```

برای ساخت امضاشده، مسیرها را با مسیرهای واقعی خود جایگزین کن. رمز را در کد، تاریخچهٔ shell، لاگ، چت یا محل عمومی ننویس؛ از فایل محرمانهٔ موجود در پوشهٔ خصوصی امضا به‌شکل امن استفاده کن:

```bash
export JAVA_HOME=/path/to/jdk-11
export ANDROID_SDK_ROOT=/path/to/android-sdk
export FARHANGLEX_V51_APK=/path/to/FarhangLex-v3.11.3-offline.apk
export FARHANGLEX_RELEASE_KEYSTORE=/private/path/farhanglex-release.jks
read -r -s -p 'Keystore password: ' FARHANGLEX_STORE_PASSWORD; printf '\n'
export FARHANGLEX_STORE_PASSWORD
# اگر رمز کلید با رمز مخزن متفاوت است، FARHANGLEX_KEY_PASSWORD را هم امن وارد و export کن.
export FARHANGLEX_OUTPUT_APK="$PWD/FarhangLex-rebuilt-3.11.4.apk"
bash source/build_apk.sh
```

Builder هویت گواهی، سه گیت اجباری، zipalign، امضای v2/v3، دارایی‌های داخل APK، مجوزها و نبود ردیاب/شبکه را کنترل می‌کند و فایل موجود را بازنویسی نمی‌کند. APK بازساخته‌شده می‌تواند به‌علت timestamp بسته‌بندی/امضا SHA متفاوت داشته باشد؛ SHA متفاوت به‌تنهایی تغییر محتوا نیست. گیت فعلی عمداً به **نسخهٔ دقیق 3.11.4** قفل است و تغییر دلخواه را رد می‌کند؛ برای نسخهٔ تازه، با مستندسازی، نگه‌داشتن شواهد و طراحی کنترل‌های حداقل هم‌قدرت، نسخه و انتظارات لازم را آگاهانه به‌روز کن، نه حذف یا دورزدن آزمون‌ها. پیشرفت و backup کاربران باید با آزمون migration بررسی شوند.

## آزمون مرورگر و محدودیت‌ها

برای تکرار سه آزمون Chromium/Fake-Bridge، Playwright نسخهٔ 1.52.0 و Chromium را جدا نصب و `NODE_PATH` و در صورت نیاز `PLAYWRIGHT_BROWSERS_PATH` را تنظیم کن؛ سپس:

```bash
python3 qa/run_portable_browser_tests.py --baseline-apk /path/to/FarhangLex-v3.11.3-offline.apk --only all
```

این wrapper فقط مسیرها را در نسخه‌های موقت آزمون تغییر می‌دهد، نه assertionها. آخرین نتایج: smoke ‏۱۶/۱۶، حالت‌های پایه و بازی ‏۴۵/۴۵، داده و backup قدیمی ‏۱۱/۱۱، دو مجموعهٔ unit ‏۱۴/۱۴. همپوشانی کارت/SRS قبلاً ۱۰/۱۰ کنترل شد. فایل `qa/release/test_complete_recorded_structure_v1.js` یک آزمون تاریخی وابسته به fixture کامل v48 در `/var/tmp/fl_recorded_preview_v48` دارد؛ آن fixture در این بسته نیست. بدون بازیابی fixture ادعای قبولی آن تست را نکن. اسکریپت‌های تاریخی دیگر مانند `source/tools/run_gates.sh` مسیرهای ثابت و وابستگی مرورگر دارند؛ قبل از اجرا مسیرهایشان را بدون کاهش assertion اصلاح کن.

هیچ‌یک از این شواهد جای نصب/ارتقای واقعی روی اندروید، تست WebView و audio focus، شنیدن انسانی، تأیید تلفظ یا پذیرش فروشگاه را نمی‌گیرد. تا زمان تست واقعی چنین تأییدی ادعا نکن. فایل‌ها، پروژهٔ فرهنگ‌گرام، دانلودها، دادهٔ کاربر و کلید را بدون اجازه حذف نکن.
