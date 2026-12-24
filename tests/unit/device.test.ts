import { describe, expect, it } from "vitest";
import { isXbox } from "../../src/core/device";

const edge = "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0";
describe("knowing an Xbox", () => {
  it("knows one by name, and one that hides its name and says it has a touch screen", () => {
    expect(isXbox(`Mozilla/5.0 (Windows NT 10.0; Win64; x64; Xbox; Xbox One) ${edge}`, false)).toBe(true);
    expect(isXbox(`Mozilla/5.0 (Windows NT 10.0; Win64; x64) ${edge}`, true)).toBe(true);
  });
  it("leaves phones, tablets and ordinary computers alone", () => {
    expect(isXbox("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1", true)).toBe(false);
    expect(isXbox("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15", true)).toBe(false); // an iPad
    expect(isXbox("Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 Chrome/140.0.0.0 Mobile Safari/537.36", true)).toBe(false);
    expect(isXbox(`Mozilla/5.0 (Windows NT 10.0; Win64; x64) ${edge}`, false)).toBe(false);
  });
});
