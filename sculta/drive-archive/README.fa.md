# Sculta (Forma) — مدل سه‌بعدی با نوشتن متن، برای ایجنت

نسخه **0.5.1** · Rust خالص · مجوز GPL-3.0 · مخزن: `github.com/wrong-nebula/sculta`
فایل‌های این پوشه را با هم نگه دار — همه آفلاین کار می‌کنند.

---

## ۱. چی هست، دقیقاً

یک **موتور مدل‌سازی سه‌بعدی بدون رابط گرافیکی**. مدل را به‌صورت متن می‌نویسی (`Sculta-Pipe`)، خروجی می‌گیری.
خودِ سازنده‌ها توضیحش می‌دهند: «جایگزینِ Blender در حالت headless برای ایجنت‌هاست» — یعنی همان کاری که ایجنت‌ها با پایتون و `bpy` می‌کردند (و شکننده بود)، این با یک فایل ۷ مگابایتی و یک زبان ساده انجام می‌دهد.

| معیار | Blender بی‌رابط (bpy) | Sculta |
|---|---|---|
| حجم نصب | ۹۵۳ مگابایت | **۷ مگابایت** |
| استارت + خروجی GLB | ۱٬۳۰۷ میلی‌ثانیه | **۱۵ میلی‌ثانیه** |
| مصرف توکن مدل زبانی | ۲۹۴ هزار | **۸۴ هزار** |
| نرخ موفقیت | ۷۹٪ | **۹۵–۱۰۰٪** |
| رم | ۲۲۳ مگابایت | **۶–۱۴ مگابایت** |

(این اعداد از مستندات خود پروژه است، نه اندازه‌گیری من.)

**دو فایل اجرایی دارد:**
- `sculta` — خط فرمان
- `sculta-mcp` — سرور MCP، برای وصل شدن به کلود/کورسر/کدکس

---

## ۲. نصب (بدون نصب)

**لینوکس**
```bash
tar xzf sculta-linux-x86_64-musl.tar.gz
chmod +x sculta sculta-mcp
./sculta doctor          # باید OK بدهد
```
**ویندوز**
`sculta-windows-x86_64.zip` را استخراج کن → `sculta.exe doctor`

خروجی واقعی `doctor` روی همین بسته:
```
sculta doctor (0.5.1 linux-x86_64)
  wasm:  not found (optional)   node: v20.20.2   npm: 10.8.2
OK
```

---

## ۳. اولین مدل — کد و خروجی واقعی

فایل `demo/flange.sculta` (یک فلنج ۸۰×۴۰ میلی‌متری با ۴ سوراخ پیچ و یک سوراخ مرکزی):
```
units("mm")
flange = box(80,40,8)
  | mat("brushed_steel", color=(0.55,0.68,0.85), metallic=0.9, roughness=0.25)
  | bevel(all,1.2,2)
  | cut(cyl(10,20))
  | cut(cyl(2.5,20), at=[(-28,-10,0),(-28,10,0),(28,-10,0),(28,10,0)])
```
```bash
./sculta eval demo/flange.sculta --out flange.glb --render flange.png --view quad --draw flange.svg --strict
```
نتیجه‌ی همین اجرا:
```
OK [23.92ms] parts=1 unit=mm
- flange: V=368 F=752 WT=ok NM=0 B=0 g=5 vol=22266.019 size=[80,40,8]
OK lint: 0 findings
```
`WT=ok` = **کاملاً بسته و بدون سوراخ** · `NM=0` = صفر لبه‌ی غیرمنیفولد · `B=0` = صفر مرز باز.
یعنی مدل آماده‌ی چاپ سه‌بعدی و ایمپورت در موتور بازی است.

خروجی‌های نمونه که در پوشه‌ی `demo/` هست (همه ساخته‌شده با همین بسته):
`flange.glb` · `flange.png` (رندر چهارنما) · `flange-section.png` (برش) · `flange.svg` و `flange.pdf` (نقشه‌ی فنی با اندازه‌گذاری) · `flange-mm.stl` (برای پرینت) · `out.3mf` · `gear-plate.*` (چرخ‌دنده + صفحه، نمونه‌ی دوم)

---

## ۴. دستورها

| دستور | کار |
|---|---|
| `eval <file>` | اجرا و خروجی: `--out part.glb` · `--render p.png --view quad\|iso\|front… --mode shaded\|section\|wire\|scale` · `--draw p.svg` · `--strict` · `--scene` |
| `render` | فقط رندر PNG (بدون GPU — رندر استودیویی نرم‌افزاری) |
| `draw` | نقشه‌ی فنی برداری SVG یا PDF با اندازه‌گذاری |
| `inspect <mesh>` | تحلیل هر فایل سه‌بعدی: watertight، ضخامت دیوار (min/p01/med)، سوراخ‌ها، صفحه‌ها، تقارن، حجم |
| `convert` | تبدیل فرمت/واحد/محور: `--to-unit mm` · `--from-up y` · `--merge` · `--repair` |
| `lint` | بررسی کیفیت بدون ساخت — `--critique` هم دارد |
| `spec` | مستند زبان (موضوع‌ها: `patterns deform curves uv remesh scene stdlib limits`) |
| `doctor` | سلامت نصب |

