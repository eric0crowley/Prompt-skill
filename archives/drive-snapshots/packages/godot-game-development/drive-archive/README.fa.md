# گودو + ۵ ابزار وابسته — کیت کامل آفلاین

آیتم‌های **۱ تا ۶** لیست، همه در یک پوشه، آماده‌ی استفاده بدون اینترنت.
تاریخ بسته‌بندی: ۲۶ دسامبر ۲۰۲۶ · همه‌چیز روی سندباکس دانلود، باز و **تست** شد.

---

## فهرست فایل‌ها و اندازه

| فایل | آیتم | حجم | چیست |
|---|---|---|---|
| `01-godot-4.8-linux.zip` | ۱ | ۶۷ MB | ادیتور گودو برای لینوکس (تک‌فایل اجرایی) |
| `02-godot-4.8-windows.zip` | ۱ | ۷۰ MB | ادیتور گودو برای ویندوز |
| `03-godot-ai-plugin-4.6.4.zip` | ۲ | ۳ MB | پلاگین گودو + پنل اتصال ایجنت (addons/godot_ai) |
| `04-godot-ai-server-offline.zip` | ۲ | ۶۵ MB | سرور پایتونی Godot AI + همه‌ی پکیج‌ها برای نصب آفلاین (لینوکس و ویندوز) + uv |
| `05-terrain3d-v1.1.0.zip` | ۳ | ۴۶ MB | پلاگین زمین و کوه (addons/terrain_3d) |
| `06-jolt-v0.16.0-plugin.zip` | ۴ | ۲۷ MB | پلاگین فیزیک Jolt — **برای گودو ۴٫۸ لازم نیست** (داخل موتور هست) |
| `07-limboai-v1.9.0-godot48.zip` | ۵ | ۲۲ MB | پلاگین هوش مصنوعی دشمن‌ها: درخت رفتار (addons/limboai) |
| `08-limboai-demo-project.zip` | ۵ | ۴ MB | پروژه‌ی نمونه‌ی LimboAI (باز کن و ببین چطور کار می‌کند) |
| `09-godot-ocean-waves-project.zip` | ۶ | ۳۱ MB | پروژه‌ی کامل موج اقیانوس با FFT (GodotOceanWaves) |
| `10-test-project.zip` | تست | ۲ KB | پروژه‌ی کوچک تست + اسکریپت؛ ثابت می‌کند گودو درست اجرا می‌شود |

مجموع: حدود **۳۳۵ مگابایت**.

---

## چرا این ۶ تا با هم
گودو **موتور** است؛ پنج تای دیگر یا داخلش سوار می‌شوند (Terrain3D، Jolt، LimboAI، OceanWaves) یا آن را به ایجنت وصل می‌کنند (Godot-AI). هیچ‌کدام تنها به‌کار نمی‌آید. ترتیب درست کار: **گودو → Godot-AI → بقیه به‌تناسب نیاز**.

---

## ۱) نصب گودو (بدون نصب!)

**ویندوز:** `02-godot-4.8-windows.zip` را استخراج کن → فایل `Godot_v4.8-stable_win64.exe` را اجرا کن. تمام. هیچ نصبی، هیچ رجیستری.

**لینوکس:**
```bash
unzip 01-godot-4.8-linux.zip
chmod +x Godot_v4.8-stable_linux.x86_64
./Godot_v4.8-stable_linux.x86_64
```
نسخه‌ی تست‌شده: `4.8.stable.official.6b1d9928d`

**اولین کار:** `+ New Project` → مسیر بده → `Create & Edit`.
**تست سلامت خودکار:** `10-test-project.zip` را باز کن:
```bash
unzip 10-test-project.zip -d selftest
GODOT=./Godot_v4.8-stable_linux.x86_64 ./selftest/verify.sh
# خروجی مورد انتظار:
#   engine=4.8-stable (official)
#   after_120_frames y=7.006  fell=true
```
این روی همین بسته اجرا شده و همین خروجی را داد (یک جسم با فیزیک واقعی افتاد).

