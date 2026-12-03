# Before / After Prompt Examples

Reference examples showing how `/superpower` improves execution reliability while reducing input and output token waste.

## Example 1: Persian general ChatGPT task (Quality + Output Control)

**Raw request:**
> سلام من یه متن طولانی دارم می‌خوام خلاصه کنی خیلی خوب و حرفه‌ای باشه و نکته‌های مهمش رو بگی و حواست باشه چیزی از قلم نیفته و مرتب باشه.

**Optimized prompt:**
```text
متن زیر را با تمرکز بر تصمیم‌ها، اعداد کلیدی و اقدام‌های لازم خلاصه کن.
ساختار خروجی:
- ایده اصلی: ۱ جمله
- نکات کلیدی: حداکثر ۵ بولت کوتاه (هر بولت حداکثر ۱۵ کلمه)
- اقدام‌های بعدی: در صورت وجود، فهرست موردی
قیدها: بدون مقدمه و جمع‌بندی اضافی؛ فقط بر اساس متن داده‌شده بنویس و موردی اضافه نکن.
[متن را اینجا قرار دهید]
```
**Why it works:** Removes vague adjectives («خیلی خوب و حرفه‌ای»), prevents hallucinated additions, and caps output length to eliminate verbose padding.

---

## Example 2: Technical API / Extraction (Cross-lingual Token Economy + Caching Order)

**Raw request (Persian, verbose):**
> تو یک دستیار هوشمند بسیار دقیق و حرفه‌ای هستی که باید فاکتورهای فارسی زیر را بخوانی و اطلاعاتش رو در بیاری و به من JSON بدی و هیچ توضیح اضافه ننویسی و اگر مبلغی نبود null بذاری و تاریخ هم میلادی باشه.

**Optimized prompt (API-ready, static prefix first):**
```text
Extract invoice fields into valid JSON only (no markdown or prose).
Schema: {"vendor": string|null, "date_iso": "YYYY-MM-DD"|null, "total": number|null, "currency": string|null}
Rules:
- Convert Persian/Jalali dates to ISO YYYY-MM-DD.
- Use null for missing or illegible fields; never guess.
Input:
[INVOICE_TEXT]
```
**Why it works:** Static contract and schema come first (cache-friendly), English instruction scaffold reduces input tokens, and `JSON only` eliminates output prose.

---

## Example 3: Coding Agent Task (Scope + Delta Output)

**Raw request:**
> توی پروژه من یه باگ هست وقتی کاربر لاگین می‌کنه ریدایرکت نمیشه، کد رو درست کن و همه فایل‌ها رو برام بفرست و کامل توضیح بده.

**Optimized prompt:**
```text
Goal: Fix the post-login redirect failure without altering unrelated auth flows.
Workflow:
1. Inspect the login handler, session/token state, and router redirect logic first.
2. Apply the minimal root-cause fix preserving existing project conventions.
Constraints: Do not add dependencies or refactor unrelated files. Ask before changing auth schemas or environment config.
Acceptance: Verify the redirect path and run relevant existing tests/lint.
Output: Summarize root cause in 2 lines, list changed files, show only modified code/diff, and report actual check results.
```
**Why it works:** Replaces "send all files and explain everything" (massive output token waste) with targeted inspection, clear safety boundaries, and delta-only reporting.

---

## Example 4: Prompt Repair & Compression

**Bloated input prompt (74 words):**
> You are an elite senior copywriter with 20 years of experience in B2B SaaS marketing. Please think step by step very carefully and make sure you don't miss anything. I need you to write 3 LinkedIn post hooks for our new AI analytics tool. Do not use emojis, do not use hashtags, do not sound salesy, do not write long paragraphs, and make sure the tone is sharp and modern. Also explain why each hook works.

**Compressed & upgraded prompt (38 words):**
```text
Write 3 LinkedIn post hooks for a B2B SaaS analytics tool.
Tone: sharp, modern, non-promotional.
Constraints: <=20 words per hook; no emojis or hashtags.
Include 1 short sentence per hook explaining its angle. Do not add intro or outro text.
```
**Why it works:** Strips decorative persona, hidden-reasoning phrasing, and redundant negatives while preserving every real constraint and bounding output length.
