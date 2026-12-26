---
name: farhanglex-farhanggrammar-release-maintenance
description: Rebuild the verified FarhangLex release independently and maintain the signed FarhangGrammar code20 release without exposing credentials, altering user data or weakening tests.
---

# نگهداری فرهنگ‌لکس و فرهنگ‌گرامر — ۱۲ آبان ۱۴۰۵

## وضعیت جاری

| فایل | مشخصات | SHA-256 |
|---|---|---|
| [APK جاری فرهنگ‌لکس](https://drive.google.com/file/d/1BGlbUhLnazBsgrA5VLO_m9WZ6rBNSxw4/view) | `ir.farhanglex.app`، 3.11.4/code44 | `8942e90dff8d130f70b169e92b21cace533e6b3b2ec1a0ae16ec8ae267adeca2` |
| [سورس مستقل فرهنگ‌لکس](https://drive.google.com/file/d/1irgkB_M1sp5Lf86axIlnYSIgn7PYAc5V/view) | ۵۱۳۷ فایل تأییدشده به‌علاوهٔ مانیفست؛ بدون کلید | `7ee9071f59af47047b6e2a7cf75f5137330fc58f9c0cc22cae1c504a8da2c303` |
| [APK تحویلی فرهنگ‌گرامر](https://drive.google.com/file/d/1BzquqiKfqyvOedY0xZDYBIwm6tzJjR2n/view) | `ir.farhanggram.app`، 2.17.1/code20، امضای اصلی؛ آزمون گوشی مانده | `e2922c7a554c41705a719cf51380add9b4bb563e166c4ebce307f874d6757693` |
| [APK قبلی فرهنگ‌گرام](https://drive.google.com/file/d/1C6-w_5ArT6E1C9dObvDHVaoy0xz1KUUr/view) | 2.17.0/code19؛ با نام قبلی، محفوظ در پوشهٔ سوابق | `6eb949b3f50ffdcbd0d9ce2048e1b6b060dbde44e500ec682d6b88af3f53af21` |
| [سورس منتشرشدهٔ فرهنگ‌گرام](https://drive.google.com/file/d/1K9V962-bYxlNvb9GRSu5C5whvw-T-ak_/view) | مبنای بدون کلید code19 | `80e479e10bbbf7fe56fed0257f530ebc0fe45a1b335152942a8d22df45ce023f` |
| [سورس فرهنگ‌گرامر code20](https://drive.google.com/file/d/1KRINkq6N727PsbpdBZCXE1o0jm3eG_Do/view) | 2.17.1/code20؛ همان سورس استفاده‌شده در APK امضاشده؛ README تاریخی | `d4b5a74436bf1713d4984921b87b73756e700caf5cee82a4828ed02102db7463` |

همهٔ موارد جدول پس از دانلود مجدد با نسخهٔ آپلودشده مقایسه شدند. APKهای فهرست‌شده با کلید اصلی برنامهٔ مربوط امضا شده‌اند؛ هر دو برنامه حداقل SDK 24، target 34 و فقط مجوز `VIBRATE` دارند، نه `INTERNET`. گواهی اصلی لکس: `f09b2a664d7e895a788ebe805ee4f451056b7b30938eda5642348495dcf3e2df`؛ گواهی اصلی گرام: `e1250778cdd57d1b8a3db0de97e2aa62407be52b7d9b840496845efbc742e3eb`.

## امنیت و نگهداری

کلید یا رمز را در ZIP سورس، workspace اشتراکی، چت، آرگومان خط فرمان یا لاگ کپی نکن و هرگز کلید تازه نساز. پوشهٔ [امضای خصوصی لکس](https://drive.google.com/drive/folders/1nDpTlas-mjOISt__WLNcR_SD4u1rgDYc) و [امضای خصوصی گرام](https://drive.google.com/drive/folders/1pBw_JIkicLLXGp3BoSN2VICVIZ9u9_an) بنا بر انتخاب مالک داخل پروژهٔ متناظرند و آخرین بررسی دسترسی فقط مالک را نشان داد. اشتراک‌گذاری والد ممکن است کلید را در اختیار دیگران بگذارد؛ برای واگذاری فقط بستهٔ سورس بدون کلید را به اشتراک بگذار. اسکریپت خصوصی تاریخی دارای رمز را مستقیم اجرا نکن.

APK قدیمی لکس 3.11.3/42 و دو پچ بازیابی قدیمی فقط پس از ساخت و امضای مستقل و مقایسهٔ بازسازیِ دانلودشده از Drive، به اجازهٔ مالک از workspace حذف شدند. APKهای قدیمی Drive از قبل در سطل زباله‌اند؛ سورس قبلی code44 نیز پس از تأیید اینکه سورس مستقل تمام فایل‌هایش را حفظ می‌کند به سطل رفت. سطل پشتیبان دائمی نیست. فایل‌های منبع، صوت‌های یکتا، کتاب‌ها، گزارش‌ها، کلیدها و پروژهٔ گرام محفوظ‌اند؛ اسکریپت‌های بازیابی قدیمی صرفاً سابقه‌اند و با حذف ورودی‌های قدیمی کار نخواهند کرد.

## بازسازی مستقل فرهنگ‌لکس

بستهٔ جدید را کامل استخراج و `python3 verify_package.py` اجرا کن. سپس با JDK 11، Android platform 34، Build Tools 34.0.0، Python 3، Node و `zip`، سازندهٔ `source/build_standalone_code44.sh` را اجرا کن. مسیر APK جاری، کلید اصلی و رمز به‌ترتیب از متغیرهای `FARHANGLEX_CURRENT_APK`, `FARHANGLEX_RELEASE_KEYSTORE`, `FARHANGLEX_STORE_PASSWORD` در محیط خصوصی دریافت می‌شود؛ `JAVA_HOME`, `ANDROID_SDK_ROOT` و مسیر خروجی تازه `FARHANGLEX_OUTPUT_APK` را نیز مشخص کن. جزئیات در README خود بسته است.

این مسیر برای بازسازی **همان نسخهٔ جاری** نه به APK قدیمی و نه به پچ قدیمی وابسته است. یک بار از بستهٔ آپلودی دانلود/استخراج‌شده با کلید اصلی اجرا شد: validator صفر خطا و صفر هشدار، گیت ساختار صدا موفق، و هر ۴۸۵۴ عضو غیرامضایی APK شامل DEX و هر ۴۸۳۸ asset بایت‌به‌بایت با APK جاری برابر بود؛ گواهی و v2/v3 بررسی شدند. هش فایل ZIP/APK امضاشده می‌تواند به‌علت امضا و metadata متفاوت باشد. تغییر عمدی سورس نیازمند بازنگری آگاهانهٔ گیت و شمارهٔ نسخه است؛ گیت را دور نزن. سازندهٔ تاریخی `build_patched_code44.sh` و گیت‌های آن محفوظ اما همچنان نیازمند ورودی‌های قدیمی‌اند و مسیر مستقل نیستند.

## تغییر نام فرهنگ‌گرامر

نام جدید در سورس نامزد، عنوان launcher و رابط اعمال و versionCode به ۲۰ افزایش یافته است. package، authority، کلیدهای localStorage/IndexedDB و قالب پشتیبان/تکلیف برای حفظ سازگاری تغییر نکرده‌اند. گیت `strict_rename_gate.py` با سورس و APK منتشرشدهٔ code19، هر ۳۹ فایل main و دو آزمون محافظت‌شده را مقایسه می‌کند؛ فقط هفت تبدیل معین مجازند. هر دو validator سخت ۰ خطا/۰ هشدار، regression اصلی ۱۵/۱۵ و پشتیبانی مرورگری ۸/۸ بودند. UI smoke تاریخی ۹۳ موفق/یک شکستِ انتظار شمارهٔ قدیمی دارد و موفق گزارش نمی‌شود.

APK تغییرنام‌یافته 2.17.1/code20 با سازندهٔ `build_rename_code20.sh` و کلید اصلی به‌صورت سرتاسری ساخته شد. شناسه و گواهی با APK قبلی برابر، versionCode افزایش‌یافته و هر ۱۷ asset وب با سورس برابر است؛ APK آپلودشده مجدداً دانلود و cmp شد. نصب/ارتقا، حفظ داده و backup، تلفظ، تلگرام و نمایش روی گوشی **هنوز آزمایش نشده‌اند**. پیش از نصب از داخل برنامه پشتیبان بگیر و برنامهٔ قبلی را حذف نکن. برای این ساخت فقط با اجازهٔ صریح مالک انتقال موقت فایل خصوصی به workspace انجام و سپس کل کپی موقت پاک شد؛ این استثنا مجوز کلی برای ساخت‌های بعدی نیست. [گزارش ساخت](https://drive.google.com/file/d/1l7KKC5MYMDtIJSGUx-dZKJ-iKpJPN9F1/view) و [لاگ‌ها](https://drive.google.com/file/d/1UY1p2G6lr7Z7FnLQpS8mjSiLITjfMC8H/view) محفوظ‌اند.

## نکات انتشار و شواهد

بستهٔ تصاویر بازار فرهنگ‌گرامر از همین سورس code20 در مرورگر گرفته شده، نه از گوشی؛ README آن پیش از امضای APK نوشته شده و وضعیت امضای امروز را منعکس نمی‌کند. تطبیق روی گوشی همچنان لازم است.

`@TeachSpot` با اقدام کاربر در برنامهٔ بیرونی باز می‌شود؛ هیچ ارسال خودکاری انجام نمی‌شود. تلفظ گرام وابسته به موتور گفتار و صدای انگلیسی گوشی است. ترتیب رسمی صوت Further درس سوم دوازدهم، کیفیت شنیداری و تلفظ انسانی و پذیرش بازار مستقلاً تأیید نشده‌اند؛ ترتیب نامطمئن Further درس دوم دوازدهم را تغییر نده. validator و آزمون reviewer را تضعیف یا تغییر نده؛ دادهٔ پیشرفت و قالب پشتیبان را بدون migration سازگار تغییر نده.

[گزارش کامل QA](https://drive.google.com/file/d/1vLh_WuDDZY44o-LJqdzp731XqfDk-VxB/view) و [لاگ آزمون‌ها](https://drive.google.com/file/d/1R7DiHqrsgzx8Za65WN3Nf7dNlD82WHkp/view) محفوظ‌اند. [نسخهٔ کامل راهنمای پیش از سازندهٔ مستقل](https://drive.google.com/file/d/1jjCk5Md4y30cj1YCRwqN-M5jiZQwwSsX/view) برای تاریخچه و جزئیات بیشتر حفظ شده است. هیچ فایل یا صوت یکتا را بدون اجازهٔ مشخص پاک نکن.