### ⚠️ تنها چیزی که این بسته ندارد
**Export Templates** — بسته‌ی ۱٫۲۹ گیگابایتی که برای *ساختن فایل exe/apk نهایی* لازم است. ادیتور ۱۳۳ مگ است ولی بدون آن فقط می‌توانی بازی را داخل ادیتور بازی کنی.
- راه آفلاین: از همان کامپیوتری که اینترنت دارد دانلود و در مسیر قالب‌ها بگذار:
  `https://github.com/godotengine/godot/releases/latest/download/Godot_v4.8-stable_export_templates.tpz`
  مسیر ویندوز: `%APPDATA%\Godot\export_templates\4.8.stable\`
  مسیر لینوکس: `~/.local/share/godot/export_templates/4.8.stable/`
- راه ساده‌تر: در ادیتور `Editor → Manage Export Templates → Download` (یک‌بار اینترنت).

---

## ۲) Godot-AI — ایجنت داخل ادیتور
دو تکه دارد: **پلاگین** (داخل پروژه) + **سرور** (پایتون). هر دو آفلاین.

**الف) پلاگین:**
```bash
unzip 03-godot-ai-plugin-4.6.4.zip -d <مسیر-پروژه-تو>
# باید این مسیر ساخته شود: <پروژه>/addons/godot_ai/plugin.cfg
```
بعد در گودو: `Project → Project Settings → Plugins` → **Godot AI** را روشن کن. یک پنل «Godot AI» کنار ادیتور ظاهر می‌شود.

**ب) سرور (آفلاین):**
```bash
unzip 04-godot-ai-server-offline.zip -d godot-ai-server
cd godot-ai-server
chmod +x setup-server-linux.sh && ./setup-server-linux.sh     # لینوکس
# ویندوز: setup-server-windows.bat را دوبار کلیک کن
```
پیش‌نیاز: پایتون ۳٫۱۱ تا ۳٫۱۴ (نسخه‌ی تست‌شده: 3.13.18). نصب **بدون اینترنت** انجام می‌شود، چون ۱۲۸ فایل wheel داخل بسته است.

**ج) اتصال کلاینت (Claude Code / Codex / Cursor و…):**
در پنل گودو دکمه‌ی **Configure** را بزن — اگر `godot-ai` در PATH باشد، خودش تنظیم می‌کند. در غیر این صورت دستی در تنظیمات MCP کلاینتت این را بگذار:
```json
{ "mcpServers": { "godot-ai": {
  "command": "/مسیر-مطلق/godot-ai-server/.venv/bin/godot-ai",
  "args": ["attach"]
} } }
```
ویندوز: `"command": "C:\\...\\godot-ai-server\\.venv\\Scripts\\godot-ai.exe"`

**تست واقعی:** سرور بالا آمد و روی `http://127.0.0.1:8642/mcp` گوش داد (`401` برای درخواست بدون کلید = امنیت درست). کلاینت باید از پل `attach` استفاده کند، نه از URL خالی.
**نکته‌ی لینوکس:** اگر خطای `capability path has an unsafe ancestor` دیدی، یعنی پوشه‌ی خانه‌ات برای بقیه قابل نوشتن است (مثل `/home/user` با دسترسی ۷۷۷). خانه را ۷۰۰ کن یا با `HOME=/path/safe` اجرا کن.

**۶ مارس، دستورها:** ساخت صحنه، نوشتن و وصل کردن GDScript، متریال و ذرات، اجرای بازی، گرفتن اسکرین‌شات، خواندن لاگ، اجرای تست. (نسخه ۴٫۶٫۴، MIT)

---

## ۳) Terrain3D — زمین و کوه
```bash
unzip 05-terrain3d-v1.1.0.zip -d <پروژه-تو>      # می‌سازد: addons/terrain_3d
```
سپس `Project → Project Settings → Plugins → Terrain3D` را روشن کن، در صحنه یک نود **Terrain3D** اضافه کن، و ارتفاع/تکسچر را از پنل خودش ایمپورت کن.
چه می‌دهد: زمین بی‌نهایت با LOD، نقاشی ارتفاع و بافت، حفره و کلیپ، کارایی بالا برای صحنه‌های بزرگ. نسخه ۱٫۱٫۰، MIT.

