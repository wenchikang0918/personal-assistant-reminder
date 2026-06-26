import os
import requests
from datetime import datetime, timedelta
import pytz

NOTION_TOKEN = os.environ.get("NOTION_TOKEN")
DATABASE_ID = os.environ.get("NOTION_DATABASE_ID")
TZ = pytz.timezone("Asia/Taipei")

HEADERS = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Content-Type": "application/json",
    "Notion-Version": "2022-06-28",
}

REMIND_OFFSET = {
    "準時":       0,
    "提早15分鐘": 15,
    "提早30分鐘": 30,
    "提早1小時":  60,
}


def get_pending_reminders():
    """查詢所有尚未提醒、且提醒時間已到的事項"""
    now = datetime.now(TZ)

    url = f"https://api.notion.com/v1/databases/{DATABASE_ID}/query"
    payload = {
        "filter": {
            "property": "已提醒",
            "checkbox": {"equals": False}
        }
    }

    res = requests.post(url, headers=HEADERS, json=payload)
    res.raise_for_status()
    results = res.json().get("results", [])

    pending = []
    for page in results:
        props = page["properties"]

        # 取得事項名稱
        title_list = props.get("事項", {}).get("title", [])
        if not title_list:
            continue
        title = title_list[0]["plain_text"]

        # 取得日期時間
        date_obj = props.get("日期時間", {}).get("date")
        if not date_obj or not date_obj.get("start"):
            continue
        event_time_str = date_obj["start"]

        # 解析時間（含時區）
        try:
            if "T" in event_time_str:
                event_time = datetime.fromisoformat(event_time_str)
                if event_time.tzinfo is None:
                    event_time = TZ.localize(event_time)
                else:
                    event_time = event_time.astimezone(TZ)
            else:
                # 只有日期沒有時間，跳過
                continue
        except Exception:
            continue

        # 取得提早設定
        remind_select = props.get("提早提醒", {}).get("select")
        remind_label = remind_select["name"] if remind_select else "準時"
        offset_minutes = REMIND_OFFSET.get(remind_label, 0)

        remind_time = event_time - timedelta(minutes=offset_minutes)

        # 判斷是否該提醒（±1分鐘內）
        diff = (now - remind_time).total_seconds()
        if 0 <= diff <= 90:
            pending.append({
                "page_id": page["id"],
                "title": title,
                "event_time": event_time,
                "remind_label": remind_label,
            })

    return pending


def mark_as_reminded(page_id: str):
    """將 Notion 頁面的「已提醒」勾起來"""
    url = f"https://api.notion.com/v1/pages/{page_id}"
    payload = {
        "properties": {
            "已提醒": {"checkbox": True}
        }
    }
    res = requests.patch(url, headers=HEADERS, json=payload)
    res.raise_for_status()
