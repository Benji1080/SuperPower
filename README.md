

<div dir="rtl">

# SuperPower (`/superpower`)

اسکیل و پلاگین ساخت، ارتقا، فشرده‌سازی و مرحله‌بندی پرامپت برای ChatGPT، APIها، ابزارهای کدنویسی، تولید تصویر و ویدئو، پژوهش و ایجنت‌ها.

> برای نسخه انگلیسی مستندات به [README.en.md](README.en.md) و برای فهرست تغییرات به [CHANGELOG.md](CHANGELOG.md) مراجعه کنید.

**هدف:** تبدیل درخواست خام یا پرامپت طولانی به پرامپتی دقیق، قابل‌اجرا، متناسب با ابزار مقصد و **کم‌مصرف از نظر توکن (ورودی و خروجی)**؛ فقط با نوشتن `/superpower` در ابتدای درخواست.

## نصب و استفاده با `/superpower`

- **ChatGPT Skill:** پوشه `skills/superpower` را به‌عنوان Skill بارگذاری کنید و در چت با `/superpower` صدایش بزنید.
- **Custom Instructions (سریع‌ترین روش در ChatGPT):** متن آماده و فشرده در `presets/custom-instructions.md` را در بخش *Personalization → Custom Instructions* جای‌گذاری کنید تا با نوشتن `/superpower` فعال شود.
- **Custom GPT یا ChatGPT Projects:** از دستورالعمل‌های آماده در `presets/custom-gpt.md` یا `presets/chatgpt-projects.md` استفاده کنید.
- **Plugin / Marketplace محلی:** مخزن را با نام `SuperPower` در کنار فایل marketplace قرار دهید و `marketplace.example.json` را تنظیم کنید.

## ساختار پروژه

- `skills/superpower/SKILL.md`: هسته، دستور `/superpower`، اصول کیفیت و چرخه فشرده‌سازی
- `skills/superpower/references/token-optimization.md`: تکنیک‌های کاهش توکن ورودی و خروجی، اقتصاد دوزبانه و چیدمان Prompt Caching
- `skills/superpower/references/tool-routing.md`: راهنمای سبک‌وزن انتخاب و تطبیق ابزار و سطح اجرا
- `skills/superpower/references/templates.md`: جدول انتخاب سریع و ۹ قالب ماژولار، از جمله قالب فوق‌فشرده و Prompt Chaining
- `skills/superpower/references/patterns.md`: خطاهای رایج، الگوهای هدررفت توکن و روش اصلاح
- `skills/superpower/references/examples.md`: نمونه‌های واقعی قبل و بعد
- `presets/`: نسخه‌های آماده برای Custom Instructions، Custom GPT و Projects
- `evals/prompt-evals.json`: سناریوهای تست رفتاری برای بررسی کیفیت و ایمنی
- `docs/`: پیش‌نمایش تاریک و راست‌چین با مقایسه تعاملی و ابزارک بررسی پرامپت
- `scripts/validate.py`: اعتبارسنجی فایل‌ها، بودجه حجم اسکیل، محدودیت کاراکتر presetها و دارایی‌های وب

## اصول کلیدی

- **بیشترین کیفیت با کمترین توکن:** حذف حشو، قیدهای تکراری و مهار پرگویی خروجی مدل (`no preamble`, `delta-only`, `length cap`).
- **سؤال حداقلی:** فقط وقتی سؤال می‌پرسد که اطلاعات مفقود نتیجه را واقعاً تغییر دهد.
- **پرهیز از حدس‌زدن:** نام مدل، قابلیت، پارامتر یا شناسه API حدس زده نمی‌شود.
- **تقسیم هوشمند کارهای سنگین:** برای وظایف چندمرحله‌ای به‌جای یک پرامپت شلوغ، از Prompt Chaining استفاده می‌شود.
- **امنیت و دقت:** جداسازی داده از دستورالعمل، حفاظت از کلیدها و تعیین معیار موفقیت روشن.

## مجوز

MIT؛ با حفظ انتساب و شرایط فایل [LICENSE](LICENSE).

نسخه پایه: [Nidhin Joseph Nelson / prompt-master](https://github.com/nidhinjs/prompt-master).

</div>

