# STATE-REPORT — Resana · فاز ۳ — v9 (2026-12-21 UTC)
آخرین بروزرسانی: پس از آنالیز+آچارکشی مستقل دور ۸ روی خودِ اپ و نصب پایدار Chromium.

## Round 8b (این نوبت) — چه شد
- **Chromium نصب پایدار:** از بستهٔ npm `@sparticuz/chromium` (میزبان مجاز) با brotli به `~/.local/chromium` (باینری 221MB + lib al2023 + swiftshader + fonts) + رپر `~/.local/bin/chromium` (LD_LIBRARY_PATH/FONTCONFIG) → `Chromium 158.0.8127.0` ✅ (قبل از آن: هیچ مرورگری در سندباکس نبود).
- **git نوبت تازه هم‌تراز شد:** shallow clone روی base 54cd12b با کارِ نوبت‌های قبلی در tree؛ با `fetch` + اثبات یکسانی ۶ فایل untracked با origin + `git reset origin/arena/4a70583d-resana` → HEAD=71a5c36 تمیز.
- **آنالیز + آچارکشی دور ۸ (۴ یافتهٔ جدید، همه بسته):**
  - ۸-A (P1) دفترچهٔ استیج غیراتمی → `write` با tmp+rename اتمی + قرنطینهٔ فایل خراب به `.corrupt`.
  - ۸-B (P2) اعلان یتیم سرویس پس از stop → پرچم `@Volatile running` + درِ بستهٔ `updateProgress` + `cancel(NOTIF_ID)` در `stop`.
  - ۸-C (P1) NPE مسابقه‌ای جریان QR (`delay(400)` بعد از بررسی null و `connectedId!!`) → گرفتن `ep` قبل از delay + شرط `connectedId == ep`.
  - ۸-D (P3) پوشه‌های خالیِ `prune` → حذف والدِ خالی تا ریشهٔ `staging/`.
- **راستی‌آزمایی:** هسته `ALL 175 CORE CHECKS PASSED (20 groups)`؛ دود-تست kotlinc بدون classpath در برابر baseline (۳۹۲ پیام یکتا) = **فقط −۱ (همان smart-cast الگوی `!!`)، ۰ syntax، ۰ پیام جدید**؛ خطاهای بازه‌های ویرایش = کاسکید کلاس‌های غایب اندروید.
- **کامیت و پوش:** `d00dd19` روی `arena/4a70583d-resana` (fast-forward از 71a5c36) — ۵ فایل (۳ کد + سند ۰۹ + STATE.md).
- **اسناد:** `09-ARENA-AUDIT-FA.md` بخش «دور ۸» + ردیف تاریخچه؛ STATE.md یک بند [x] جدید.
- **نکتهٔ ابزاری:** کانال تحویل تصویر read_file در چندخوانی ممکن است قاب جابه‌جا بدهد — بازبینی با contact-sheet تکی/present_file. ماژول drive پایتونی پاک است؛ XP-049 و بلوک MESSAGES نوبت قبل به‌صورت کامنت ثبت شدند (مهاجرت به بدنه در نوبت بعد).

## وضعیت
- شاخه `arena/4a70583d-resana` @ `d00dd19` (pushed)؛ main @ b0aa27d؛ ادغام جدید فقط با اجازه صریح.
- تست هسته: `ALL 175 CORE CHECKS PASSED (20 groups)`.
- APK: artifacts/Rasana-1.0.11.apk · یافته‌های باز سند ۰۹: #6 (بنچمارک دو گوشی) و #7 گام ۲ (Compose) — هر دو نیازمند دستگاه/بیلد واقعی.
- UI وفادار HTML: ui-preview/ + screenshots/html/ (۷ صفحه + contact-sheet) + پیش‌نمایش پورت 8765.

## شناسه‌های Drive
XP `1gXwgApUXQydbWFG84D1Qu9h0y376D-uv` · STATE `1MqzCLN0A1v120-WbyNrnyvCz2iq4i3NP` · 09 `16qxmuUv7PrrTe8SGUYhnLeBkXprY8X62` · MESSAGES `19EkRfSqzuLW-t2UJRdIePKhyzAiXMmux` · zip `1J3iJN49totd5VNzjqAAMyoSwU2U03D30` · APK `1JyEUU7fmtVP2BFZ9aPNuTmkt54xCGa3T` · key-backup `12fSCwR7oK8RXew_TVrVvcM10R8NIbNXi`.
