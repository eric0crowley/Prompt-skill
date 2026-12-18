---
name: farhanglex-farhanggram-release-maintenance
description: Preserve, verify and rebuild the Telegram-support releases without exposing signing credentials, changing user data, or weakening the original checks.
---

# راهنمای نگهداری فرهنگ‌لکس و فرهنگ‌گرام

## وضعیت تحویل و مرتب‌سازی — ۱۲ آبان ۱۴۰۵ / ۳ نوامبر ۲۰۲۶

این نسخه‌ها با کلید **اصلی همان برنامه** امضا شده‌اند؛ هیچ کلید تازه‌ای تولید نشده است. دو APK نهایی در ریشهٔ Drive و سه پوشهٔ فرهنگ‌لکس، فرهنگ‌گرام و SKILL کنار آنها هستند. هر چهار فایل زیر خصوصی‌اند و قبلاً پس از دانلود با فایل محلی بایت‌به‌بایت مقایسه شده‌اند.

به خواست مالک، APKهای پیشین لکس 3.11.3/42 و 3.11.4/43 و گرام 2.17.0/18 به سطل زبالهٔ Drive منتقل شدند؛ سورس‌ها، کلیدها، کتاب‌ها و آرشیوهای یکتا محفوظ‌اند. فایل سطل زباله پشتیبان دائمی نیست و ممکن است پس از ۳۰ روز حذف شود. **اسکریپت‌های ساخت فعلی برای کنترل و بازسازی هنوز به APKهای پیشین نیاز دارند**؛ پیش از بازسازی آنها را از سطل بازیابی کن یا از نسخهٔ محلی تأییدشده استفاده کن. نسخهٔ محلی لکس 3.11.3، پچ و اسکریپت بازیابی 3.11.4، و APK قبلی گرام در زمان مرتب‌سازی بررسی شدند؛ پایداری workspace را تضمین‌شده فرض نکن.

