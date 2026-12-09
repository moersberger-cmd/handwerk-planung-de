import test from "node:test";
import assert from "node:assert/strict";
import { checkEuThreshold, matchRentPayment } from "../handwerk-planung.mjs";

test("EU thresholds 2026/2027 classify correctly", () => {
  assert.equal(checkEuThreshold("klassisch_uebrige", "lieferung_dienstleistung", 216000).euWideTenderRequired, true);
  assert.equal(checkEuThreshold("klassisch_uebrige", "lieferung_dienstleistung", 200000).euWideTenderRequired, false);
});

test("matchRentPayment detects shortfall and exact payment", () => {
  assert.equal(matchRentPayment(950, 950).status, "bezahlt");
  assert.equal(matchRentPayment(950, 800).differenceEur, -150);
});
