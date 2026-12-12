import os
os.environ["MEDISTORE_DB"] = "/tmp/medistore-sandbox.db"
os.environ["MEDISTORE_SECURE_COOKIE"] = "1"
for key in ("MEDISTORE_SECRET_KEY", "MEDISTORE_ADMIN_PASSWORD"):
    if len(os.environ.get(key, "")) < 12:
        raise RuntimeError("Missing secure sandbox configuration: " + key)
from app import app
@app.route("/sandbox-health")
def sandbox_health():
    return {"status": "ok", "mode": "sandbox", "storage": "temporary SQLite"}
