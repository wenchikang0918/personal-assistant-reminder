import os
import requests
from datetime import datetime

DISCORD_WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL")


def send_reminder(title: str, event_time: datetime, remind_label: str):
    """發送提醒訊息到 Discord"""
    time_str = event_time.strftime("%m/%d %H:%M")

    if remind_label == "準時":
        prefix = "⏰ 時間到！"
        desc = f"**{title}** 現在開始"
    else:
        prefix = f"🔔 提前提醒（{remind_label}）"
        desc = f"**{title}**\n📅 預定時間：{time_str}"

    payload = {
        "embeds": [
            {
                "title": prefix,
                "description": desc,
                "color": 0x5865F2,
                "footer": {"text": "貿泰個人助理"},
            }
        ]
    }

    res = requests.post(DISCORD_WEBHOOK_URL, json=payload)
    res.raise_for_status()
    print(f"[Discord] 已發送提醒：{title}")
