import { mockSettings } from "__support__/settings";
import { createMockState } from "__support__/state";
import { renderWithProviders, screen } from "__support__/ui";
import { SP_COMMERCIAL_POLICY } from "metabase/sp/commercial-policy";
import {
  createMockSettings,
  createMockTokenFeatures,
  createMockUser,
} from "metabase-types/api/mocks";

import { RemoteSyncSettingsPage } from "./RemoteSyncSettingsPage";

describe("RemoteSyncSettingsPage", () => {
  afterEach(() => jest.restoreAllMocks());

  it("should show the remote sync upsell when the feature is off and plan is not Pro", () => {
    jest.replaceProperty(SP_COMMERCIAL_POLICY, "showUpsells", true);
    const settings = createMockSettings({
      "token-features": createMockTokenFeatures({}),
    });

    renderWithProviders(<RemoteSyncSettingsPage />, {
      storeInitialState: createMockState({
        currentUser: createMockUser({ is_superuser: true }),
        settings: mockSettings(settings),
      }),
    });

    expect(
      screen.getByText(/Manage your Metabase content in Git/i),
    ).toBeInTheDocument();
  });
});
