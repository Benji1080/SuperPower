# Prompt Master — نسخه پلاگین ChatGPT

بازسازی اسکیل `prompt-master` (نسخه 1.8.2، لایسنس MIT، نویسنده اصلی: Nidhin Joseph Nelson) به شکل پلاگین قابل‌نصب در ChatGPT.
مخزن اصلی: https://github.com/nidhinjs/prompt-master

## ساختار

```
prompt-master/
├── plugin.json                      # مانیفست پلاگین (فرمت Agent Plugins + extensions.com.openai)
├── marketplace.example.json         # نمونه برای نصب لوکال
├── LICENSE
└── skills/prompt-master/
    ├── SKILL.md                     # هسته: قوانین، استخراج نیت، عیب‌یابی، خروجی
    └── references/
        ├── tool-routing.md          # راهنمای هر ابزار (فقط بخش ابزار هدف خوانده می‌شود)
        ├── templates.md             # قالب‌های A تا N
        └── patterns.md              # ۳۷ الگوی خراب‌کننده پرامپت
```

## تغییرات نسبت به نسخه اصلی

- SKILL.md از حدود ۳۳ کیلوبایت به هسته‌ای کوچک‌تر تبدیل شد؛ بخش مسیریابی ابزارها به `references/tool-routing.md` رفت تا ChatGPT فقط بخش لازم را بخواند.
- بخش‌های OpenAI/ChatGPT/Codex در تول‌روتینگ اول آمده‌اند.
- قانون اولویت اضافه شد: دستور صریح کاربر بر پیش‌فرض‌های اسکیل مقدم است (به‌جز قوانین ایمنی).
- قانون زبان اضافه شد: پاسخ و یادداشت به زبان کاربر (فارسی)، پرامپت نهایی به زبان کاربر مگر ابزار هدف با انگلیسی بهتر کار کند.
- description شامل عبارت‌های فارسی شد تا فعال‌سازی خودکار بهتر کار کند.
- Model Recency Gate به جستجوی وب ChatGPT اشاره می‌کند.
- متن‌های مخصوص Claude.ai (نصب، «Claude parses XML») حذف یا خنثی شد. محتوای تکنیکی بقیه تغییری نکرده است.

## نصب (نصب لوکال با مارکت‌پلیس شخصی)

1. پوشه `prompt-master` را کپی کن به `~/.codex/plugins/prompt-master`
2. فایل `~/.agents/plugins/marketplace.json` را بساز یا به‌روز کن (نمونه: `marketplace.example.json`؛ مقدار `source.path` باید نسبت به ریشه مارکت‌پلیس و با `./` شروع شود و به پوشه پلاگین اشاره کند).
3. اپ دسکتاپ ChatGPT را ببند و دوباره باز کن.
4. برو به Plugins Directory، مارکت‌پلیس را انتخاب کن و Prompt Master را نصب کن.
5. در یک چت جدید تست کن: `@prompt-master یک پرامپت Midjourney برای سامورایی زیر باران بنویس`

## انتشار برای ورک‌اسپیس (فقط ادمین)

chatgpt.com/plugins ← Personal ← منوی سه‌نقطه پلاگین ← Publish ← انتخاب نقش‌ها.

## فقط به‌عنوان اسکیل

اگر فقط اسکیل می‌خواهی، پوشه `skills/prompt-master` را zip کن و در بخش Skills چت‌جی‌پی‌تی آپلود کن.
