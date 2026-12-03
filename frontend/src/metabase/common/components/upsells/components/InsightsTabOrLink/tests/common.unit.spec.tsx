import { screen } from "__support__/ui";
import { SP_COMMERCIAL_POLICY } from "metabase/sp/commercial-policy";

import { setup } from "./setup";

describe("InsightsTabOrLink (OSS)", () => {
  afterEach(() => jest.restoreAllMocks());

  it("renders a tab for admins", async () => {
    jest.replaceProperty(SP_COMMERCIAL_POLICY, "showUpsells", true);
    await setup({
      isUserAdmin: true,
    });
    const tab = await screen.findByRole("tab");
    expect(tab).toBeInTheDocument();
    expect(screen.getByTestId("upsell-gem")).toBeInTheDocument();
    expect(screen.queryByRole("link")).not.toBeInTheDocument();
  });

  it("renders nothing for non-admins", async () => {
    await setup({
      enableAuditAppPlugin: false,
      isForADashboard: true,
      isUserAdmin: false,
    });
    expect(screen.queryByRole("link")).not.toBeInTheDocument();
    expect(screen.queryByRole("tab")).not.toBeInTheDocument();
  });
});
