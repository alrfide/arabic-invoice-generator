const assert = require("assert");
const { lineTotal, invoiceTotals } = require("./invoice.js");
assert.strictEqual(lineTotal({ qty: 3, price: 100 }), 300);
assert.strictEqual(lineTotal({ qty: 2, price: 50, discountPct: 10 }), 90);
assert.strictEqual(lineTotal({ qty: 1, price: 99.99, discountPct: 150 }), 0); // clamped
const t = invoiceTotals([{ qty: 2, price: 100 }, { qty: 1, price: 50 }], { discountPct: 10, taxPct: 15, paid: 100 });
assert.deepStrictEqual(t, { subtotal: 250, discount: 25, tax: 33.75, total: 258.75, paid: 100, due: 158.75 });
const z = invoiceTotals([], {});
assert.deepStrictEqual(z, { subtotal: 0, discount: 0, tax: 0, total: 0, paid: 0, due: 0 });
console.log("5/5 tests passed");