---

## ۵. زبان مدل‌سازی

**پایه‌ها:** `box cyl cone sphere icosphere torus pipe revolve extrude2d loft sheet gear arc_tube tube thread text3d` + پایه‌های دوبعدی `rect2d circle2d ellipse2d slot2d regpoly2d`
**عملیات:** `add cut intersect union mirror array radial shell subsurf bevel extrude inset move rot scale align on smooth_add smooth_cut` (بلندینگ نرم) `repair decimate pattern_linear pattern_radial`
**انتخاب‌گر معنایی** (نقطه‌ی قوتش): `vertical` `top` `bottom` `sides` `top_rim` `bottom_rim` `outer_rim` `sharp` `seam` `between(a,b)` — بدون شمردن شماره‌ی وجه.
**قرارداد هندسی:** `assert volume(p) > 900, "too small"` — اگر رد شود، همه‌چیز **خودکار برمی‌گردد** و اختلاف دقیق را می‌گوید:
```
ERR: line 3: invariant violation on 'assert': too small
     (expected 500.568776 > 900.000000 (delta=-399.431224)) (auto-rolled back)
```
**واحد:** پیش‌فرض متر است، `units("mm")` بگذار. ⚠️ GLB همیشه متر می‌ماند — برای پرینت سه‌بعدی حتماً با `--to-unit mm` تبدیل کن (تست کردم: `size=[80.00,40.00,8.00]`).

---

## ۶. فرمت‌ها (تبدیل دوطرفه)

`glb gltf obj stl 3mf ply off usda usdz dae amf x3d wrl fbx vox dxf svg png` + `pdf step stp` (خروجی B-Rep) + `.blend` (با پل Blender)
هر کدام: ورود و خروج. در تست، تبدیل GLB→STL/OBJ/3MF/USDZ هر کدام **۱٫۵ میلی‌ثانیه** طول کشید و هر چهار خروجی `WT=ok` بودند.

---

## ۷. برای ایجنت (MCP)

`sculta-mcp` روی stdio کار می‌کند و **۴ ابزار** دارد (با handshake واقعی تست شد):

| ابزار | کار |
|---|---|
| `eval` | اجرای Sculta-Pipe، خروجی گرفتن، strict و auto-lint |
| `inspect` | تحلیل مش و حقایق هندسی |
| `tx` | تراکنش/اسنپ‌شات — تغییر بده و اگر بد شد برگرد |
| `export` | خروجی به هر فرمت |

کانفیگ آماده در `mcp/` هست:
```json
{ "mcpServers": { "sculta": { "command": "/مسیر-کامل/sculta-mcp", "args": [] } } }
```

---

## ۸. محدودیت‌ها (بی‌پرده)

- **رابط گرافیکی ندارد.** برای دیدن مدل باید رندر PNG بگیری یا فایل را در گودو/ویور باز کنی.
- **پلیهدرال است، نه CAD پارامتریک واقعی.** برای پیچ و مهره و قطعه‌ی مکانیکی خوب است، ولی برای ماشین‌آلات دقیق با تلرانس، B-Rep لازم است (`sculta-cad` جداست).
- **رندر ساده است** (استودیو، clay، بدون PBR واقعی). برای تکسچر و لایتینگ حرفه‌ای، Material Maker + گودو.
- **`fbx` فقط import** می‌شود؛ خروجی FBX و ورود `.blend` به Blender محلی نیاز دارد.
- `--out /dev/null` کار نمی‌کند (پسوند لازم است) — مسیر واقعی بده.
- نسخه‌ی **ویندوز در این محیط تست نشده** (ویندوز موجود نبود)؛ فایل و نسخه یکی است.

---

## ۹. جای این ابزار در زنجیره‌ی پروژه‌ی تو

```
REALM (بریف مکانیک) → Godot-AI (پیاده‌سازی در ادیتور)
        ↓
Sculta (پروپ و قطعه‌ی سه‌بعدی: GLB/STL)  →  گودو (ایمپورت مستقیم GLB)
        ↓
Material Maker / Pixelorama (تکسچر و پیکسل‌آرت → گودو)
```
بهترین کاربرد: ایجنت فایل `.sculta` را می‌نویسد → `lint` → `inspect --json` می‌خواند → اگر بسته نبود اصلاح می‌کند → GLB می‌دهد → گودو برمی‌دارد. همه‌ی عددها ماشین‌خوان‌اند، پس ایجنت کورکورانه کار نمی‌کند.

## ۱۰. چه چیزهایی واقعاً تست شد
- `eval` با واحد mm، خروجی GLB + رندر quad + نقشه SVG ✓ · `lint --critique` = ۰ ایراد ✓
- رندر `--mode section` (برش) ✓ · `draw` خروجی SVG و PDF ✓
- تبدیل به STL/OBJ/3MF/USDZ ✓ و STL با واحد mm ✓
- `inspect` روی GLB (سوراخ‌ها، ضخامت دیوار، تقارن) ✓
- `assert` با بازگشت خودکار و اختلاف دقیق ✓
- `sculta-mcp` handshake + `tools/list` (۴ ابزار) ✓
- `doctor` = OK ✓
