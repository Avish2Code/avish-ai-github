from flask import Flask, request, jsonify
from dotenv import load_dotenv
from datetime import datetime
from pathlib import Path
from threading import Thread
from queue import Queue
import secrets
import os
import subprocess
import sys

load_dotenv()

app = Flask(__name__)

# WhatsApp recipient — keep your exact contact display name.
WHATSAPP_CONTACT = os.environ.get("WHATSAPP_CONTACT", "").strip()
API_TOKEN = os.environ.get("AVISH_API_TOKEN", "").strip()

# Pending messages are queued for draft preparation, never auto-sent.
pending_messages = {}
draft_queue = Queue()

PROJECT_DIR = Path(__file__).resolve().parent
WHATSAPP_SCRIPT = PROJECT_DIR / "whatsapp.py"
PYTHON_EXE = sys.executable


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "app": "Avish AI"
    })


def draft_worker():
    """Process queued replies one at a time."""
    while True:
        message_id = draft_queue.get()

        try:
            message = pending_messages.get(message_id)

            if not message:
                continue

            reply = message["reply"]

            print(
                f"\nPreparing WhatsApp draft for message "
                f"{message_id}..."
            )

            # Pass the reply as an argument; do not send it automatically.
            result = subprocess.run(
                [
                    PYTHON_EXE,
                    str(WHATSAPP_SCRIPT),
                    "--draft",
                    reply,
                ],
                cwd=str(PROJECT_DIR),
                check=False,
            )

            if result.returncode == 0:
                message["status"] = "draft_prepared"
                print(f"Draft preparation finished: {message_id}")
            else:
                message["status"] = "draft_error"
                print(
                    f"Draft preparation failed for {message_id}. "
                    "Check the WhatsApp script output."
                )

        except Exception as exc:
            print(f"Draft worker error: {exc}")
            if message_id in pending_messages:
                pending_messages[message_id]["status"] = "draft_error"

        finally:
            draft_queue.task_done()


@app.route("/receive", methods=["POST"])
def receive_message():
    if not API_TOKEN:
        return jsonify({"error": "Server API token is not configured"}), 503

    if request.headers.get("Authorization") != f"Bearer {API_TOKEN}":
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Expected a JSON object"}), 400

    reply = data.get("reply")

    if not isinstance(reply, str) or not reply.strip():
        return jsonify({"error": "A non-empty 'reply' is required"}), 400

    reply = reply.strip()

    if len(reply) > 10000:
        return jsonify({"error": "Reply is too long"}), 413

    message_id = secrets.token_urlsafe(16)

    pending_messages[message_id] = {
        "reply": reply,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "status": "queued"
    }

    draft_queue.put(message_id)

    print(f"\nAvish AI received a reply: {message_id}")
    print("Queued for WhatsApp draft preparation; it will not be sent.")

    return jsonify({
        "status": "queued",
        "message_id": message_id,
        "message": "Reply queued for draft preparation. It will not be sent automatically."
    }), 200


# Start the background worker once when this script runs directly.
if __name__ == "__main__":
    worker = Thread(target=draft_worker, daemon=True)
    worker.start()

    app.run(host="0.0.0.0", port=5000, debug=False)
