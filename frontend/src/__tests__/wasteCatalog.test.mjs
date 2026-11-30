import test from "node:test";
import assert from "node:assert/strict";
import {
  WASTE_CATALOG,
  VIETNAMESE_NAMES,
  getWasteByClass,
  getVietnameseWasteName,
} from "../constants/wasteCatalog.js";

test("WASTE_CATALOG contains exactly 22 classes (5 Recyclable, 11 Non-Recyclable, 6 Hazardous)", () => {
  assert.equal(WASTE_CATALOG.length, 22);
  assert.equal(WASTE_CATALOG.filter((x) => x.type === "RECYCLABLE").length, 5);
  assert.equal(WASTE_CATALOG.filter((x) => x.type === "NON_RECYCLABLE").length, 11);
  assert.equal(WASTE_CATALOG.filter((x) => x.type === "HAZARDOUS").length, 6);
});

test("Every class has unique id, class key, Vietnamese name, and guide", () => {
  const keys = new Set(WASTE_CATALOG.map((x) => x.class));
  assert.equal(keys.size, 22);
  assert.equal(Object.keys(VIETNAMESE_NAMES).length, 22);
  for (const item of WASTE_CATALOG) {
    assert.ok(item.name.length > 0);
    assert.ok(item.guide.length > 10);
  }
});

test("getWasteByClass normalizes spaces and underscores", () => {
  assert.equal(getWasteByClass("plastic_bottle")?.type, "RECYCLABLE");
  assert.equal(getWasteByClass("plastic bottle")?.type, "RECYCLABLE");
  assert.equal(getWasteByClass("battery")?.type, "HAZARDOUS");
  assert.equal(getWasteByClass("plastic_cultery")?.type, "NON_RECYCLABLE");
  assert.equal(getWasteByClass("unknown_item"), null);
});

test("getVietnameseWasteName returns Vietnamese label or fallback", () => {
  assert.equal(getVietnameseWasteName("can"), "Lon Kim Loại (Nhôm/Sắt)");
  assert.equal(getVietnameseWasteName("custom_item"), "custom_item");
});
