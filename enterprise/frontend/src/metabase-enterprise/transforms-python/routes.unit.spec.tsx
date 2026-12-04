import { lazyLoaders } from "__support__/lazy-routes";
import { renderWithProviders, screen } from "__support__/ui";
import { Route } from "metabase/router";
import { SP_COMMERCIAL_POLICY } from "metabase/sp/commercial-policy";
import * as Urls from "metabase/urls";
import { getInspectorUpsellRoutes } from "metabase-enterprise/transforms-inspector/routes";

import { getPythonTransformsRoutes, getPythonUpsellRoutes } from "./routes";

describe("python transform routes", () => {
  afterEach(() => jest.restoreAllMocks());
  it("resolves every page", async () => {
    jest.replaceProperty(SP_COMMERCIAL_POLICY, "showUpsells", true);
    const loaders = [
      ...lazyLoaders(getPythonTransformsRoutes()),
      ...lazyLoaders(getPythonUpsellRoutes()),
    ];

    expect(loaders).toHaveLength(3);

    for (const load of loaders) {
      expect((await load()).Component).toBeDefined();
    }
  });

  it.each([
    ["new/python", Urls.transformList()],
    ["library/shared.py", Urls.transformList()],
    ["5/inspect", Urls.transform(5)],
    ["5/inspect/example", Urls.transform(5)],
  ])(
    "redirects the unlicensed SP route %s to %s",
    async (path, destination) => {
      const { router } = renderWithProviders(
        <Route path={Urls.transformList()}>
          <Route index element={<div>Available transform view</div>} />
          <Route
            path=":transformId"
            element={<div>Available transform view</div>}
          />
          {getPythonUpsellRoutes()}
          {getInspectorUpsellRoutes()}
        </Route>,
        { withRouter: true, initialRoute: `${Urls.transformList()}/${path}` },
      );

      expect(await screen.findByText("Available transform view")).toBeVisible();
      expect(router?.location.pathname).toBe(destination);
    },
  );
});
