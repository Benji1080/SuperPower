

<div dir="rtl" align="right">

<h1 dir="rtl">SuperPower (<bdi dir="ltr">/superpower</bdi>)</h1>

<p dir="rtl">
اسکیل و پلاگین ساخت، ارتقا، فشرده‌سازی و مرحله‌بندی پرامپت برای <bdi dir="ltr">ChatGPT</bdi>، <bdi dir="ltr">API</bdi>ها، ابزارهای کدنویسی، تولید تصویر و ویدئو، پژوهش و ایجنت‌ها.
</p>

<p dir="rtl">
برای نسخه انگلیسی مستندات به <a href="README.en.md"><bdi dir="ltr">README.en.md</bdi></a> و برای فهرست تغییرات به <a href="CHANGELOG.md"><bdi dir="ltr">CHANGELOG.md</bdi></a> مراجعه کنید.
</p>

<p dir="rtl">
<strong>هدف:</strong> تبدیل درخواست خام یا پرامپت طولانی به پرامپتی دقیق، قابل‌اجرا، متناسب با ابزار مقصد و <strong>کم‌مصرف از نظر توکن (ورودی و خروجی)</strong>؛ فقط با نوشتن <code dir="ltr">/superpower</code> در ابتدای درخواست.
</p>

<h2 dir="rtl">نصب و استفاده با <bdi dir="ltr">/superpower</bdi></h2>

<ul dir="rtl">
<li dir="rtl">
<strong><bdi dir="ltr">ChatGPT Skill:</bdi></strong>
پوشه <code dir="ltr">skills/superpower</code> را به‌عنوان <bdi dir="ltr">Skill</bdi> بارگذاری کنید و در چت با <code dir="ltr">/superpower</code> صدایش بزنید.
</li>
<li dir="rtl">
<strong><bdi dir="ltr">Custom Instructions (سریع‌ترین روش در ChatGPT):</bdi></strong>
متن آماده و فشرده در <code dir="ltr">presets/custom-instructions.md</code> را در بخش <bdi dir="ltr">Personalization → Custom Instructions</bdi> جای‌گذاری کنید تا با نوشتن <code dir="ltr">/superpower</code> فعال شود.
</li>
<li dir="rtl">
<strong><bdi dir="ltr">Custom GPT یا ChatGPT Projects:</bdi></strong>
از دستورالعمل‌های آماده در <code dir="ltr">presets/custom-gpt.md</code> یا <code dir="ltr">presets/chatgpt-projects.md</code> استفاده کنید.
</li>
<li dir="rtl">
<strong><bdi dir="ltr">Plugin / Marketplace محلی:</bdi></strong>
مخزن را با نام <bdi dir="ltr">SuperPower</bdi> در کنار فایل <bdi dir="ltr">marketplace</bdi> قرار دهید و <code dir="ltr">marketplace.example.json</code> را تنظیم کنید.
</li>
</ul>

<h2 dir="rtl">ساختار پروژه</h2>

<ul dir="rtl">
<li dir="rtl"><code dir="ltr">skills/superpower/SKILL.md</code>: هسته، دستور <code dir="ltr">/superpower</code>، اصول کیفیت و چرخه فشرده‌سازی</li>
<li dir="rtl"><code dir="ltr">skills/superpower/references/token-optimization.md</code>: تکنیک‌های کاهش توکن ورودی و خروجی، اقتصاد دوزبانه و چیدمان <bdi dir="ltr">Prompt Caching</bdi></li>
<li dir="rtl"><code dir="ltr">skills/superpower/references/tool-routing.md</code>: راهنمای سبک‌وزن انتخاب و تطبیق ابزار و سطح اجرا</li>
<li dir="rtl"><code dir="ltr">skills/superpower/references/templates.md</code>: جدول انتخاب سریع و ۹ قالب ماژولار، از جمله قالب فوق‌فشرده و <bdi dir="ltr">Prompt Chaining</bdi></li>
<li dir="rtl"><code dir="ltr">skills/superpower/references/patterns.md</code>: خطاهای رایج، الگوهای هدررفت توکن و روش اصلاح</li>
<li dir="rtl"><code dir="ltr">skills/superpower/references/examples.md</code>: نمونه‌های واقعی قبل و بعد</li>
<li dir="rtl"><code dir="ltr">presets/</code>: نسخه‌های آماده برای <bdi dir="ltr">Custom Instructions</bdi>، <bdi dir="ltr">Custom GPT</bdi> و <bdi dir="ltr">Projects</bdi></li>
<li dir="rtl"><code dir="ltr">evals/prompt-evals.json</code>: سناریوهای تست رفتاری برای بررسی کیفیت و ایمنی</li>
<li dir="rtl"><code dir="ltr">docs/</code>: پیش‌نمایش تاریک و راست‌چین با مقایسه تعاملی و ابزارک بررسی پرامپت</li>
<li dir="rtl"><code dir="ltr">scripts/validate.py</code>: اعتبارسنجی فایل‌ها، بودجه حجم اسکیل، محدودیت کاراکتر <bdi dir="ltr">preset</bdi>ها و دارایی‌های وب</li>
</ul>

<h2 dir="rtl">اصول کلیدی</h2>

<ul dir="rtl">
<li dir="rtl"><strong>بیشترین کیفیت با کمترین توکن:</strong> حذف مطالب غیرضروری، قیدهای تکراری و مهار پرگویی خروجی مدل با روش‌هایی مانند <code dir="ltr">no preamble</code>، <code dir="ltr">delta-only</code> و <code dir="ltr">length cap</code>.</li>
<li dir="rtl"><strong>سؤال حداقلی:</strong> فقط وقتی سؤال می‌پرسد که اطلاعات مفقود نتیجه را واقعاً تغییر دهد.</li>
<li dir="rtl"><strong>پرهیز از حدس‌زدن:</strong> نام مدل، قابلیت، پارامتر یا شناسه <bdi dir="ltr">API</bdi> حدس زده نمی‌شود.</li>
<li dir="rtl"><strong>تقسیم هوشمند کارهای سنگین:</strong> برای وظایف چندمرحله‌ای به‌جای یک پرامپت شلوغ، از <bdi dir="ltr">Prompt Chaining</bdi> استفاده می‌شود.</li>
<li dir="rtl"><strong>امنیت و دقت:</strong> جداسازی داده از دستورالعمل، حفاظت از کلیدها و تعیین معیار موفقیت روشن.</li>
</ul>

<h2 dir="rtl">مجوز</h2>

<p dir="rtl">
این پروژه تحت مجوز <bdi dir="ltr">MIT</bdi> منتشر شده است؛ با حفظ انتساب و رعایت شرایط فایل <a href="LICENSE"><bdi dir="ltr">LICENSE</bdi></a>.
</p>

<p dir="rtl">
نسخه پایه: <a href="https://github.com/nidhinjs/prompt-master"><bdi dir="ltr">Nidhin Joseph Nelson / prompt-master</bdi></a>.
</p>

</div>

