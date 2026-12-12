import os
import secrets
os.environ["MEDISTORE_DB"] = "/tmp/medistore-sandbox.db"
os.environ["MEDISTORE_SECRET_KEY"] = secrets.token_hex(32)
os.environ["MEDISTORE_ADMIN_PASSWORD"] = secrets.token_urlsafe(24)
os.environ["MEDISTORE_SECURE_COOKIE"] = "1"
from app import app
@app.route("/sandbox-health")
def sandbox_health():
    return {"status": "ok", "mode": "sandbox", "storage": "temporary SQLite"}
