import userEvent from "@testing-library/user-event";

import { setupDatabasesEndpoints } from "__support__/server-mocks";
import { createMockSettingsState } from "__support__/state";
import { renderWithProviders, screen } from "__support__/ui";
import {
  createMockDatabase,
  createMockTokenFeatures,
} from "metabase-types/api/mocks";

import { CreateTransformMenu } from "./CreateTransformMenu";

describe("CreateTransformMenu", () => {
  it.each([true, false])(
    "preserves SQL and only shows Python with the feature (%s)",
    async (hasPython) => {
      setupDatabasesEndpoints([createMockDatabase()]);
      renderWithProviders(<CreateTransformMenu />, {
        withRouter: true,
        storeInitialState: {
          settings: createMockSettingsState({
            "token-features": createMockTokenFeatures({
              advanced_permissions: true,
              "transforms-python": hasPython,
            }),
          }),
        },
      });

      await userEvent.click(
        await screen.findByRole("button", { name: "Create a transform" }),
      );

      expect(await screen.findByText("SQL query")).toBeInTheDocument();
      expect(
        screen.queryAllByRole("menuitem", { name: /Python script/ }),
      ).toHaveLength(Number(hasPython));
    },
  );
});
