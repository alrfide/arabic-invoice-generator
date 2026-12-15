// Arabic RTL invoice math — pure functions, unit-tested (see test.js)
function lineTotal(item) {
  const qty = Number(item.qty) || 0;
  const price = Number(item.price) || 0;
  const discount = Math.min(100, Math.max(0, Number(item.discountPct) || 0));
  return round2(qty * price * (1 - discount / 100));
}
function round2(n) { return Math.round((n + Number.EPSILON) * 100) / 100; }
function invoiceTotals(items, opts = {}) {
  const subtotal = round2(items.reduce((s, i) => s + lineTotal(i), 0));
  const discountPct = Math.min(100, Math.max(0, Number(opts.discountPct) || 0));
  const afterDiscount = round2(subtotal * (1 - discountPct / 100));
  const taxPct = Math.max(0, Number(opts.taxPct) || 0);
  const tax = round2(afterDiscount * taxPct / 100);
  const total = round2(afterDiscount + tax);
  const paid = round2(Number(opts.paid) || 0);
  return { subtotal, discount: round2(subtotal - afterDiscount), tax, total, paid, due: round2(total - paid) };
}
function formatMoney(n, currency = "ر.س") {
  return new Intl.NumberFormat("ar-EG", { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(n) + " " + currency;
}
if (typeof module !== "undefined") module.exports = { lineTotal, invoiceTotals, formatMoney, round2 };
