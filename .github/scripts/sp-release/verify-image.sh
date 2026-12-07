#!/usr/bin/env bash
set -euo pipefail

skopeo copy "oci-archive:$RUNNER_TEMP/metabase.tar" docker-daemon:metabase-sp:verification
container=$(docker create --user 10001:0 --memory 2g --workdir /tmp \
  --publish 127.0.0.1::3000 --env MB_DB_TYPE=h2 --env MB_DB_FILE=/tmp/metabase-test \
  --env MB_DISABLE_SCHEDULER=true --env MB_ANON_TRACKING_ENABLED=false \
  --env JAVA_OPTS=-Xmx1g metabase-sp:verification)
trap 'docker logs "$container"; docker rm -f "$container"' EXIT

docker cp "$container:/app/metabase.jar" "$RUNNER_TEMP/metabase.jar"
properties=$(unzip -p "$RUNNER_TEMP/metabase.jar" version.properties)
grep -Fx "tag=$VERSION" <<< "$properties"
grep -Fx "hash=$HASH" <<< "$properties"
grep -Fx "date=$BUILD_DATE" <<< "$properties"

docker start "$container"
address=$(docker port "$container" 3000/tcp)
for attempt in $(seq 1 120); do
  if curl -fsS "http://$address/api/health" | jq -e '.status == "ok"'; then
    exit 0
  fi
  test "$(docker inspect --format '{{.State.Running}}' "$container")" = true
  sleep 5
done
echo "Metabase did not become healthy within 600 seconds." >&2
exit 1
