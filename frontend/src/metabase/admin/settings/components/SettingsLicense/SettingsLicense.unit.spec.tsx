import { renderWithProviders, screen } from "__support__/ui";
import { SP_COMMERCIAL_POLICY } from "metabase/sp/commercial-policy";

import { SettingsLicense } from "./SettingsLicense";

const setup = () => {
  renderWithProviders(<SettingsLicense />);
};

describe("SettingsLicense", () => {
  afterEach(() => jest.restoreAllMocks());

  it("should add utm_media to the upgrade link", () => {
    jest.replaceProperty(SP_COMMERCIAL_POLICY, "showUpsells", true);
    setup();

    expect(
      screen.getByRole("link", { name: "Explore our paid plans" }),
    ).toHaveAttribute("href", expect.stringContaining("license"));
  });
});
