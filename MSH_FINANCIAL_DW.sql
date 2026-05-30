create database MSH_Financial_DW;
go

use MSH_Financial_DW;
go

-- 1. Bảng chiều Khoản mục: Thêm trường Sign để phục vụ tính toán cộng/trừ
create table Dim_Account(
    Account_Key int identity(1,1) primary key, 
    Account_Code varchar(20) not null, -- Chuyển thành Not Null vì BCTC luôn có mã số chỉ tiêu
    Account_Name nvarchar(255) not null, 
    Account_Level_1 nvarchar(100) not null, 
    Account_Level_2 nvarchar(100),
    Account_Type nvarchar(50) not null,
    Report_Sign int default 1 -- 1 cho số dương, -1 cho các khoản giảm trừ/chi phí
);
go

-- 2. Bảng chiều Loại báo cáo
create table Dim_Statement_Type(
    Statement_Key int identity(1,1) primary key, 
    Statement_Name nvarchar(100) not null 
);
go

-- 3. Bảng chiều Thời gian: Giữ nguyên cấu trúc của bạn là rất tốt
create table Dim_Date(
    Date_Key int primary key, -- Không dùng identity vì sẽ map theo dạng YYYYMMDD
    Full_Date date not null, 
    [Month] int not null, 
    [Quarter] int not null, 
    [Year] int not null,
    Is_Year_End bit default 0 -- Thêm để đánh dấu báo cáo quyết toán năm
);
go

-- 4. Bảng sự kiện: Chuyển Snapshot_ID thành Identity và dùng BigInt cho dữ liệu lớn
create table Fact_Financial_Snapshot(
    Snapshot_ID bigint identity(1,1) primary key, 
    Date_Key int not null,
    Account_Key int not null,
    Statement_Key int not null,
    Amount decimal(19,4) not null, 
    -- Ràng buộc khóa ngoại
    constraint FK_FFS_DD foreign key (Date_Key) references Dim_Date(Date_Key),
    constraint FK_FFS_DA foreign key (Account_Key) references Dim_Account(Account_Key),
    constraint FK_FFS_DST foreign key (Statement_Key) references Dim_Statement_Type(Statement_Key)
);
go

-- Chạy lệnh này để xem tổng số dòng đã nạp vào Fact
SELECT COUNT(*) AS TongSoDongDaNap 
FROM Fact_Financial_Snapshot;

SELECT 'Dim_Date' AS TableName, COUNT(*) AS [RowCount] FROM Dim_Date
UNION ALL
SELECT 'Dim_Account', COUNT(*) FROM [Dim_Account] -- Đặt trong ngoặc cho chắc chắn
UNION ALL
SELECT 'Dim_Statement_Type', COUNT(*) FROM [Dim_Statement_Type];

-- Kiểm tra xem có dòng Fact nào không khớp với Dim không
-- Nếu kết quả trả về > 0, nghĩa là dữ liệu Fact của bạn đang có những mã lạ chưa có trong Dim
SELECT COUNT(*) AS SoDongBiLoi
FROM Fact_Financial_Snapshot F
LEFT JOIN Dim_Account A ON F.Account_Key = A.Account_Key
LEFT JOIN Dim_Date D ON F.Date_Key = D.Date_Key
WHERE A.Account_Key IS NULL OR D.Date_Key IS NULL;

-- Kiểm tra các dòng trùng lặp (nếu có)
SELECT Account_Key, Date_Key, Statement_Key, COUNT(*) AS SoLanXuatHien
FROM Fact_Financial_Snapshot
GROUP BY Account_Key, Date_Key, Statement_Key
HAVING COUNT(*) > 1;

-- Kiểm tra xu hướng dữ liệu
SELECT D.[Year], SUM(F.Amount) AS TongTien
FROM Fact_Financial_Snapshot F
JOIN Dim_Date D ON F.Date_Key = D.Date_Key
JOIN Dim_Account A ON F.Account_Key = A.Account_Key
WHERE A.Account_Name LIKE N'%Tiền%' -- Lọc theo tên chỉ tiêu của bạn
GROUP BY D.[Year]
ORDER BY D.[Year];

SELECT Account_Code, COUNT(*) FROM Dim_Account GROUP BY Account_Code HAVING COUNT(*) > 1;

SELECT Date_Key, COUNT(*) as SoDong
FROM Fact_Financial_Snapshot
GROUP BY Date_Key;

-- Kiểm tra các Date_Key đang có
SELECT Date_Key FROM Dim_Date;

-- Kiểm tra xem giá trị bị lỗi là gì (tạm thời tắt khóa ngoại để nạp)
ALTER TABLE Fact_Financial_Snapshot  NOCHECK CONSTRAINT FK_FFS_DD;

-- Đếm xem Fact đang có bao nhiêu dòng NULL ở cột quan trọng
SELECT COUNT(*) 
FROM Fact_Financial_Snapshot 
WHERE [Amount] IS NULL;

SELECT * FROM Dim_Account
SELECT * FROM Fact_Financial_Snapshot
SELECT * FROM Dim_Statement_Type

select f.Date_Key,a.Account_Name, f.Account_Key,f.Amount, f.Statement_Key, a.Report_Sign
from Fact_Financial_Snapshot f
left join Dim_Account a on f.Account_Key = a.Account_Key