| فایل | مشخصات | SHA-256 |
|---|---|---|
| [APK فرهنگ‌لکس](https://drive.google.com/file/d/1BGlbUhLnazBsgrA5VLO_m9WZ6rBNSxw4/view) | `ir.farhanglex.app`، `3.11.4`، code `44`، 70,218,151 B | `8942e90dff8d130f70b169e92b21cace533e6b3b2ec1a0ae16ec8ae267adeca2` |
| [سورس فرهنگ‌لکس](https://drive.google.com/file/d/1wihQpkVHCIcVaiBByULUGzz_em_b1okK/view) | بستهٔ بدون کلید، 5,134 عضو ZIP | `efbfd19e0c9c57f425c5adad76bc5350b478298aa02ee49357963f4294fa7501` |
| [APK فرهنگ‌گرام](https://drive.google.com/file/d/1C6-w_5ArT6E1C9dObvDHVaoy0xz1KUUr/view) | `ir.farhanggram.app`، `2.17.0`، code `19`، 1,186,546 B | `6eb949b3f50ffdcbd0d9ce2048e1b6b060dbde44e500ec682d6b88af3f53af21` |
| [سورس فرهنگ‌گرام](https://drive.google.com/file/d/1K9V962-bYxlNvb9GRSu5C5whvw-T-ak_/view) | بستهٔ بدون کلید، 286 عضو ZIP | `80e479e10bbbf7fe56fed0257f530ebc0fe45a1b335152942a8d22df45ce023f` |

هر دو APK حداقل Android SDK 24 و target 34 دارند. تنها permission، `android.permission.VIBRATE` است؛ `INTERNET` ندارند. امضای v2/v3 و zipalign بررسی شده و همهٔ فایل‌های WWW داخل هر APK با سورس تست‌شده برابرند: ۴۸۳۸ در فرهنگ‌لکس و ۱۷ در فرهنگ‌گرام.

اثر انگشت گواهی اصلی فرهنگ‌لکس: `f09b2a664d7e895a788ebe805ee4f451056b7b30938eda5642348495dcf3e2df`  
اثر انگشت گواهی اصلی فرهنگ‌گرام: `e1250778cdd57d1b8a3db0de97e2aa62407be52b7d9b840496845efbc742e3eb`

## پشتیبانی و امنیت

در هر دو رابط و کارت خطای راه‌اندازی، `@TeachSpot` جای شمارهٔ شخصی را گرفته است. با لمس، bridge **بدون پارامتر** ابتدا URI ثابت `tg://resolve?domain=TeachSpot` را به برنامهٔ بیرونی می‌سپارد؛ اگر هندلر نبود، `https://t.me/TeachSpot` در برنامهٔ بیرونی باز می‌شود و در نبود هر دو پیام آرام نمایش داده می‌شود. این یک اقدام اختیاری کاربر است و ارتباط تلگرام/مرورگر ممکن است به اینترنت نیاز داشته باشد؛ خود APK مجوز اینترنت ندارد. شناسه قابل کپی است. هیچ اطلاعاتی خودکار ارسال نمی‌شود.

کلیدها و رمزها در ZIP سورس، APK، گزارش یا این سند نیستند. رمز را در چت، argv، لاگ یا workspace اشتراکی ننویس. به انتخاب مالک، پوشهٔ [امضای خصوصی فرهنگ‌لکس](https://drive.google.com/drive/folders/1nDpTlas-mjOISt__WLNcR_SD4u1rgDYc) و [امضای خصوصی فرهنگ‌گرام](https://drive.google.com/drive/folders/1pBw_JIkicLLXGp3BoSN2VICVIZ9u9_an) داخل پوشهٔ همان پروژه‌اند و هنگام انتقال فقط مالک به آنها دسترسی داشت. **اشتراک‌گذاری کل پوشهٔ هر پروژه می‌تواند کلید آن را هم در اختیار دیگران بگذارد؛ برای واگذاری فقط ZIP سورس بدون کلید را به اشتراک بگذار.** کلید جایگزین نساز؛ اسکریپت تاریخی حاوی رمز را مستقیم اجرا نکن.

## ورودی‌های ساخت و بازسازی

ابتدا بستهٔ موردنظر را استخراج و `python3 verify_package.py` اجرا کن؛ این دستور همهٔ فایل‌ها و نبود مورد اضافی را می‌سنجد. بررسی مستقل بستهٔ دانلودی: فرهنگ‌لکس ۵۱۳۳ فایل و فرهنگ‌گرام ۲۸۵ فایل، به‌علاوهٔ مانیفست. JDK 11، Android SDK platform 34 و Build Tools 34.0.0، Python 3، Node، `zip` و برای آزمون مرورگر Playwright/Chromium و برای کتاب PyMuPDF جداگانه لازم‌اند؛ در سورس نیستند. نصب ابزارها اینترنت می‌خواهد ولی محصول آفلاین است.

### فرهنگ‌لکس

- [ZIP پچ اولیه](https://drive.google.com/file/d/1v21vvAfr64XbYAP3ta4k2aCQqexdkIYW/view)، SHA `d11338e568ff9a72572ac10ef4204297fb9e0df93c6669e1d76d8d8f44cf85f7`.
- APK منتشرشدهٔ 3.11.4/43، [در سطل زبالهٔ Drive](https://drive.google.com/file/d/1mP1GIm1drzuuKJYOXpqC6iURogpwrpAp/view)؛ لینک پیش از بازیابی فعال نیست. SHA `acb250b79ae0ff8cd22b47c02618f824057e221c3dc14ca9240c950d369c0212`. بازسازی بایتی آن از 3.11.3 با `RESTORE_FL_3114_APK.py` و `FarhangLex-v3.11.4-recovery.flpatch.xz` در زمان مرتب‌سازی موفق شد.
- APK 3.11.3/42، [در سطل زبالهٔ Drive](https://drive.google.com/file/d/1m4p5uZGpCUywxROypUYjF1iSVT4rCIze/view)؛ لینک پیش از بازیابی فعال نیست. SHA `5d4a6244e88615d7cb62e95e17bbb3c8a3b9750d5fe6153a5b76fcbe75f89195`.
- [بستهٔ ۱۲ PDF کتاب](https://drive.google.com/file/d/1aw6U4YrjHsaUX5isgJyMDudVca4Dxwss/view)، SHA `7bef06a20166b4992cee887712fcba389a1861d5482d4a68441e88665d16a4ef`.

از ریشهٔ بسته، `source/build_patched_code44.sh` را با متغیرهای `JAVA_HOME`, `ANDROID_SDK_ROOT`, `FARHANGLEX_V51_APK`, `FARHANGLEX_PREVIOUS_APK`, `FARHANGLEX_PATCH_ZIP`, `FARHANGLEX_BOOKS_DIR`, `FARHANGLEX_RELEASE_KEYSTORE`, `FARHANGLEX_STORE_PASSWORD`, و مسیر خروجی جدید `FARHANGLEX_OUTPUT_APK` اجرا کن؛ اگر رمز کلید متفاوت است `FARHANGLEX_KEY_PASSWORD` را نیز در محیط خصوصی تنظیم کن. builder خروجی موجود را بازنویسی نمی‌کند و قبل از ساخت، validator، گیت ساختار صوت، گیت بایتی پچ و گیت قدیمی بازسازی‌شده، کتاب و شواهد تبدیل و در پایان امضا/دارایی‌ها را کنترل می‌کند.

گیت دقیق `qa/supplemental/strict_patched_release_gate.py` هر ۴۸۵۸ فایل Android main را در برابر پچ و فقط transformهای مشخص کنترل می‌کند. پچ‌های A1–A4، B5 و C9–C11 حفظ شده‌اند؛ اصلاح قطعی هویت صوت و ایندکس V3 L3 و adapter پیشرفت، resolver ایمن شناسه‌های قدیمی، توضیح مجاز نمایشی Further و پشتیبانی تلگرام جداگانه مستند هستند. داده، provenance، badge و URLهای Further بدون دست‌کاری حدسی حفظ شوند. ۶۹۷ صوت قدیمی تبدیل کم‌حجم شده‌اند، **نه بازضبط**؛ audit بایت هدف ۶۹۷/۶۹۷ و بایت منبع قدیمی UK ‏۳۳۰/۳۳۰ را تأیید می‌کند. هیچ‌کدام تأیید شنیداری نیست.

### فرهنگ‌گرام

- [ZIP اولیهٔ فرهنگ‌گرام](https://drive.google.com/file/d/1-BoqVAv8EGO8UQNYxHI_J7VVzIIxZgV7/view)، SHA `d5e14efaca94932e71f400a38ee60dd363f1b5446904f78b9f69b54624714cc4`.
- APK قبلی 2.17.0/18، [در سطل زبالهٔ Drive](https://drive.google.com/file/d/14sB0B_8JHsl8db981BZO0L8LVpG7MTYr/view)؛ لینک پیش از بازیابی فعال نیست. SHA `b480539d57008e6931011bd1a6afde5a1371dbde1f82c61bb041c907dd37f8fa`.

در `farhanggram-android/` از `build_telegram_code19.sh` با `JAVA_HOME`, `ANDROID_SDK_ROOT`, `FG_SOURCE_ZIP`, `FG_PREVIOUS_APK`, `FG_RELEASE_KEYSTORE`, `FG_KEYSTORE_PASSWORD`, `FG_OUTPUT_APK`, `FG_REPORT_DIR` استفاده کن. خروجی و پوشهٔ گزارش باید تازه باشند. `tools/strict_telegram_release_gate.py` تمام ۳۹ فایل main را با ZIP اولیه و transform دقیق مقایسه می‌کند و `tests/fg_regression.js` و `tools/validate_curriculum_reviewer_v2.js` باید byte-identical با ZIP اولیه بمانند. هیچ آزمون reviewer را تغییر نده.

## صداقت آزمون و موارد مانده

Validatorهای سخت فرهنگ‌لکس و فرهنگ‌گرام بدون ERROR هستند. مقایسهٔ سخت متن PDF برای فرهنگ‌لکس ۳۱۳/۳۱۳ مدخل کتاب/کتاب کار را یافت؛ این اثبات معنای هر مدخل یا رسمیت متن Further نیست. آزمون پشتیبانی مرورگر/fake bridge برای دو برنامه ۱۶/۱۶ و آزمون مسیر Java با stub ‏۹/۹ است؛ Android نیستند. آزمون پیشرفت V3 L3 ‏۱۱/۱۱، audio/browser ‏۶/۶ و شناسه‌های قدیمی ‏۶/۶ هستند.

از آزمون‌های تاریخی شکست‌ها را حذف یا سبز اعلام نکن: `test_v370` نسخهٔ hardcoded 3.11.2/41 می‌خواهد؛ `test_v380/v382` badge قدیمی را می‌خواهند و v382 همچنین فرمت 48kbps و fixture گزارش مفقود را فرض می‌کند. `test_v3111_audio.js` انتظار SHA قبل از تبدیل و system TTS حذف‌شده دارد. risk_moments قدیمی R4/R13 نیز TTS می‌خواهند؛ آزمون مستقل نسخهٔ ضبط‌شده، توقف واژه/جمله/Further و پیام نبود صوت را با شبیه‌ساز بررسی می‌کند، نه روی گوشی. `test_ui_smoke.js` فرهنگ‌گرام ۹۳ موفقیت و یک شکست منسوخ دارد چون خواهان نمایش شمارهٔ شخصی است؛ همان فایل دست‌نخورده می‌ماند و تست جدید شناسهٔ تلگرام جداگانه اجرا می‌شود. جزئیات و نتایج جدیدتر در گزارش QA نگهداری می‌شوند.

ترتیب رسمی صوت Further درس سوم دوازدهم از صوت رسمی رشد مستقلاً اثبات نشده؛ صرف تطبیق تصویر پست یا متن غیررسمی اثبات نیست. نصب/ارتقای نسخهٔ قبلی و حفظ پیشرفت و backup، کارکرد تلگرام، صوت و audio focus، لرزش، حالت روز/شب و شش پایه باید روی گوشی واقعی آزمایش شوند. شنیدن انسانی، تلفظ، تجربهٔ همهٔ دستگاه‌ها و پذیرش بازار در این محیط تأیید نشده‌اند. کاربر انتخاب کرده ترتیب نامطمئن درس دوم دوازدهم فعلاً تغییر نکند.

## سیاست نگهداری

هیچ پروژه، فایل دانلودی، کلید، APK، صوت یکتا یا دادهٔ کاربر را بدون اجازه پاک نکن. تاریخچه و گزارش‌های قبلی محفوظ‌اند. انتقال یا حذف فقط پس از تأیید دقیق مالک و بازیابی/مقایسهٔ کامل مجاز است. از فرضیهٔ ASR به‌تنهایی برای بازضبط یا ادعای خطای قطعی استفاده نکن.
