"""Arabic invoice generator — print-ready RTL HTML (save as PDF from browser).

Standard library only. Features: line items, discount, VAT, amount-in-words
(التفقيط) in Arabic, company/customer blocks, JSON input, CLI.
"""
from __future__ import annotations

import html
import json
from decimal import ROUND_HALF_UP, Decimal

ONES = ["", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة",
        "ثمانية", "تسعة", "عشرة", "أحد عشر", "اثنا عشر", "ثلاثة عشر",
        "أربعة عشر", "خمسة عشر", "ستة عشر", "سبعة عشر", "ثمانية عشر",
        "تسعة عشر"]
TENS = ["", "", "عشرون", "ثلاثون", "أربعون", "خمسون", "ستون", "سبعون",
        "ثمانون", "تسعون"]
HUNDREDS = ["", "مائة", "مائتان", "ثلاثمائة", "أربعمائة", "خمسمائة",
            "ستمائة", "سبعمائة", "ثمانمائة", "تسعمائة"]
SCALES = [("", "", ""), ("ألف", "ألفان", "آلاف"),
          ("مليون", "مليونان", "ملايين"), ("مليار", "ملياران", "مليارات")]


def _under_1000(n: int) -> str:
    parts = []
    if n >= 100:
        parts.append(HUNDREDS[n // 100])
        n %= 100
    if n >= 20:
        unit, ten = n % 10, n // 10
        if unit:
            parts.append(f"{ONES[unit]} و{TENS[ten]}")
        else:
            parts.append(TENS[ten])
    elif n:
        parts.append(ONES[n])
    return " و".join(parts)


def tafqeet(amount) -> str:
    """Arabic amount in words, e.g. 1234 -> 'ألف ومائتان وأربعة وثلاثون'."""
    n = int(Decimal(str(amount)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    if n < 0:
        raise ValueError("المبلغ لا يكون سالباً")
    if n == 0:
        return "صفر"
    groups = []
    while n:
        groups.append(n % 1000)
        n //= 1000
    if len(groups) > len(SCALES):
        raise ValueError("المبلغ أكبر من النطاق المدعوم")
    parts = []
    for i in range(len(groups) - 1, -1, -1):
        group = groups[i]
        if not group:
            continue
        singular, dual, plural = SCALES[i]
        if i == 0:
            parts.append(_under_1000(group))
        elif group == 1:
            parts.append(singular)
        elif group == 2:
            parts.append(dual)
        elif 3 <= group <= 10:
            parts.append(f"{_under_1000(group)} {plural}")
        else:
            parts.append(f"{_under_1000(group)} {singular}")
    return " و".join(parts)


def money(value) -> str:
    return f"{Decimal(str(value)):,.2f}"


def compute(items, discount=0, tax_rate=0):
    """Return (lines, subtotal, discount, tax, total) as Decimals."""
    lines, subtotal = [], Decimal("0")
    for item in items:
        qty = Decimal(str(item["qty"]))
        price = Decimal(str(item["price"]))
        if qty <= 0 or price < 0:
            raise ValueError("الكمية والسعر يجب أن يكونا موجبين")
        line_total = (qty * price).quantize(Decimal("0.01"), ROUND_HALF_UP)
        subtotal += line_total
        lines.append({**item, "qty": qty, "price": price,
                      "line_total": line_total})
    discount = Decimal(str(discount))
    if discount < 0 or discount > subtotal:
        raise ValueError("الخصم يجب أن يكون بين صفر والإجمالي")
    tax = ((subtotal - discount) * Decimal(str(tax_rate))).quantize(
        Decimal("0.01"), ROUND_HALF_UP)
    total = subtotal - discount + tax
    return lines, subtotal, discount, tax, total


def render_html(invoice: dict) -> str:
    lines, subtotal, discount, tax, total = compute(
        invoice["items"], invoice.get("discount", 0),
        invoice.get("tax_rate", 0))
    currency = html.escape(str(invoice.get("currency", "ريال")))
    rows = "\n".join(
        f"<tr><td>{i}</td><td>{html.escape(str(l['name']))}</td>"
        f"<td>{l['qty']:g}</td><td>{money(l['price'])}</td>"
        f"<td>{money(l['line_total'])}</td></tr>"
        for i, l in enumerate(lines, 1))
    tax_pct = Decimal(str(invoice.get("tax_rate", 0))) * 100
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>فاتورة {html.escape(str(invoice.get('number', '')))}</title>
<style>
body{{font-family:system-ui,'Segoe UI',Tahoma,sans-serif;color:#111827;
 max-width:800px;margin:24px auto;padding:0 16px}}
header{{display:flex;justify-content:space-between;border-bottom:3px solid #14532d;
 padding-bottom:12px}}h1{{color:#14532d;margin:0}}
table{{width:100%;border-collapse:collapse;margin:16px 0}}
th{{background:#14532d;color:#fff}}td,th{{padding:9px;border:1px solid #d1d5db;
 text-align:right}}
.totals{{margin-inline-start:auto;width:300px}}.totals td{{border:0}}
.grand{{font-weight:800;font-size:18px;color:#14532d}}
.words{{background:#f0fdf4;border:1px solid #bbf7d0;padding:10px;border-radius:8px}}
@media print{{body{{margin:0}}}}
</style></head><body>
<header><div><h1>{html.escape(str(invoice.get('company', 'شركتي')))}</h1>
<div>{html.escape(str(invoice.get('company_info', '')))}</div></div>
<div><strong>فاتورة رقم:</strong> {html.escape(str(invoice.get('number', '—')))}<br>
<strong>التاريخ:</strong> {html.escape(str(invoice.get('date', '—')))}</div></header>
<p><strong>العميل:</strong> {html.escape(str(invoice.get('customer', '—')))}</p>
<table><thead><tr><th>#</th><th>الصنف</th><th>الكمية</th><th>سعر الوحدة</th>
<th>الإجمالي</th></tr></thead><tbody>{rows}</tbody></table>
<table class="totals">
<tr><td>المجموع الفرعي</td><td>{money(subtotal)} {currency}</td></tr>
<tr><td>الخصم</td><td>{money(discount)} {currency}</td></tr>
<tr><td>الضريبة ({tax_pct:g}%)</td><td>{money(tax)} {currency}</td></tr>
<tr class="grand"><td>الإجمالي المستحق</td><td>{money(total)} {currency}</td></tr>
</table>
<p class="words"><strong>المبلغ كتابةً:</strong> {tafqeet(total)} {currency} فقط لا غير.</p>
<p>{html.escape(str(invoice.get('notes', 'شكراً لتعاملكم معنا.')))}</p>
</body></html>"""


def main(argv=None):
    import argparse
    import pathlib
    parser = argparse.ArgumentParser(description="Arabic invoice generator")
    parser.add_argument("input", help="JSON file describing the invoice")
    parser.add_argument("-o", "--output", default="invoice.html")
    args = parser.parse_args(argv)
    invoice = json.loads(pathlib.Path(args.input).read_text(encoding="utf-8"))
    pathlib.Path(args.output).write_text(render_html(invoice), encoding="utf-8")
    print(f"تم إنشاء {args.output} — افتحه في المتصفح واطبعه PDF")


if __name__ == "__main__":
    main()
