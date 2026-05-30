# MSH — Hệ thống Data Warehouse & BI

Dự án hợp nhất báo cáo tài chính MSH (2020–2024) vào SQL Server, ETL bằng **Python** (thay SSIS), BI bằng **Power BI**.

## Tài liệu

| File | Mô tả |
|------|--------|
| [docs/PRD_MSH_DW_BI.md](docs/PRD_MSH_DW_BI.md) | Product Requirements Document |
| [config/tasks.yaml](config/tasks.yaml) | Task chia theo 8 batch |
| [PJ_ Hệ thống DW_BI MSH  .md](PJ_%20Hệ%20thống%20DW_BI%20MSH%20%20.md) | Nguồn gốc dự án |

## Thông báo Slack theo batch

1. Tạo [Incoming Webhook](https://api.slack.com/messaging/webhooks) trong workspace Slack.
2. `copy .env.example .env` và điền `SLACK_WEBHOOK_URL`.
3. Cài dependency và chạy:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python scripts/notify_batches.py --dry-run
python scripts/notify_batches.py
```

Gửi một batch:

```powershell
python scripts/notify_batches.py --batch BATCH-03 --status in_progress
```

## Cấu trúc batch (8)

| Batch | Nội dung |
|-------|----------|
| BATCH-01 | Chuẩn bị & thiết kế |
| BATCH-02 | Data Warehouse SQL |
| BATCH-03 | ETL Extract (Python) |
| BATCH-04 | ETL Transform |
| BATCH-05 | ETL Load + Airflow |
| BATCH-06 | Power BI modeling & DAX |
| BATCH-07 | Dashboards |
| BATCH-08 | QA, UAT, roadmap |

## Stack

- **ETL:** Python, pandas, pyodbc/SQLAlchemy
- **DW:** SQL Server (`MSH_FINANCIAL_DW.sql`)
- **BI:** Power BI
- **Orchestration (đề xuất):** Apache Airflow
