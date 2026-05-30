#!/usr/bin/env python3
"""
Gửi thông báo Slack cho từng batch task trong dự án MSH DW/BI.

Cách dùng:
  1. Copy .env.example → .env và điền SLACK_WEBHOOK_URL
  2. pip install -r requirements.txt
  3. python scripts/notify_batches.py              # gửi tất cả batch
  4. python scripts/notify_batches.py --batch BATCH-03
  5. python scripts/notify_batches.py --dry-run    # in ra console, không gửi Slack
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None  # type: ignore


ROOT = Path(__file__).resolve().parents[1]
TASKS_FILE = ROOT / "config" / "tasks.yaml"
ENV_FILE = ROOT / ".env"


@dataclass
class Task:
    id: str
    title: str
    description: str
    estimate_hours: float
    depends_on: list[str]


@dataclass
class Batch:
    id: str
    name: str
    phase: str
    owner: str
    tasks: list[Task]


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def load_batches() -> tuple[dict, list[Batch]]:
    if yaml is None:
        raise RuntimeError("Cần cài PyYAML: pip install pyyaml")
    raw = yaml.safe_load(TASKS_FILE.read_text(encoding="utf-8"))
    project = raw.get("project", {})
    batches: list[Batch] = []
    for b in raw.get("batches", []):
        tasks = [
            Task(
                id=t["id"],
                title=t["title"],
                description=(t.get("description") or "").strip(),
                estimate_hours=float(t.get("estimate_hours", 0)),
                depends_on=list(t.get("depends_on", [])),
            )
            for t in b.get("tasks", [])
        ]
        batches.append(
            Batch(
                id=b["id"],
                name=b["name"],
                phase=b.get("phase", ""),
                owner=b.get("owner", ""),
                tasks=tasks,
            )
        )
    return project, batches


def format_batch_message(project: dict, batch: Batch, status: str = "planned") -> dict:
    """Slack Block Kit payload."""
    total_hours = sum(t.estimate_hours for t in batch.tasks)
    task_lines = []
    for t in batch.tasks:
        deps = f" _(phụ thuộc: {', '.join(t.depends_on)})_" if t.depends_on else ""
        task_lines.append(f"• `{t.id}` **{t.title}** ({t.estimate_hours}h){deps}")

    stack = project.get("stack", {})
    stack_line = ", ".join(f"{k}: {v}" for k, v in stack.items())

    ds = project.get("data_source", {})
    source_line = ""
    if ds:
        source_line = (
            f"Nguồn: {ds.get('years', '?')} | "
            f"{ds.get('files', '?')} file | {ds.get('sheets', '?')} sheet | "
            f"`{ds.get('path', 'config/data')}`"
        )

    text = (
        f"[{batch.id}] {batch.name} — {status.upper()}\n"
        f"Dự án: {project.get('name', 'MSH DW/BI')}\n"
        f"Phase: {batch.phase} | Owner: {batch.owner}\n"
        f"Tasks: {len(batch.tasks)} | Ước lượng: {total_hours}h\n"
        + (f"{source_line}\n" if source_line else "")
        + f"Stack: {stack_line}"
    )

    blocks = [
        {
            "type": "header",
            "text": {"type": "plain_text", "text": f"📋 {batch.id}: {batch.name}", "emoji": True},
        },
        {
            "type": "section",
            "fields": [
                {"type": "mrkdwn", "text": f"*Trạng thái*\n`{status}`"},
                {"type": "mrkdwn", "text": f"*Phase*\n`{batch.phase}`"},
                {"type": "mrkdwn", "text": f"*Owner*\n{batch.owner}"},
                {"type": "mrkdwn", "text": f"*Ước lượng*\n{total_hours} giờ"},
            ],
        },
        {"type": "divider"},
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*Danh sách task*\n" + "\n".join(task_lines),
            },
        },
        {
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": (
                        f"PRD: `{project.get('prd', 'docs/PRD_MSH_DW_BI.md')}` | "
                        f"ETL: Python (thay SSIS)"
                        + (
                            f" | Dữ liệu: {ds.get('years')} — {ds.get('files')} file, "
                            f"{ds.get('sheets')} sheet"
                            if ds
                            else ""
                        )
                    ),
                }
            ],
        },
    ]

    return {"text": text, "blocks": blocks}


def post_slack(webhook_url: str, payload: dict) -> None:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read().decode("utf-8")
        if body != "ok":
            raise RuntimeError(f"Slack response không mong đợi: {body}")


def _configure_stdout_utf8() -> None:
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except Exception:
            pass


def main() -> int:
    _configure_stdout_utf8()
    parser = argparse.ArgumentParser(description="Notify Slack theo batch MSH DW/BI")
    parser.add_argument("--batch", help="Chỉ gửi một batch, ví dụ BATCH-03")
    parser.add_argument("--status", default="planned", help="planned | in_progress | done")
    parser.add_argument("--dry-run", action="store_true", help="Không gửi Slack")
    parser.add_argument("--delay", type=float, default=1.0, help="Giây chờ giữa các batch")
    args = parser.parse_args()

    load_dotenv(ENV_FILE)
    webhook = os.environ.get("SLACK_WEBHOOK_URL", "").strip()

    if not args.dry_run and not webhook:
        print(
            "Thiếu SLACK_WEBHOOK_URL.\n"
            "Tạo Incoming Webhook tại https://api.slack.com/messaging/webhooks\n"
            "Rồi copy .env.example → .env và điền URL.",
            file=sys.stderr,
        )
        return 1

    project, batches = load_batches()
    if args.batch:
        batches = [b for b in batches if b.id == args.batch]
        if not batches:
            print(f"Không tìm thấy batch: {args.batch}", file=sys.stderr)
            return 1

    print(f"Sẽ gửi {len(batches)} batch notification (status={args.status})")

    for i, batch in enumerate(batches):
        payload = format_batch_message(project, batch, status=args.status)
        print(f"\n--- {batch.id} ({i + 1}/{len(batches)}) ---")
        print(payload["text"])

        if args.dry_run:
            continue

        try:
            post_slack(webhook, payload)
            print("  → Đã gửi Slack OK")
        except urllib.error.HTTPError as e:
            print(f"  → Lỗi HTTP Slack: {e.code} {e.reason}", file=sys.stderr)
            return 1
        except Exception as e:
            print(f"  → Lỗi: {e}", file=sys.stderr)
            return 1

        if i < len(batches) - 1 and args.delay > 0:
            time.sleep(args.delay)

    print("\nHoàn tất.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
