
import json
import os
import urllib.request
import urllib.error
from datetime import datetime, timedelta, timezone
from pathlib import Path

token = os.environ.get("FOOTBALL_DATA_TOKEN")

if not token:
    raise RuntimeError("Falta FOOTBALL_DATA_TOKEN en GitHub Secrets")

today = datetime.now(timezone.utc).date()
date_from = (today - timedelta(days=7)).isoformat()
date_to = (today + timedelta(days=14)).isoformat()

url = (
    "https://api.football-data.org/v4/matches"
    f"?dateFrom={date_from}&dateTo={date_to}"
)

request = urllib.request.Request(
    url,
    headers={"X-Auth-Token": token}
)

try:
    with urllib.request.urlopen(request) as response:
        data = json.loads(response.read().decode("utf-8"))

except urllib.error.HTTPError as error:
    details = error.read().decode("utf-8", errors="replace")
    raise RuntimeError(
        f"Error de football-data.org: HTTP {error.code}. "
        f"Detalle: {details}"
    )

output = {
    "updatedAt": datetime.now(timezone.utc).isoformat(),
    "source": "football-data.org",
    "matches": data.get("matches", [])
}

Path("data").mkdir(exist_ok=True)

Path("data/matches.json").write_text(
    json.dumps(output, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print(f"Partidos actualizados: {len(output['matches'])}")

