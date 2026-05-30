# PRD — Hệ thống Data Warehouse & BI — Công ty MSH

| Thuộc tính | Giá trị |
|------------|---------|
| **Phiên bản** | 1.1 |
| **Ngày** | 2026-05-29 |
| **Trạng thái** | Draft → Triển khai |
| **Nguồn** | PJ_Hệ thống DW_BI MSH (chuyển từ SSIS sang Python) |
| **Stakeholder** | Ban Giám đốc, CFO, Phòng Kế toán/Tài chính |

---

## 1. Tóm tắt sản phẩm

Xây dựng **hệ thống Kho dữ liệu (Data Warehouse) kết hợp Business Intelligence** cho công ty MSH, hợp nhất báo cáo tài chính 5 năm (2020–2024) từ Excel thành **một nguồn sự thật duy nhất**, tự động hóa ETL bằng **Python** (thay SSIS), lưu trữ trên **SQL Server**, trực quan hóa bằng **Power BI**.

### 1.1 Vấn đề cần giải quyết

- Dữ liệu BCTC phân tán trên **15 sheet Excel** (CĐKT, KQKD, LCTT × 5 năm); tổng hợp thủ công dễ sai, tốn thời gian.
- Khó chẩn đoán nguyên nhân biến động (ví dụ: LN trước thuế 439 tỷ → 306 tỷ; dòng tiền HĐKD 2023 âm −7,6 tỷ).
- Thiếu dashboard KPI theo thời gian (ROE, ROA, thanh toán, dòng tiền).

### 1.2 Mục tiêu kinh doanh

| # | Mục tiêu | KPI đo lường |
|---|----------|----------------|
| G1 | Single Source of Truth cho BCTC 2020–2024 | 100% sheet nguồn được nạp DW; sai lệch vs Excel gốc &lt; 0,1% |
| G2 | Giảm thời gian tổng hợp thủ công | Giảm ≥ 80% thời gian so với Excel thủ công |
| G3 | Hỗ trợ ra quyết định qua BI | ≥ 3 dashboard + 4 nhóm chỉ số theo chương 2 |
| G4 | Pipeline tự động, có audit | ETL chạy theo lịch; log lỗi đầy đủ, không crash toàn pipeline |

### 1.3 Câu hỏi nghiệp vụ (phải trả lời được)

1. Quy mô và cấu trúc tài sản/nguồn vốn MSH thay đổi thế nào 2020–2024?
2. Nhân tố nào tác động ROE, ROA (DuPont)?
3. Dòng tiền HĐKD/Đầu tư/Tài chính có đảm bảo khả năng thanh toán?

---

## 2. Phạm vi (Scope)

### 2.1 Trong phạm vi (In Scope)

| Tầng | Công nghệ | Mô tả |
|------|-----------|--------|
| Nguồn | Excel (.xlsx) | 5 file hoặc 15 sheet: CĐKT, KQKD, LCTT (2020-2024) |
| ETL | **Python 3.11+**, **pandas**, **openpyxl**, **pyodbc** / **SQLAlchemy** | Extract, Unpivot (melt), cleanse, lookup surrogate keys, load |
| Điều phối | **Apache Airflow** (hoặc cron + script) | DAG: Dim → Fact; retry, alerting |
| DW | **SQL Server**, Star Schema | `MSH_Financial_DW` |
| BI | **Power BI Desktop/Service** | Import/DirectQuery, DAX, 3–4 dashboard |
| Thông báo tiến độ | **Slack Incoming Webhook** | Notify theo batch task |

### 2.2 Ngoài phạm vi (Out of Scope — v1)

- SSIS / Visual Studio Integration Services (thay hoàn toàn bằng Python).
- ERP/OLTP real-time; streaming (định hướng v2).
- AI Agent / ML production (định hướng roadmap — mục 8).

### 2.3 Thay thế công nghệ (SSIS → Python)

| SSIS | Python / Hạ tầng |
|------|------------------|
| Integration Services Project | Package `msh_etl/` + `requirements.txt` |
| Excel Source | `pd.read_excel()` |
| Foreach Loop (file/sheet) | `pathlib` + vòng lặp / Airflow dynamic task |
| Unpivot | `pd.melt()` |
| Data Conversion | `astype`, `pd.to_numeric`, `pd.to_datetime` |
| Conditional Split / Derived Column | `df.query()`, `df.assign()` |
| Lookup (Dim) | `df.merge()` với Dim load từ SQL |
| OLE DB Destination | `df.to_sql()` (SQLAlchemy) hoặc `executemany` |
| Precedence Constraints | Airflow DAG dependencies |
| Error Output → file | `logging` + bảng `etl_error_log` / CSV |
| SQL Server Agent schedule | Airflow Scheduler / Task Scheduler |

