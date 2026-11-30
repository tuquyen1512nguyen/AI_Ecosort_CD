import test from "node:test";
import assert from "node:assert/strict";
import {
  calculateEcoPoints,
  calculateCo2Saved,
  getEcoRank,
} from "../utils/ecoRank.js";

test("calculateEcoPoints computes weighted sum including bonus points", () => {
  const pts = calculateEcoPoints({
    recyclable: 3,
    nonRecyclable: 2,
    hazardous: 1,
    bonusPoints: 50,
  });
  assert.equal(pts, 3 * 10 + 2 * 2 + 1 * 15 + 50);
});

test("calculateEcoPoints clamps negative or missing values to 0", () => {
  assert.equal(calculateEcoPoints({ recyclable: -5, hazardous: null }), 0);
  assert.equal(calculateEcoPoints(), 0);
});

test("calculateCo2Saved formats to 2 decimal places", () => {
  assert.equal(calculateCo2Saved({ recyclable: 4, hazardous: 2 }), "1.60");
  assert.equal(calculateCo2Saved({ recyclable: 0, hazardous: 0 }), "0.00");
});

test("getEcoRank maps boundary tiers accurately (0, 50, 150, 350, 500+)", () => {
  assert.equal(getEcoRank(0).title, "Mầm Xanh Tập Sự");
  assert.equal(getEcoRank(49).title, "Mầm Xanh Tập Sự");
  assert.equal(getEcoRank(50).title, "Người Bảo Vệ Xanh");
  assert.equal(getEcoRank(150).title, "Hiệp Sĩ Môi Trường");
  assert.equal(getEcoRank(350).title, "Đại Sứ Hành Tinh Xanh");
  assert.equal(getEcoRank(600).progress, 100);
});
