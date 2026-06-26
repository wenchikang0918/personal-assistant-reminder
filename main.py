import time
import traceback
from notion_client import get_pending_reminders, mark_as_reminded
from discord_client import send_reminder

CHECK_INTERVAL = 60  # 每60秒檢查一次


def run():
    print("✅ 個人助理排程啟動，每分鐘檢查 Notion...")
    while True:
        try:
            reminders = get_pending_reminders()

            if reminders:
                print(f"[檢查] 找到 {len(reminders)} 筆待提醒事項")
                for item in reminders:
                    send_reminder(
                        title=item["title"],
                        event_time=item["event_time"],
                        remind_label=item["remind_label"],
                    )
                    mark_as_reminded(item["page_id"])
            else:
                print("[檢查] 無待提醒事項")

        except Exception:
            print("[錯誤] 發生例外：")
            traceback.print_exc()

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    run()