---

## 3. Kiến trúc hệ thống

```
┌─────────────────────────────────────────────────────────────┐
│  Access: Power BI (DAX, Dashboards, Slicers)                │
└───────────────────────────┬─────────────────────────────────┘
                            │ SQL
┌───────────────────────────▼─────────────────────────────────┐
│  DW: SQL Server — MSH_Financial_DW (Star Schema)             │
│  Dim_Date | Dim_Account | Dim_Statement_Type | Fact_*        │
└───────────────────────────┬─────────────────────────────────┘
                            │ Load (to_sql / bulk insert)
┌───────────────────────────▼─────────────────────────────────┐
│  ETL: Python (pandas) — VS Code / Airflow DAG                │
│  Extract → Transform → Load (Dim trước, Fact sau)            │
└───────────────────────────┬─────────────────────────────────┘
                            │ read_excel
┌───────────────────────────▼─────────────────────────────────┐
│  Source: Excel BCTC 2020–2024 (15 sheets)                    │
└─────────────────────────────────────────────────────────────┘
```

### 3.1 Mô hình dữ liệu (Star Schema)

**Dimensions**

- `Dim_Date`: Date_Key (YYYYMMDD), Full_Date, Month, Quarter, Year, Is_Year_End
- `Dim_Account`: Account_Key (identity), Code, Name, Level_1/2, Type, Report_Sign
- `Dim_Statement_Type`: Statement_Key, Statement_Name (CĐKT | KQKD | LCTT)

**Fact**

- `Fact_Financial_Snapshot`: Snapshot_ID, Date_Key, Account_Key, Statement_Key, Amount (DECIMAL 19,4)

**Quy tắc:** Tỷ số (ROE, ROA, ROS, hệ số thanh toán) **không** lưu Fact — tính bằng **DAX** trên Power BI (non-additive measures).

---

## 4. Yêu cầu chức năng

### 4.1 FR-DW — Data Warehouse

| ID | Yêu cầu | Tiêu chí chấp nhận |
|----|---------|---------------------|
| FR-DW-01 | Tạo DB `MSH_Financial_DW` | Script DDL chạy thành công; 4 bảng + FK |
| FR-DW-02 | PK/FK đầy đủ | Không Fact orphan khi FK bật |
| FR-DW-03 | Index trên Date_Key, Account_Key | Query filter năm &lt; 3s trên ~100k dòng |

### 4.2 FR-ETL — Python Pipeline

| ID | Yêu cầu | Tiêu chí chấp nhận |
|----|---------|---------------------|
| FR-ETL-01 | Đọc 15 sheet / 5 file Excel | Config đường dẫn; log sheet đã xử lý |
| FR-ETL-02 | Unpivot cột năm → dòng | Cột: account_name, year, amount |
| FR-ETL-03 | Làm sạch: NULL, header thừa, tổng phụ | dropna có rule; loại dòng tổng |
| FR-ETL-04 | Map surrogate keys | merge Dim_Account, Dim_Date, Dim_Statement |
| FR-ETL-05 | Load Dim trước Fact | DAG/task order enforced |
| FR-ETL-06 | Error handling | Dòng lỗi → `etl_error_log` + file; pipeline tiếp tục |
| FR-ETL-07 | Idempotent / incremental (v1: full reload OK) | Chạy lại không duplicate (truncate staging hoặc upsert key) |

### 4.3 FR-BI — Power BI

| ID | Yêu cầu | Tiêu chí chấp nhận |
|----|---------|---------------------|
| FR-BI-01 | Kết nối SQL Server | Import hoặc DirectQuery |
| FR-BI-02 | Relationships 1:N Dim→Fact | Filter slicer hoạt động cross-table |
| FR-BI-03 | Measures DAX: LNST, VCSH, ROE, ROA, ROS, dòng tiền, thanh toán | Đối chiếu mẫu số với Excel |
| FR-BI-04 | Dashboard Tổng quan | Tài sản, VCSH, cơ cấu nợ/vốn 5 năm |
| FR-BI-05 | Dashboard Hiệu quả | ROS/ROA/ROE trend; waterfall LN |
| FR-BI-06 | Dashboard Dòng tiền | LCTT 3 hoạt động; cảnh báo âm HĐKD |
| FR-BI-07 | (Tùy chọn) Dashboard Chính sách & Tăng trưởng | VLC, DuPont, trend doanh thu |

### 4.4 FR-OPS — Vận hành & Slack

