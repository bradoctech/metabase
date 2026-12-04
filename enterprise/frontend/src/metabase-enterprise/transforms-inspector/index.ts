import { PLUGIN_TRANSFORMS_PYTHON } from "metabase/plugins";
import { SP_COMMERCIAL_POLICY } from "metabase/sp/commercial-policy";
import { hasPremiumFeature } from "metabase-enterprise/settings";

import { getInspectorRoutes, getInspectorUpsellRoutes } from "./routes";

export function initializePlugin() {
  const hasPythonTransforms = hasPremiumFeature("transforms-python");
  PLUGIN_TRANSFORMS_PYTHON.shouldShowInspectTab =
    hasPythonTransforms || SP_COMMERCIAL_POLICY.showUpsells;
  PLUGIN_TRANSFORMS_PYTHON.getInspectorRoutes = hasPythonTransforms
    ? getInspectorRoutes
    : getInspectorUpsellRoutes;
}
