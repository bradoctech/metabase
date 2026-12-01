import Color from "color";

import { getAccentColors, getNamedAccentColors } from "./groups";
import { color } from "./palette";

describe("groups", () => {
  describe("getAccentColors", () => {
    const grayNames = ["accent-gray", "accent-gray-light", "accent-gray-dark"];

    it("should omit the gray entries when requested", () => {
      const options = { gray: false };
      const named = getNamedAccentColors(options);

      const names = named.map(({ name }) => name);

      grayNames.forEach((name) => expect(names).not.toContain(name));
      expect(getAccentColors(options)).toEqual(named.map(({ value }) => value));
    });

    it("should include the gray entries by default", () => {
      const named = getNamedAccentColors();

      expect(named.map(({ name }) => name)).toEqual(
        expect.arrayContaining(grayNames),
      );
      expect(getAccentColors()).toEqual(named.map(({ value }) => value));
    });
  });

  describe("getNamedAccentColors", () => {
    it("should name every color the picker offers, in the same order", () => {
      const named = getNamedAccentColors();

      expect(named.map(({ value }) => value)).toEqual(getAccentColors());
    });

    it("should give each color the palette name it was read from", () => {
      const named = getNamedAccentColors();

      named.forEach(({ name, value }) => {
        expect(value).toBe(Color(color(name)).hex());
      });
    });

    it("should cover the base, light and dark variant of every accent", () => {
      const names = getNamedAccentColors().map(({ name }) => name);

      expect(names).toContain("accent0");
      expect(names).toContain("accent0-light");
      expect(names).toContain("accent0-dark");
      expect(names).toContain("accent-gray");
      expect(new Set(names).size).toBe(names.length);
    });
  });
});
