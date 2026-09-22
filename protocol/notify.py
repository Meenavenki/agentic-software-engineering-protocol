from datetime import datetime
import argparse

import requests


NTFY_TOPIC = "zotcode-codex-task"


parser = argparse.ArgumentParser()
parser.add_argument(
    "message",
    nargs="?",
    default="Task completed",
    help="Optional notification message",
)
args = parser.parse_args()

message = (
    f"{args.message}\n"
    f"Time: {datetime.now():%d-%m-%Y %H:%M}"
)

requests.post(
    f"https://ntfy.sh/{NTFY_TOPIC}",
    data=message.encode("utf-8"),
    headers={"Title": "Task completed"},
    timeout=10,
)