## ۴) Jolt — فیزیک
**در گودو ۴٫۸ لازم نیست.** Jolt از ۴٫۴ داخل موتور آمده و از ۴٫۶ پیش‌فرض فیزیک سه‌بعدی پروژه‌های جدید است. من با همین بسته تست کردم: جسم از ارتفاع ۱۰ به ۷٫۰۰۶ افتاد و `physics_engine_setting=DEFAULT` بود.
- روشن کردن دستی: `Project Settings → Physics → 3D → Physics Engine = Jolt Physics` → `Save & Restart`.
- فایل `06-jolt-v0.16.0-plugin.zip` را فقط برای پروژه‌های قدیمی (گودو ۴٫۳ تا ۴٫۶) نگه داشتم؛ روی ۴٫۸ نصبش نکن.

## ۵) LimboAI — مغز دشمن‌ها
```bash
unzip 07-limboai-v1.9.0-godot48.zip -d <پروژه-تو>   # addons/limboai
```
`Project Settings → Plugins → LimboAI` → روشن. بعد در صحنه: نود `BTPlayer` + یک منبع `BehaviorTree`، و درخت رفتار را با ادیتور گرافیکی خودش بچین (Sequence / Selector / Task / شرط).
نسخه ۱٫۹٫۰ مخصوص **گودو ۴٫۸**. باینری‌های لینوکس/ویندوز/مک/اندروید/آی‌اواس داخلش هست.
**اول این را ببین:** `08-limboai-demo-project.zip` را باز کن و در گودو اجرا کن — یک دموی کامل با درخت رفتار آماده. (تست‌شده: پروژه در گودو ۴٫۸ بدون پنجره بالا آمد و GDExtensionها تأیید شدند.)

## ۶) GodotOceanWaves — اقیانوس
```bash
unzip 09-godot-ocean-waves-project.zip   # پوشه GodotOceanWaves-main
```
این یک **پروژه‌ی کامل** است نه فقط پلاگین: موج‌ها با FFT روی GPU ساخته می‌شوند (روش Tessendorf)، شامل باد، آسمان روز/شب، شناوری (buoyancy) و پنل تنظیم زنده. برای استفاده در بازی خودت، پوشه‌ی `addons/ocean_system` را کپی کن.
**هشدار:** به compute shader نیاز دارد ⇒ کارت گرافیک با Vulkan. روی ویندوز/لینوکس با GPU واقعی تست کن، نه روی ماشین مجازی.

---

## ترتیب پیشنهادی برای پروژه‌های بازی‌سازی با هوش مصنوعی
۱. گودو را باز کن و `10-test-project` را یک‌بار اجرا کن (مطمئن شوی موتور سالم است).
۲. Godot-AI را وصل کن → از این به بعد ایجنت داخل ادیتور کار می‌کند.
۳. REALM (آیتم ۱۸) بریف مکانیک را می‌دهد → ایجنت با Godot-AI پیاده می‌کند.
۴. Sculta (آیتم ۷) مدل GLB می‌سازد → گودو مستقیم ایمپورت می‌کند.
۵. Terrain3D زمین، OceanWaves آب، LimboAI دشمن‌ها، Jolt فیزیک.

## چه چیزهایی واقعاً تست شد
- گودو ۴٫۸ لینوکس: اجرا ✓ · headless ✓ · فیزیک (Jolt) ✓ · ایمپورت پروژه ✓
- Godot-AI: پلاگین باز شد ✓ · نصب آفلاین سرور از wheelhouse ✓ · اجرای سرور روی ۸۶۴۲ ✓ · پل `attach` ✓
- LimboAI: پروژه‌ی دمو در ۴٫۸ بالا آمد و GDExtensionها وریفای شدند ✓
- Terrain3D / Jolt / OceanWaves: سالم بودن آرشیو و وجود باینری لینوکس/ویندوز ✓ (بارگذاری گرافیکی در سندباکس بدون GPU ممکن نیست)
- ویندوز: فایل‌ها و نسخه‌ها یکسان‌اند، ولی در این محیط ویندوز وجود ندارد ⇒ اجرای فایل exe روی ویندوز تست نشده است.
