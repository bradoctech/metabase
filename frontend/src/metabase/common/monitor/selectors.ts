import {
  getUser,
  getUserIsAdmin,
  getUserIsEntitledAnalyst,
} from "metabase/current-user";
import { PLUGIN_MONITOR } from "metabase/plugins";
import type { State } from "metabase/redux/store";
import { SP_COMMERCIAL_POLICY } from "metabase/sp/commercial-policy";
import * as Urls from "metabase/urls";
import { isWithinIframe } from "metabase/utils/iframe";

function getUserHasMonitoringPermission(state: State) {
  return getUser(state)?.permissions?.can_access_monitoring ?? false;
}

// Like Data Studio, diagnostics come with the Data Analyst role rather than a
// permissions graph, so they pause while the plan lacks the feature.
export function canAccessDependencyDiagnostics(state: State) {
  if (isWithinIframe()) {
    return false;
  }
  return getUserIsAdmin(state) || getUserIsEntitledAnalyst(state);
}

export function canAccessContentDiagnostics(state: State) {
  if (isWithinIframe()) {
    return false;
  }
  return (
    getUserIsAdmin(state) ||
    getUserIsEntitledAnalyst(state) ||
    getUserHasMonitoringPermission(state)
  );
}

export function canAccessMonitoringTools(state: State) {
  if (isWithinIframe()) {
    return false;
  }
  return getUserIsAdmin(state) || getUserHasMonitoringPermission(state);
}

export function canAccessAlertsManagement(state: State) {
  if (isWithinIframe()) {
    return false;
  }
  return getUserIsAdmin(state);
}

export function canAccessSessionManagement(state: State) {
  if (isWithinIframe()) {
    return false;
  }
  return getUserIsAdmin(state);
}

export function canAccessAiAuditing(state: State) {
  if (isWithinIframe()) {
    return false;
  }
  return getUserIsAdmin(state);
}

// Admin-only, unlike the rest of Monitoring tools: the page loads `GET /api/api-key`, which is
// superuser-only, so a non-admin with just the monitoring application permission would hit a 403.
export function canAccessApiKeyUsage(state: State) {
  if (isWithinIframe()) {
    return false;
  }
  return getUserIsAdmin(state);
}

export function canAccessMonitor(state: State) {
  return getMonitorInitialPath(state) !== null;
}

export function getMonitorInitialPath(state: State): string | null {
  if (
    canAccessDependencyDiagnostics(state) &&
    (PLUGIN_MONITOR.isDependencyDiagnosticsEnabled ||
      SP_COMMERCIAL_POLICY.showUpsells)
  ) {
    return Urls.dependencyDiagnostics();
  }
  if (canAccessMonitoringTools(state)) {
    return Urls.monitorTasks();
  }
  if (
    canAccessContentDiagnostics(state) &&
    PLUGIN_MONITOR.isContentDiagnosticsEnabled
  ) {
    return Urls.contentDiagnostics();
  }
  return null;
}
