<!-- cover-section:start -->
<p align="center"><img src="docs/cover.png" alt="مولّد الفواتير العربي — Arabic Invoice Generator" width="100%"></p>

## مولّد الفواتير العربي — Arabic Invoice Generator

يحوّل بيانات فاتورة إلى فاتورة عربية RTL أنيقة جاهزة للطباعة وحفظها PDF.

### المشكلة
فواتير يدوية بطيئة وكتابة المبلغ بالحروف (التفقيط) عرضة للخطأ.

### الحل
تفقيط تلقائي «ستة وثلاثون ألفاً ومائتان وخمسون ريالاً فقط لا غير» وحسابات Decimal دقيقة مع خصم وضريبة.

### أمثلة ومميزات
- أصناف وكميات وأسعار، إجمالي رقمي وحرفي، طباعة فورية.

**التقنيات:** Python قياسي فقط، Decimal، HTML للطباعة.

> Turns invoice data into an elegant print-ready Arabic RTL invoice with automatic amount-in-words (tafqeet) and exact Decimal math.

---
<!-- cover-section:end -->

# مولّد الفواتير العربي — Arabic Invoice Generator

يحوّل بيانات فاتورة (JSON) إلى فاتورة عربية RTL أنيقة جاهزة للطباعة
وحفظها PDF من المتصفح، مع **التفقيط**: كتابة المبلغ بالحروف العربية
تلقائياً («خمسة آلاف ومائة وخمسة وأربعون ريال فقط لا غير»).
**بلا أي مكتبات خارجية** — Python القياسي فقط، وحسابات Decimal دقيقة.

## المميزات
- أصناف وكميات وأسعار، خصم، وضريبة قيمة مضافة بنسبة قابلة للضبط
- تفقيط عربي كامل: آحاد وعشرات ومئات وآلاف وملايين ومليارات
- تقريب مصرفي صحيح (ROUND_HALF_UP) بلا أخطاء الفاصلة العائمة
- حماية من حقن HTML في كل الحقول
- عيّنة جاهزة في `samples/` (JSON + الفاتورة المولّدة)
- ٩ اختبارات آلية (`python3 tests/test_invoice.py`)

## التشغيل
```bash
python3 src/invoice.py samples/sample-invoice.json -o invoice.html
# افتح invoice.html في المتصفح ← طباعة ← حفظ PDF
```

## حدود صريحة
المخرج HTML مهيأ للطباعة؛ حفظ PDF يتم من المتصفح بخطوطه العربية السليمة
بدل تضمين خطوط مشوّهة. توليد PDF مباشر من الخادم توسعة ممكنة عند الطلب.

---

# Arabic Invoice Generator (English)

Turns invoice data (JSON) into an elegant Arabic RTL invoice, print-ready
and savable as PDF from the browser, with automatic **amount-in-words**
(tafqeet) in Arabic. **Zero dependencies** — Python standard library only,
with exact Decimal arithmetic.

Features: line items, discount, configurable VAT, full Arabic tafqeet
(units to billions), correct half-up rounding, HTML-escaping on every
field, a ready sample in `samples/`, and 9 automated tests
(`python3 tests/test_invoice.py`).

Run: `python3 src/invoice.py samples/sample-invoice.json -o invoice.html`,
then open it and print to PDF.

Honest limits: output is print-ready HTML; PDF is saved via the browser so
Arabic shaping stays correct. Direct server-side PDF is an on-request
extension.

MIT License — Abdulaleem Al-Rofaid