| ID | Yêu cầu | Tiêu chí chấp nhận |
|----|---------|---------------------|
| FR-OPS-01 | Notify Slack mỗi batch task hoàn thành | Message có batch id, task list, trạng thái |
| FR-OPS-02 | Airflow/cron chạy định kỳ | Cấu hình monthly hoặc on-demand |
| FR-OPS-03 | Secrets qua env | Không commit webhook/password |

---

## 5. Yêu cầu phi chức năng

| Loại | Yêu cầu |
|------|---------|
| Hiệu năng | Full load 15 sheet &lt; 10 phút trên máy dev |
| Bảo mật | Windows/SQL auth; quyền đọc Excel, ghi DW tách role |
| Khả dụng | ETL failure → Slack alert đỏ; partial success ghi log |
| Khả mở rộng | Thêm năm 2025: chỉ thêm file + Dim_Date row |
| Audit | Log số dòng insert/update/error mỗi run |

---

## 6. Dữ liệu nguồn

| Nguồn | Sheet | Nội dung |
|-------|-------|----------|
| Excel MSH | CĐKT | Tài sản, Nợ, VCSH — cuối năm |
| Excel MSH | KQKD | Doanh thu, chi phí, lợi nhuận |
| Excel MSH | LCTT | Dòng tiền KD / ĐT / TC |

**Đường dẫn dữ liệu gốc (đã xác nhận):** `D:\Công việc\Quản trị dữ liệu lớn\MSH\config\data`

**Danh sách file nguồn (v1):**
- `Báo cáo tài chính 2020.xlsx`
- `Báo cáo tài chính 2021.xlsx`
- `Báo cáo tài chính 2022.xlsx`
- `Báo cáo tài chính 2023.xlsx`
- `Báo cáo tài chính 2024.xlsx`

**Quy ước:** Chuẩn hóa tên khoản mục xuyên năm (uniform chart of accounts).

---

## 7. Chỉ số & Dashboard (từ yêu cầu phân tích)

### 7.1 Nhóm chỉ số

- **Quy mô & cấu trúc:** Tổng TS, VCSH, LCT/Doanh thu, EBIT, LNST; hệ số tự tài trợ, tài trợ thường xuyên, nợ.
- **Hiệu quả:** ROS, ROA, ROE, ROC.
- **Chính sách:** VLC, tỷ suất đầu tư TS ngắn/dài hạn, tỷ lệ LN giữ lại vs cổ tức.
- **Tiềm lực:** Dòng tiền thuần 3 HĐ; hệ số tạo tiền; thanh toán hiện hành/nhanh/tức thời; ICR.
- **Tăng trưởng:** Trend doanh thu/LN; DuPont ROE.

### 7.2 Visual đề xuất

Card KPI, Line (trend), Stacked Column (cơ cấu vốn), Matrix (drill-down BCTC), Waterfall (LN), Combo/Gauge (thanh toán).

---

## 8. Roadmap (sau v1)

| Giai đoạn | Nội dung |
|-----------|----------|
| v1.1 | Airflow production, incremental load |
| v2 | Predictive: dự báo dòng tiền (time series) |
| v2 | Prescriptive + Slack/email alert tự động (anomaly) |
| v3 | Reverse ETL → ERP; streaming |

---

## 9. Rủi ro & giảm thiểu

| Rủi ro | Giảm thiểu |
|--------|------------|
| Tên khoản mục khác giữa các năm | Bảng mapping + error log cho khoản mới |
| Excel format lệch | Config header row per sheet; validation schema |
| Lookup fail | Default reject queue; không fail cả batch |
| DAX sai additive | Review measures; dùng CALCULATE filter account |

---

## 10. Tiêu chí nghiệm thu (Definition of Done)

- [ ] DDL DW deploy; row counts Dim/Fact khớp kỳ vọng
- [ ] Python ETL chạy end-to-end từ folder Excel
- [ ] Đối chiếu ≥ 5 chỉ tiêu mẫu vs báo cáo gốc
- [ ] 3 dashboard Power BI publish nội bộ
- [ ] Slack nhận đủ 8 batch notification khi chạy `notify_batches.py`
- [ ] Tài liệu: PRD, README ETL, `.env.example`

---

## 11. Phụ lục — Cấu trúc repo đề xuất

```
MSH/
├── docs/
│   └── PRD_MSH_DW_BI.md
├── config/
│   └── tasks.yaml
├── msh_etl/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── run_pipeline.py
├── scripts/
│   └── notify_batches.py
├── MSH_FINANCIAL_DW.sql
├── requirements.txt
└── .env.example
```

---

*Tài liệu sinh từ PJ_Hệ thống DW_BI MSH; stack ETL: Python thay SSIS.*
