# Luồng

## **1\. Giai đoạn Chuẩn bị & Thiết kế (Planning & Design)**

Giai đoạn này tập trung vào việc xác định mục tiêu và xây dựng "bản vẽ" cho hệ thống để đảm bảo tính nhất quán.

* \[ \] **Xác định câu hỏi nghiệp vụ:** Làm rõ các chỉ số cần trả lời về quy mô tài sản, biến động lợi nhuận (ROE, ROA) và sức mạnh dòng tiền của MSH qua 4 năm (2021-2024).  
* \[ \] **Thiết kế Kiến trúc 4 tầng:** Xác định luồng đi của dữ liệu từ Excel (Source) → SSIS/Python (ETL) → SQL Server (DW) → Power BI (Access).  
* \[ \] **Thiết kế Mô hình dữ liệu (ERD):** Xây dựng lược đồ hình sao (Star Schema) với trung tâm là bảng Sự kiện tài chính.  
  * \[ \] Xác định các bảng Chiều: Dim\_Date, Dim\_Account, Dim\_Statement\_Type.  
  * \[ \] Xác định bảng Sự kiện: Fact\_Financial\_Snapshot lưu trữ số dư/số phát sinh (Amount).  
* \[ \] **Xây dựng Từ điển dữ liệu (Data Dictionary):** Định nghĩa kiểu dữ liệu và ràng buộc cho từng trường (ví dụ: Amount dùng DECIMAL(18,2)).

---

## **2\. Giai đoạn Xây dựng Kho dữ liệu (Data Warehouse Implementation)**

Hiện thực hóa thiết kế trên hệ quản trị cơ sở dữ liệu SQL Server.

* \[ \] **Khởi tạo Database:** Tạo cơ sở dữ liệu MSH\_Financial\_DW trên SQL Server.  
* \[ \] **Tạo cấu trúc bảng vật lý:** Chạy các lệnh SQL để tạo bảng theo thiết kế Star Schema.  
* \[ \] **Thiết lập Khóa & Ràng buộc:** Khai báo Khóa chính (Primary Key) và Khóa ngoại (Foreign Key) để đảm bảo tính toàn vẹn tham chiếu.  
* \[ \] **Tối ưu hóa hiệu suất:** Cấu hình chỉ mục (Indexing) cho các cột thường xuyên truy vấn như Date\_Key, Account\_Key.

---

## **3\. Giai đoạn Phát triển Quy trình ETL (ETL Development)**

Đây là "xương sống" của hệ thống, giúp chuyển đổi dữ liệu thô từ Excel vào Kho dữ liệu.

* \[ \] **Kết nối nguồn dữ liệu (Extract):**  \[ \] Thiết lập kết nối tới 12 sheet Excel của MSH.  
  * \[ \] Sử dụng vòng lặp (Foreach Loop) để quét qua dữ liệu 4 năm tài chính.  
* \[ \] **Biến đổi dữ liệu (Transform):**  
  * \[ \] **Unpivot:** Xoay dữ liệu từ dạng cột ngang (các năm) sang dòng dọc chuẩn CSDL.  
  * \[ \] **Làm sạch:** Loại bỏ dòng trống (NULL), dòng tiêu đề thừa và chuẩn hóa kiểu dữ liệu.  
  * \[ \] **Ánh xạ khóa (Lookup):** Sử dụng khóa thay thế (Surrogate Key) để thay thế tên khoản mục bằng mã số tương ứng từ bảng Dim.  
* \[ \] **Nạp dữ liệu (Load):**  
  * \[ \] Tuân thủ thứ tự: Nạp các bảng **Dimension trước**, bảng **Fact sau**.  
  * \[ \] Thiết lập cơ chế xử lý lỗi (Error Handling) để ghi lại các dòng dữ liệu lỗi vào log file mà không làm sập tiến trình.

---

## **4\. Giai đoạn Trực quan hóa & Phân tích (BI & Visualization)**

Biến dữ liệu trong kho thành các Dashboard tương tác phục vụ ra quyết định.

* \[ \] **Kết nối & Mô hình hóa trên Power BI:**  
  * \[ \] Kết nối Power BI tới SQL Server và Import các bảng dữ liệu.  
  * \[ \] Tái lập mối quan hệ 1-nhiều giữa các bảng Dim và Fact.  
* \[ \] **Phát triển Logic nghiệp vụ (DAX):** Viết công thức cho các chỉ số phi cộng gộp như ROE, ROA, Hệ số thanh toán hiện hành.  
* \[ \] **Thiết kế 03 Dashboard chuyên sâu:**  
  * \[ \] **Tổng quan:** Quy mô tài sản và cấu trúc đòn bẩy.  
  * \[ \] **Hiệu quả:** Theo dõi biên lợi nhuận và mô hình thác nước bóc tách chi phí.  
  * \[ \] **Dòng tiền:** Cảnh báo thâm hụt tiền và khả năng thanh toán.

---

## **5\. Giai đoạn Đánh giá & Mở rộng (Evaluation & Future Roadmap)**

Kiểm tra hiệu quả và định hướng tích hợp công nghệ tiên tiến.

* \[ \] **Kiểm thử dữ liệu:** Đối chiếu số liệu trên Dashboard với báo cáo gốc để đảm bảo "Một phiên bản sự thật duy nhất".

# C1

### **CHƯƠNG 1: TỔNG QUAN LÝ THUYẾT**

#### **1.1. Tổng quan về phân tích dữ liệu doanh nghiệp**

**1.1.1. Khái niệm phân tích dữ liệu doanh nghiệp (Business Data Analytics)** 

Phân tích dữ liệu doanh nghiệp (Business Data Analytics \- BDA) là lĩnh vực chuyên sử dụng các công cụ, kỹ thuật và phương pháp nhằm trích xuất giá trị và hiểu biết từ dữ liệu mà doanh nghiệp thu thập được. Dữ liệu có thể đến từ nhiều nguồn như: hệ thống bán hàng, CRM, dữ liệu nhân sự, mạng xã hội, website, hay thậm chí là dữ liệu cảm biến IoT. BDA không chỉ dừng lại ở việc "xem dữ liệu", mà còn tập trung vào hiểu sâu bản chất, mối quan hệ, từ đó dự báo và đề xuất giải pháp. Trong thời đại dữ liệu lớn, các doanh nghiệp cần có hệ thống phân tích tự động, chính xác và theo thời gian thực thay vì chỉ dựa vào báo cáo thủ công.

**1.1.2. Vai trò của phân tích dữ liệu trong hoạt động quản trị** 

Trong môi trường kinh doanh cạnh tranh cao, việc ra quyết định dựa trên dữ liệu (data-driven decision making) đã trở thành một yêu cầu bắt buộc,. Phân tích dữ liệu hỗ trợ quản trị ở các khía cạnh:

* **Quản trị chiến lược:** Cung cấp góc nhìn toàn cảnh về thị trường, xu hướng tiêu dùng, hành vi khách hàng để điều chỉnh định hướng dài hạn (ví dụ: xác định sản phẩm tiềm năng để đầu tư).  
* **Quản trị vận hành:** Phát hiện các nút thắt, sự lãng phí hoặc các quy trình chưa tối ưu, từ đó đề xuất cải tiến (ví dụ: tối ưu chi phí logistics),.  
* **Marketing và bán hàng:** Phân tích hành vi người dùng, tỷ lệ chuyển đổi, và xác định phân khúc khách hàng phản hồi tốt với các chiến dịch.  
* **Quản trị rủi ro:** Phân tích các yếu tố tiềm ẩn gây tổn thất tài chính, gian lận hoặc gián đoạn chuỗi cung ứng.

**1.1.3. Các cấp độ phân tích dữ liệu: Mô tả, Chẩn đoán, Dự đoán và Đề xuất** 

Phân tích dữ liệu thường được chia thành 4 cấp độ với mức độ phức tạp và giá trị gia tăng dần,:

1. **Phân tích mô tả (Descriptive Analytics):** Trả lời câu hỏi *"Chuyện gì đã xảy ra?"*. Dựa vào dữ liệu quá khứ để cung cấp cái nhìn tổng quan về hiệu suất hay tình trạng hiện tại.  
2. **Phân tích chẩn đoán (Diagnostic Analytics):** Trả lời câu hỏi *"Tại sao lại xảy ra điều đó?"*. Cấp độ này so sánh, đối chiếu và truy vết nguyên nhân gây ra các biến động hoặc vấn đề.  
3. **Phân tích dự đoán (Predictive Analytics):** Trả lời câu hỏi *"Điều gì có thể xảy ra?"*. Sử dụng mô hình thống kê và học máy (Machine Learning) để dự báo xu hướng, kết quả tương lai,.  
4. **Phân tích đề xuất (Prescriptive Analytics):** Trả lời câu hỏi *"Chúng ta nên làm gì?"*. Gợi ý hành động cụ thể để tối ưu hóa kết quả kinh doanh dựa trên mô phỏng và thuật toán tối ưu.

**1.1.4. Công nghệ hỗ trợ phân tích dữ liệu hiện nay** 

Để triển khai hiệu quả BDA, cần sự phối hợp của một hệ sinh thái công nghệ đa dạng:

* **SQL Server / Oracle / MySQL:** Lưu trữ, truy vấn dữ liệu có cấu trúc, tạo mô hình Kho dữ liệu (Data Warehouse).  
* **Visual Studio \+ SSIS:** Thực hiện quy trình ETL (trích xuất, làm sạch, biến đổi và tải dữ liệu).  
* **Power BI / Tableau:** Trực quan hóa dữ liệu dưới dạng biểu đồ, bảng điều khiển (dashboard).  
* **Python / R:** Hỗ trợ phân tích nâng cao, xây dựng mô hình thống kê, học máy.

---

#### **1.2. Khái niệm Data Warehouse và vai trò của SQL Server**

**1.2.1. Khái niệm và đặc điểm của kho dữ liệu (Data Warehouse)** 

Kho dữ liệu (Data Warehouse) là một hệ thống lưu trữ dữ liệu tập trung được thiết kế nhằm hỗ trợ quá trình phân tích và ra quyết định trong doanh nghiệp. Các đặc điểm cốt lõi của Data Warehouse bao gồm,:

* **Định hướng chủ đề (Subject-Oriented):** Tổ chức theo các chủ đề phân tích cụ thể (bán hàng, tài chính, nhân sự) thay vì theo ứng dụng.  
* **Tích hợp (Integrated):** Dữ liệu được chuẩn hóa và tích hợp từ nhiều nguồn khác nhau để tạo ra sự nhất quán ("một phiên bản sự thật duy nhất").  
* **Không thay đổi (Non-volatile):** Dữ liệu lịch sử sau khi được tải vào sẽ không bị ghi đè hay xóa bỏ thường xuyên, phục vụ việc phân tích toàn vẹn.  
* **Có thời gian (Time-variant):** Dữ liệu luôn gắn liền với các mốc thời gian lịch sử, hỗ trợ phân tích xu hướng qua nhiều năm.

**1.2.2. Kiến trúc kho dữ liệu (3-tier, Star Schema, Snowflake Schema)**

 Data Warehouse thường áp dụng các mô hình kiến trúc vật lý và logic để tối ưu hóa khả năng truy vấn:

* **Mô hình Lược đồ Hình sao (Star Schema):** Gồm một Bảng sự kiện (Fact Table) ở trung tâm lưu trữ các chỉ số đo lường, được bao quanh bởi các Bảng chiều (Dimension Tables) chứa ngữ cảnh mô tả,.  
* **Mô hình Lược đồ Bông tuyết (Snowflake Schema):** Tương tự Star Schema nhưng các bảng chiều được chuẩn hóa (normalized) và chia nhỏ thành nhiều bảng phụ để tiết kiệm không gian lưu trữ.

**1.2.3. Sự khác biệt giữa Database và Data Warehouse** 

Data Warehouse không thay thế Database mà là phần bổ sung cho hệ thống thông tin.

* **Cơ sở dữ liệu (Database/OLTP):** Mục đích là lưu trữ và xử lý các giao dịch hàng ngày. Dữ liệu mang tính hiện tại, chi tiết, được chuẩn hóa cao (3NF) và cập nhật thường xuyên (insert/update/delete) với tốc độ nhanh.  
* **Kho dữ liệu (Data Warehouse/OLAP):** Mục đích là phân tích và hỗ trợ ra quyết định. Dữ liệu là lịch sử và tổng hợp, được tối ưu hóa theo mô hình đa chiều để đọc và truy vấn phân tích khối lượng lớn dữ liệu với tốc độ cao.

**1.2.4. Giới thiệu SQL Server: tính năng, kiến trúc, và ưu điểm** 

SQL Server là hệ quản trị cơ sở dữ liệu quan hệ (RDBMS) mạnh mẽ do Microsoft phát triển, cung cấp bộ công cụ toàn diện để xây dựng Data Warehouse và hệ thống BI.

* **Tính năng:** Hỗ trợ ngôn ngữ T-SQL linh hoạt; tích hợp SQL Server Management Studio (SSMS) để quản trị; SQL Server Integration Services (SSIS) cho quy trình ETL; và SQL Server Analysis Services (SSAS) cho mô hình phân tích OLAP.  
* **Ưu điểm:** Tích hợp liền mạch với hệ sinh thái Microsoft (Azure, Power BI), khả năng bảo mật và phân quyền cao, cùng hiệu suất xử lý dữ liệu lớn cực kỳ mạnh mẽ.

**1.2.5. SQL Server trong xây dựng và quản lý kho dữ liệu** 

Trong dự án BI, SQL Server đóng vai trò là "trái tim" trung tâm,:

* Thiết kế CSDL kho: Tạo cấu trúc bảng Fact và Dimension theo mô hình Star/Snowflake.  
* Tối ưu hóa: Quản lý chỉ mục (indexing) để tăng tốc độ phân tích.  
* Quản lý phân quyền: Kiểm soát truy cập bảo mật đến từng bảng, đảm bảo an toàn cho thông tin tài chính hay nhân sự.

---

#### **1.3. Quy trình ETL và ứng dụng Visual Studio trong ETL**

**1.3.1. Khái niệm quy trình ETL** 

Quy trình ETL là xương sống của hệ thống Kho dữ liệu, là viết tắt của ba từ: Extract (Trích xuất), Transform (Biến đổi), và Load (Nạp),,. Đây là quá trình tự động lấy dữ liệu từ các hệ thống vận hành (như phần mềm kế toán, CRM, file Excel rời rạc), xử lý chúng và đưa vào Data Warehouse để sẵn sàng cho việc phân tích.

**1.3.2. Extract (Trích xuất dữ liệu)** 

Trích xuất là bước đầu tiên để thu thập và đọc dữ liệu từ nhiều nguồn đa dạng (CSDL quan hệ, Flat files, CSV, API, v.v.),. Ở giai đoạn này, dữ liệu thô thường được sao chép và đưa vào vùng lưu trữ tạm (Staging Area) nhằm đảm bảo quá trình xử lý không làm ảnh hưởng đến hiệu năng của các hệ thống giao dịch gốc.

**1.3.3. Transform (Làm sạch và biến đổi dữ liệu)** 

Đây là bước phức tạp và tạo ra nhiều giá trị nhất trong ETL,. Các thao tác Transform bao gồm:

* **Làm sạch (Cleansing):** Loại bỏ dữ liệu trống (NULL), lọc các dòng trùng lặp, và xử lý các lỗi định dạng.  
* **Chuẩn hóa và tích hợp:** Đồng nhất tên gọi các khoản mục, thay đổi kiểu dữ liệu, "xoay trục" (Unpivot) từ cấu trúc bảng tính sang cấu trúc cột dọc chuẩn của CSDL.  
* **Gán khóa (Surrogate Keys):** Thực hiện tra cứu (Lookup) để ánh xạ mã nghiệp vụ thành các Khóa thay thế dạng số nguyên trong Kho dữ liệu.

**1.3.4. Load (Nạp dữ liệu)** 

Đẩy dữ liệu đã được làm sạch và định dạng chuẩn vào các cấu trúc bảng trong Data Warehouse. Nguyên tắc cốt lõi của bước Load là phải nạp các bảng Chiều (Dimension) trước, sau đó mới nạp bảng Sự kiện (Fact) để đảm bảo tính toàn vẹn tham chiếu (Referential Integrity),. Quá trình Load cũng chịu trách nhiệm xử lý các logic thay đổi dữ liệu theo thời gian (Slowly Changing Dimensions \- SCD).

**1.3.5. Ứng dụng Visual Studio (SSIS) trong ETL** 

SQL Server Integration Services (SSIS) tích hợp trong Visual Studio là công cụ chuyên dụng để xây dựng quy trình ETL. SSIS cung cấp giao diện kéo-thả (drag & drop) trực quan, cho phép thiết kế Luồng dữ liệu (Data Flow) tự động hóa. Các ưu điểm khi dùng SSIS bao gồm: khả năng tự động hóa luồng xử lý dữ liệu thay vì làm thủ công, quản lý và chuyển hướng luồng lỗi (Error Handling), và ghi vết (audit) toàn bộ tiến trình nạp,.

---

#### **1.4. Giới thiệu về Power BI và vai trò trực quan hóa dữ liệu**

**1.4.1. Giới thiệu hệ sinh thái Power BI** 

Power BI là nền tảng phân tích và trực quan hóa dữ liệu hàng đầu của Microsoft. Hệ sinh thái của nó bao gồm,:

* **Power BI Desktop:** Ứng dụng Windows miễn phí dùng để kết nối, mô hình hóa dữ liệu (Data Modeling) và thiết kế báo cáo.  
* **Power BI Service:** Nền tảng đám mây trực tuyến (SaaS) cho phép người dùng chia sẻ, xuất bản Dashboard, thiết lập phân quyền và làm việc cộng tác.  
* **Power BI Gateway:** Cổng kết nối bảo mật làm nhiệm vụ đồng bộ và tự động làm mới (refresh) dữ liệu từ máy chủ nội bộ lên đám mây.

**1.4.2. Vai trò của trực quan hóa dữ liệu** 

Trực quan hóa dữ liệu là quá trình chuyển đổi các thông tin, con số hoặc tệp dữ liệu thô khổng lồ thành hình ảnh trực quan (đồ thị, biểu đồ, bản đồ). Vai trò của nó là cải thiện và tự động hóa quá trình giao tiếp bằng hình ảnh, giúp não bộ con người nhanh chóng tiếp nhận, phân tích, và nhìn ra các câu chuyện ẩn giấu đằng sau dữ liệu,.

**1.4.3. Lợi ích của trực quan hóa dữ liệu trong phân tích và ra quyết định** 

Trực quan hóa hoạt động như một "kính lúp" giúp nhà phân tích và nhà quản trị hiểu sâu sắc dữ liệu,:

* **Trong phân tích:** Tăng tốc độ hiểu dữ liệu thay vì đọc hàng ngàn dòng bảng tính; phát hiện mối quan hệ giữa các biến (ví dụ: chi phí quảng cáo và doanh số); xác định xu hướng/mô hình tiềm ẩn; và cảnh báo các bất thường (anomalies) để xử lý sớm,.  
* **Trong ra quyết định:** Cung cấp thông tin rõ ràng, dễ hiểu cho ban lãnh đạo mà không đòi hỏi chuyên môn sâu về dữ liệu; hỗ trợ ra quyết định kịp thời với Dashboard thời gian thực; tăng tính minh bạch, thống nhất và loại bỏ cảm tính khi họp bàn chiến lược,.

**1.4.4. Các công cụ trực quan hóa phổ biến trong Power BI** 

Power BI cung cấp một loạt các Visuals đa dạng để xây dựng các bảng điều khiển quản trị,:

* **Biểu đồ cột (Column Chart) & Biểu đồ đường (Line Chart):** Theo dõi xu hướng và so sánh quy mô các chỉ số theo thời gian.  
* **Biểu đồ kết hợp (Combo Chart):** Thể hiện đồng thời quy mô (cột) và tỷ lệ hoặc đường xu hướng (đường) trên cùng một trục.  
* **Biểu đồ điểm (Scatter Chart):** Tìm kiếm mối tương quan giữa hai biến số.  
* **Biểu đồ dạng cây (Treemap) & Thẻ KPI:** Biểu diễn tỷ trọng thành phần và làm nổi bật các con số tổng quan quan trọng nhất.

**1.4.5. Khả năng tích hợp dữ liệu từ SQL Server và các nguồn khác** 

Khả năng mạnh mẽ nhất của Power BI là tích hợp đa nguồn. Nó hỗ trợ kết nối trực tiếp (DirectQuery) hoặc nhập (Import) dữ liệu từ Data Warehouse trên SQL Server. Đồng thời, Power BI có thể kết hợp thêm với các nguồn dữ liệu bên ngoài (Excel, CSV, Web, các API, nền tảng Cloud như Azure/AWS) vào chung một mô hình dữ liệu (Data Model) để đối chiếu và phân tích toàn diện.

**1.4.6. Ứng dụng Power BI trong phân tích doanh nghiệp** 

Đối với một dự án quản trị thực tế (ví dụ như phân tích hoạt động kinh doanh), Power BI giải quyết bài toán dữ liệu phân tán bằng cách cung cấp một cái nhìn tổng thể duy nhất,. Ứng dụng tập trung vào việc:

* Theo dõi biến động doanh thu, lợi nhuận, KPI thời gian thực.  
* Đo lường chính xác hiệu suất của từng phòng ban, nhân viên, hay từng chiến dịch sản phẩm.  
* Xây dựng các Dashboard phân quyền theo từng đối tượng: Góc nhìn chiến lược cho Ban Giám đốc, góc nhìn chiến thuật cho Quản lý cấp trung, và góc nhìn vận hành cho Nhân viên. Điều này rút ngắn thời gian xử lý và tạo ra lợi thế cạnh tranh nhờ khả năng nhận diện điểm nghẽn tức thời.

# C2

### **2.1 Mô tả vấn đề doanh nghiệp gặp phải**

Đối với công ty MSH, trong bối cảnh dữ liệu tài chính kéo dài qua 4 năm (2021 \- 2024), việc quản lý và phân tích đang đối mặt với các vấn đề cốt lõi sau:

* **Dữ liệu phân tán và rào cản tổng hợp thủ công:** Dữ liệu Báo cáo tài chính (Bảng cân đối kế toán, Kết quả kinh doanh, Lưu chuyển tiền tệ) hiện đang nằm rời rạc ở các file Excel qua từng năm. Việc phải tổng hợp thủ công từ 12 sheet Excel để tính toán chuỗi dữ liệu lịch sử gây mất thời gian, dễ sai sót và tạo ra các "ốc đảo dữ liệu".  
* **Biến động tài chính cần được làm rõ nguyên nhân:** Qua dữ liệu thô, có thể thấy tình hình kinh doanh của MSH có nhiều biến động. Ví dụ, năm 2022 lợi nhuận trước thuế đạt 439 tỷ VNĐ, nhưng năm 2023 giảm xuống còn 306 tỷ VNĐ. Đặc biệt, dòng tiền thuần từ hoạt động kinh doanh năm 2023 bị âm (-7,6 tỷ VNĐ). Ban lãnh đạo cần một công cụ phân tích sâu để chẩn đoán nguyên nhân (Diagnostic Analytics) đằng sau những biến động này.  
* **Thiếu cái nhìn toàn cảnh và thời gian thực:** Ban lãnh đạo thường phải đợi cuối kỳ để bộ phận kế toán tổng hợp báo cáo. Doanh nghiệp đang thiếu một hệ thống theo dõi tự động, trực quan hóa các chỉ số quan trọng (KPIs) như ROE, ROA, Hệ số tạo tiền, Tỷ lệ đòn bẩy,... để ra quyết định kịp thời.

### **2.2 Đề xuất giải pháp phân tích dữ liệu**

Để giải quyết triệt để các vấn đề trên, giải pháp tối ưu là xây dựng một **Hệ thống Kho dữ liệu (Data Warehouse) kết hợp Business Intelligence (BI)** tập trung. Quy trình triển khai bao gồm:

* **Xây dựng Kho dữ liệu (Data Warehouse):** Sử dụng hệ quản trị CSDL (như SQL Server) để thiết kế mô hình đa chiều (Star Schema). Cấu trúc sẽ bao gồm các bảng chiều (Dim\_Date, Dim\_Account, Dim\_Statement\_Type) và bảng sự kiện (Fact\_Financial\_Snapshot) lưu trữ số dư và số phát sinh của các khoản mục tài chính.  
* **Triển khai quy trình ETL:** Tự động hóa việc trích xuất (Extract) dữ liệu từ 4 file Excel (2021-2024), chuyển đổi (Transform) bằng cách chuẩn hóa/gắn thẻ các khoản mục kế toán thống nhất qua các năm (uniform chart of accounts), và nạp (Load) vào Data Warehouse.  
* **Trực quan hóa bằng Power BI:** Kết nối Power BI với Data Warehouse để xây dựng các Dashboard tương tác. Power BI sẽ đảm nhiệm việc tính toán các tỷ số tài chính (những dữ liệu không cộng gộp \- non-additive facts) bằng ngôn ngữ DAX, cung cấp cái nhìn trực quan và các báo cáo tự động thay cho Excel truyền thống.

### **2.3 Xác định các nguồn dữ liệu cần thu thập**

Nguồn dữ liệu đầu vào (Data Source Layer) đã có sẵn và rất rõ ràng:

* **Nguồn dữ liệu:** Các tệp báo cáo tài chính (dạng Excel) của công ty MSH trong 4 năm liên tiếp: 2021, 2022, 2023 và 2024\.  
* **Phạm vi bảng dữ liệu trong mỗi file:**  
  1. *Bảng Cân đối kế toán:* Cung cấp dữ liệu về Tài sản, Nợ phải trả, Vốn chủ sở hữu tại thời điểm cuối năm.  
  2. *Báo cáo Kết quả hoạt động kinh doanh:* Cung cấp dữ liệu về Doanh thu, Chi phí, và Lợi nhuận phát sinh trong năm.  
  3. *Báo cáo Lưu chuyển tiền tệ:* Cung cấp chi tiết dòng tiền thu/chi từ 3 hoạt động: Kinh doanh, Đầu tư, Tài chính.

### **2.4 Yêu cầu và tiêu chí phân tích**

Dựa trên mục tiêu quản trị tài chính, hệ thống Dashboard trên Power BI phải đáp ứng các yêu cầu và nhóm tiêu chí phân tích cụ thể sau:

**1\. Yêu cầu hệ thống:**

* Hợp nhất dữ liệu xuyên suốt 4 năm liền mạch, cho phép người dùng dùng bộ lọc (Slicer) để so sánh chéo (Drill-across) giữa các năm tài chính.  
* Tự động hóa tính toán các chỉ số phức tạp bằng DAX, đảm bảo tính chính xác tuyệt đối của mô hình DuPont hoặc các tỷ số.

**2\. Tiêu chí phân tích (Key Metrics):** Hệ thống sẽ được thiết kế thành 4 phân hệ (Dashboards) tương ứng với 4 chuyên đề phân tích doanh nghiệp:

* **Phân tích khái quát tình hình tài chính:**  
  * *Quy mô tài chính:* Tổng tài sản, Vốn CSH, Tổng doanh thu/LCT, EBIT, Lợi nhuận sau thuế.  
  * *Cấu trúc tài chính:* Hệ số tự tài trợ, Hệ số tài trợ thường xuyên, Hệ số nợ để đo lường mức độ an toàn/rủi ro đòn bẩy.  
  * *Khả năng sinh lời:* Hệ số sinh lời hoạt động (ROS), Hệ số sinh lời tài sản (ROA), Hệ số sinh lời vốn CSH (ROE), Hệ số sinh lời vốn kinh doanh (ROC).  
* **Phân tích chính sách tài chính:**  
  * *Chính sách huy động vốn:* Cơ cấu và sự biến động nguồn vốn, xác định Nhu cầu vốn lưu chuyển (VLC).  
  * *Chính sách đầu tư:* Tỷ suất đầu tư tài sản ngắn hạn, tỷ suất đầu tư tài sản cố định/dài hạn, tỷ suất đầu tư tài chính để xem dòng vốn của MSH đang tập trung vào đâu.  
  * *Phân phối lợi nhuận:* Tỷ lệ lợi nhuận giữ lại tái đầu tư so với tỷ lệ chi trả cổ tức.  
* **Phân tích tiềm lực tài chính:**  
  * *Lưu chuyển tiền tệ:* Trực quan hóa dòng tiền thuần từ HĐ Kinh doanh, HĐ Đầu tư và HĐ Tài chính. Đo lường Hệ số tạo tiền (Dòng tiền thu / Dòng tiền chi) để cảnh báo rủi ro thâm hụt tiền.  
  * *Khả năng thanh toán:* Hệ số thanh toán hiện hành, thanh toán nhanh, thanh toán tức thời, và hệ số thanh toán lãi vay (ICR) để kiểm tra áp lực nợ.  
* **Phân tích tăng trưởng và dự báo:**  
  * Phân tích xu hướng (Trend Analysis) về tăng trưởng doanh thu và lợi nhuận qua các năm.  
  * Phân tích nhân tố (áp dụng mô hình DuPont) để bóc tách nguyên nhân tác động đến ROE của MSH.

# C3

# 3.1

### **CHƯƠNG 3: THIẾT KẾ VÀ TRIỂN KHAI HỆ THỐNG**

#### **3.1. Xây dựng kho dữ liệu (Data Warehouse) trên SQL Server**

**3.1.1. Phân tích yêu cầu và thiết kế kiến trúc**

**1\. Mục tiêu tổng thể** 

Xây dựng một Data Warehouse (Kho dữ liệu) trên nền tảng SQL Server để hỗ trợ công ty MSH:

* Quản lý và tích hợp tập trung dữ liệu BCTC (Bảng cân đối kế toán, Kết quả kinh doanh, Lưu chuyển tiền tệ) xuyên suốt 4 năm.  
* Cung cấp "một phiên bản sự thật duy nhất" (Single Source of Truth) phục vụ phân tích khái quát, đánh giá chính sách/tiềm lực tài chính và dự báo.

**Các câu hỏi nghiệp vụ cần trả lời:**

* Quy mô và cấu trúc tài sản/nguồn vốn của MSH thay đổi như thế nào qua các năm?  
* Đâu là nguyên nhân (nhân tố) dẫn đến sự biến động của tỷ suất sinh lời ROE, ROA?  
* Sức mạnh dòng tiền (dòng tiền thuần từ hoạt động kinh doanh, đầu tư, tài chính) có đảm bảo khả năng thanh toán không?

**2\. Kiến trúc hệ thống kho dữ liệu (Data Warehouse Architecture)** 

Hệ thống được thiết kế theo kiến trúc 4 tầng chuẩn (4-tier architecture):

* **Tầng nguồn dữ liệu (Data Source Layer):** Tập hợp 12 sheet Excel (Bảng CĐKT, KQKD, LCTT) của 4 năm. Dữ liệu này ban đầu nằm rời rạc, cấu trúc trải ngang theo năm nên cần chuẩn hóa.  
* **Tầng xử lý ETL (Extract – Transform – Load):** Trích xuất dữ liệu từ Excel, thực hiện thao tác *Unpivot* để chuyển cột thành hàng, làm sạch các giá trị rỗng/lỗi, đồng nhất tên khoản mục kế toán giữa các năm và nạp vào SQL Server.  
* **Tầng lưu trữ dữ liệu (Data Warehouse):** Cơ sở dữ liệu tập trung trên SQL Server được thiết kế theo mô hình Star Schema (Lược đồ hình sao) tối ưu cho việc truy vấn.  
* **Tầng truy cập dữ liệu (Access Layer):** Cung cấp dữ liệu đã được mô hình hóa cho Microsoft Power BI để tính toán các tỷ số tài chính (bằng DAX) và xây dựng Dashboard.

---

**3.1.2. Thiết kế mô hình dữ liệu (ER Diagram)**

**1\. Mục tiêu và nguyên tắc thiết kế** 

Mô hình dữ liệu được thiết kế nhằm xác định rõ các thực thể (bảng), thuộc tính và mối quan hệ giữa chúng, đảm bảo dữ liệu tổ chức chặt chẽ, tránh trùng lặp.

* **Nguyên tắc:** Mỗi thực thể đại diện cho một đối tượng nghiệp vụ (Kỳ báo cáo, Khoản mục tài chính...). Mỗi bảng có Khóa chính (Primary Key) để định danh và Khóa ngoại (Foreign Key) để liên kết.  
* **Lựa chọn mô hình:** Sử dụng **Star Schema** với một bảng Sự kiện (Fact Table) ở trung tâm lưu trữ số dư/số phát sinh, bao quanh là các bảng Chiều (Dimension Tables) chứa thông tin mô tả.

**2\. Các thực thể chính trong hệ thống MSH:**

* **Dim\_Date (Kỳ báo cáo):** Quản lý thời gian phát sinh báo cáo (Tháng, Quý, Năm).  
* **Dim\_Account (Khoản mục tài chính):** Quản lý danh mục các chỉ tiêu (Tiền mặt, Doanh thu, Lợi nhuận...) và phân cấp của chúng (Ví dụ: Tổng tài sản \-\> Tài sản ngắn hạn).  
* **Dim\_Statement\_Type (Loại báo cáo):** Phân loại dòng dữ liệu thuộc Bảng CĐKT, KQKD hay LCTT.  
* **Fact\_Financial\_Snapshot (Sự kiện tài chính):** Bảng sự kiện dạng ảnh chụp định kỳ, lưu trữ giá trị (Amount) của từng khoản mục tại mỗi kỳ báo cáo. Các tỷ số tài chính không được lưu ở đây mà sẽ do Power BI tính toán.

---

**3.1.3. Tạo cấu trúc bảng dữ liệu (Data Dictionary)**

Dựa trên yêu cầu của nghiệp vụ tài chính, cấu trúc các bảng vật lý được định nghĩa trong SQL Server như sau:

**Bảng 1: Bảng chiều Khoản mục tài chính – Dim\_Account**

| Tên trường trong CSDL | Kiểu dữ liệu | Ràng buộc | Ghi chú |
| ----- | ----- | ----- | ----- |
| **Account\_Key** | INT | Primary Key | Mã định danh tự tăng (Surrogate Key) của khoản mục. |
| Account\_Code | VARCHAR(20) | Nullable | Mã khoản mục theo chuẩn kế toán (nếu có, VD: 110, 200). |
| Account\_Name | NVARCHAR(255) | Not Null | Tên khoản mục (VD: Tiền và tương đương tiền). |
| Account\_Level\_1 | NVARCHAR(100) | Not Null | Phân cấp mức 1 (VD: Tổng Tài Sản, Tổng Nguồn Vốn). |
| Account\_Level\_2 | NVARCHAR(100) | Nullable | Phân cấp mức 2 (VD: Tài sản ngắn hạn). |
| Account\_Type | NVARCHAR(50) | Not Null | Phân loại gốc: Tài sản, Nợ, Vốn CSH, Doanh thu, Chi phí. |

**Bảng 2: Bảng chiều Loại báo cáo – Dim\_Statement\_Type**

| Tên trường trong CSDL | Kiểu dữ liệu | Ràng buộc | Ghi chú |
| ----- | ----- | ----- | ----- |
| **Statement\_Key** | INT | Primary Key | Mã loại báo cáo. |
| Statement\_Name | NVARCHAR(100) | Not Null | Tên báo cáo (Bảng CĐKT, KQKD, LCTT). |

**Bảng 3: Bảng chiều Thời gian – Dim\_Date**

| Tên trường trong CSDL | Kiểu dữ liệu | Ràng buộc | Ghi chú |
| ----- | ----- | ----- | ----- |
| **Date\_Key** | INT | Primary Key | Định dạng YYYYMMDD (VD: 20231231). |
| Full\_Date | DATE | Not Null | Ngày chốt số liệu báo cáo. |
| Month | INT | Not Null | Tháng báo cáo (1-12). |
| Quarter | INT | Not Null | Quý báo cáo (1-4). |
| Year | INT | Not Null | Năm tài chính (2021, 2022, 2023, 2024). |

**Bảng 4: Bảng sự kiện Trung tâm – Fact\_Financial\_Snapshot**

| Tên trường trong CSDL | Kiểu dữ liệu | Ràng buộc | Ghi chú |
| ----- | ----- | ----- | ----- |
| Snapshot\_ID | INT | Primary Key | ID dòng sự kiện tự tăng. |
| **Date\_Key** | INT | Foreign Key | Trỏ tới Dim\_Date.Date\_Key. |
| **Account\_Key** | INT | Foreign Key | Trỏ tới Dim\_Account.Account\_Key. |
| **Statement\_Key** | INT | Foreign Key | Trỏ tới Dim\_Statement\_Type.Statement\_Key. |
| Amount | DECIMAL(18,2) | Not Null | Số tiền (số dư cuối kỳ hoặc số phát sinh trong kỳ) của khoản mục. |

**Mối quan hệ (Relationships):** Mỗi bản ghi trong bảng Fact\_Financial\_Snapshot bắt buộc phải có liên kết khóa ngoại (Foreign Key) tới đầy đủ 3 bảng Dimension (Dim\_Date, Dim\_Account, Dim\_Statement\_Type). Ví dụ một dòng dữ liệu sẽ có dạng: 20231231 (Cuối năm 2023\) | 15 (Mã TK Doanh thu) | 2 (Mã Báo cáo KQKD) | 5,000,000,000 (5 tỷ VND).

# 3.2

**3.2. Thực hiện quy trình ETL bằng Visual Studio**

**3.2.1. Khái quát quy trình ETL (Extract – Transform – Load)** 

Quy trình ETL là xương sống của mọi hệ thống Kho dữ liệu, có nhiệm vụ chuyển đổi dữ liệu thô thành thông tin có giá trị phân tích. Đối với dự án phân tích tài chính công ty MSH, dữ liệu đầu vào đang nằm rải rác ở 12 sheet Excel (Bảng cân đối kế toán, Kết quả kinh doanh, Lưu chuyển tiền tệ trong 4 năm). Quy trình ETL được xây dựng bằng công cụ **SQL Server Integration Services (SSIS)** tích hợp trong Visual Studio sẽ thực hiện 3 nhiệm vụ cốt lõi:

* **Extract (Trích xuất):** Đọc toàn bộ dữ liệu lịch sử từ các tệp báo cáo tài chính Excel của MSH.  
* **Transform (Biến đổi):** Đây là bước quan trọng nhất nhằm làm sạch dữ liệu, chuẩn hóa tên các khoản mục kế toán, chuyển đổi cấu trúc cột ngang (các năm) thành cấu trúc dòng dọc (Unpivot) để phù hợp với mô hình CSDL quan hệ, và thay thế các mã nghiệp vụ bằng Khóa thay thế (Surrogate Key).  
* **Load (Nạp):** Phân phối dữ liệu đã xử lý vào các bảng Chiều (Dimension) và bảng Sự kiện (Fact\_Financial\_Snapshot) trong SQL Server Data Warehouse.

**3.2.2. Kết nối và trích xuất dữ liệu từ file Excel** 

Quá trình thiết lập môi trường trích xuất trên Visual Studio (SSDT) bao gồm các bước:

**1\. Khởi tạo dự án SSIS:**

* Mở Visual Studio, tạo một **Integration Services Project** mới và đặt tên (ví dụ: MSH\_Financial\_ETL).

**2\. Thiết lập trình quản lý kết nối (Connection Managers):** Để hệ thống có thể giao tiếp giữa nguồn và đích, cần thiết lập hai loại kết nối:

* **Excel Connection Manager:** Khai báo đường dẫn đến thư mục chứa các tệp Báo cáo tài chính MSH. Ví dụ: MSH\_BCTC\_2021\_2024.xlsx. Do cấu trúc báo cáo của 4 năm có thể nằm ở các tệp hoặc sheet khác nhau, có thể sử dụng vòng lặp *Foreach Loop Container* trong SSIS để quét tự động qua tất cả các file.  
* **OLE DB Connection Manager:** Khai báo kết nối đích trỏ tới SQL Server (ví dụ: cơ sở dữ liệu MSH\_Financial\_DW), sử dụng xác thực Windows Authentication hoặc SQL Server Authentication.

**3\. Trích xuất dữ liệu (Extract):**

* Trong tab Control Flow, tạo một **Data Flow Task**.  
* Sử dụng component **Excel Source** kéo vào vùng làm việc, trỏ tới các sheet Bảng CĐKT, KQKD, LCTT để đọc luồng dữ liệu thô ban đầu.

**3.2.3. Các bước xử lý dữ liệu: Làm sạch và chuẩn hóa** 

Ngay sau khi dữ liệu rời khỏi Excel Source, nó sẽ đi qua một chuỗi các phép biến đổi (Transformations) trong SSIS. Đối với dữ liệu tài chính, các bước xử lý bao gồm:

* **Unpivot (Chuyển cột thành dòng):** Báo cáo tài chính trên Excel thường dàn ngang các năm (Cột A: Chỉ tiêu, Cột B: Năm 2021, Cột C: Năm 2022). Cơ sở dữ liệu không hiểu cấu trúc này. Component Unpivot trong SSIS sẽ "xoay" dữ liệu này thành 3 cột: Tên\_Khoản\_Mục, Năm\_Báo\_Cáo, và Số\_Tiền (Amount).  
* **Data Conversion (Ép kiểu dữ liệu):** Excel Source thường tự động nhận diện sai kiểu dữ liệu (ví dụ chuỗi Unicode DT\_WSTR thay vì DT\_STR). Component Data Conversion được dùng để ép kiểu cột Số\_Tiền thành kiểu số thập phân độ chính xác cao DT\_NUMERIC (18,2) và chuẩn hóa các cột văn bản.  
* **Làm sạch và Chuẩn hóa (Conditional Split / Derived Column):**  
  * Loại bỏ các dòng trống, dòng tiêu đề phụ, hoặc dòng tính toán tổng cộng bị thừa từ Excel bằng Conditional Split (ví dụ: ISNULL(Số\_Tiền)).  
  * Dùng Derived Column để gán thêm nhãn phân loại báo cáo (ví dụ: Gắn nhãn "CĐKT" cho luồng dữ liệu lấy từ sheet Bảng cân đối kế toán).  
* **Đường ống Khóa thay thế (Surrogate Key Pipeline \- Lookup):** Để đảm bảo tính toàn vẹn tham chiếu (Referential Integrity), dòng dữ liệu tài chính (Fact) không được lưu tên khoản mục dạng chuỗi, mà phải dùng Khóa.  
  * **Lookup Dim\_Account:** So khớp Tên\_Khoản\_Mục từ Excel với bảng Dim\_Account trong SQL Server để lấy ra Account\_Key dạng số nguyên.  
  * **Lookup Dim\_Date:** Chuyển đổi Năm\_Báo\_Cáo hoặc kỳ báo cáo để lấy ra Date\_Key.  
  * *Xử lý lỗi Lookup:* Nếu có một khoản mục mới xuất hiện trong BCTC năm 2024 mà chưa có trong danh mục hệ thống, SSIS sẽ chuyển dòng dữ liệu đó sang một luồng lỗi (Error Output) lưu vào tệp .txt để kế toán viên rà soát, tránh làm sập toàn bộ tiến trình nạp (Fail Component).

**3.2.4. Nạp dữ liệu vào Data Warehouse** 

Bước cuối cùng là nạp luồng dữ liệu đã được làm sạch hoàn toàn vào SQL Server.

**1\. Cấu hình OLE DB Destination:**

* Kéo thả component **OLE DB Destination** vào cuối luồng Data Flow.  
* Tiến hành ánh xạ (Mappings) các cột từ luồng dữ liệu SSIS vào các cột vật lý trong bảng Fact\_Financial\_Snapshot (ví dụ: Account\_Key \-\> Account\_Key, Số\_Tiền \-\> Amount).  
* Bỏ chọn "Keep Identity" để SQL Server tự động tạo khóa chính Snapshot\_ID tự tăng cho bảng Fact. Cấu hình *Rows per batch* khoảng 10,000 dòng để tối ưu hóa hiệu suất bộ nhớ khi load.

**2\. Thiết lập thứ tự nạp dữ liệu (Load Sequencing):** Nguyên tắc bất di bất dịch của Data Warehouse là **bảng Chiều (Dimension) phải được nạp trước, bảng Sự kiện (Fact) nạp sau**.

* Trong tab Control Flow của SSIS, bạn phải dùng các mũi tên điều hướng (Precedence Constraints) để buộc hệ thống chạy các Data Flow Task nạp Dim\_Account, Dim\_Statement\_Type, Dim\_Date hoàn tất thành công.  
* Chỉ khi các bảng Dim đã cập nhật đầy đủ, Data Flow Task nạp Fact\_Financial\_Snapshot mới được phép kích hoạt để tránh vi phạm khóa ngoại (Foreign Key constraints).

**3\. Xử lý lỗi hệ thống nạp (Error Handling):** Trong OLE DB Destination, tính năng **Error Output** được thiết lập thành chế độ Redirect Row. Nếu một dòng dữ liệu bị lỗi (ví dụ: số tiền vượt quá giới hạn hoặc lỗi tràn kiểu dữ liệu), dòng đó sẽ bị chuyển hướng ghi vào một tệp Error\_Log\_Fact.txt thay vì làm dừng đột ngột toàn bộ tiến trình chạy (crash). Điều này đảm bảo quy trình ETL có tính tự động hóa cao và cung cấp cơ chế lưu vết kiểm toán (audit trail) chuẩn mực cho dữ liệu tài chính.

# 3.3

### **3.3 Xây dựng báo cáo và dashboard bằng Power BI**

Sau khi dữ liệu Báo cáo tài chính (BCTC) đã được xử lý làm sạch và nạp thành công vào SQL Server Data Warehouse (ở bước 3.2), Power BI sẽ đóng vai trò là công cụ Business Intelligence (BI) ở tầng giao diện người dùng (Presentation Layer). Power BI sẽ truy vấn trực tiếp vào kho dữ liệu này để tính toán các chỉ số và trực quan hóa thành các Dashboard quản trị.

#### **3.3.1 Thiết kế báo cáo theo yêu cầu phân tích**

**1\. Mục tiêu thiết kế báo cáo** 

Báo cáo BI phải tuân thủ nguyên tắc "đơn giản và nhanh chóng" (simple and fast) để đáp ứng nhu cầu của người dùng nghiệp vụ. Mục tiêu của bước này là giúp Ban giám đốc và Giám đốc Tài chính (CFO) công ty MSH dễ dàng:

* Theo dõi bức tranh toàn cảnh về quy mô tài sản, nguồn vốn và các chỉ số hoạt động quan trọng (KPIs).  
* Nhận diện xu hướng dòng tiền và hiệu quả sinh lời qua 4 năm để ra quyết định chiến lược.

**2\. Xác định yêu cầu phân tích và Chỉ số chính (Key Metrics)** 

Dựa trên 4 mục tiêu phân tích tài chính đã đề ra ở Chương 2, hệ thống cần tính toán và hiển thị các thước đo cốt lõi sau:

* **Quy mô & Cấu trúc:** Tổng tài sản, Vốn chủ sở hữu, Tổng luân chuyển thuần, Hệ số tự tài trợ, Hệ số tài trợ thường xuyên.  
* **Hiệu quả sinh lời:** Lợi nhuận trước thuế và lãi vay (EBIT), Lợi nhuận sau thuế (LNST), Tỷ suất sinh lời ROA, ROE, ROS.  
* **Dòng tiền:** Lưu chuyển tiền thuần từ HĐKD/Đầu tư/Tài chính, Hệ số tạo tiền.

**3\. Thiết kế bố cục (Report Layout) và Chọn loại biểu đồ** 

Bố cục báo cáo được chia thành 3 phần rõ ràng: Header (chứa Tiêu đề và Bộ lọc Slicer như Năm, Quý), Phần chính (Biểu đồ tổng quan) và Phần chi tiết (Bảng ma trận dữ liệu). Để trực quan hóa số liệu tài chính MSH, các loại biểu đồ sau sẽ được sử dụng:

* **Thẻ KPI (Card):** Hiển thị các con số quan trọng nhất của năm hiện tại (Tổng Tài sản, LNST, ROE).  
* **Biểu đồ đường (Line Chart):** Rất mạnh mẽ để theo dõi xu hướng của ROE, ROA, hoặc biên lợi nhuận qua 4 năm kinh doanh.  
* **Biểu đồ cột (Column/Stacked Column Chart):** Dùng để so sánh cơ cấu Nợ phải trả và Vốn chủ sở hữu theo từng năm.  
* **Ma trận (Matrix Visual):** Dùng để tái tạo lại cấu trúc Bảng CĐKT hoặc KQKD. Hỗ trợ tính năng Drill-down (khoan sâu) từ cấp độ Tổng Tài sản xuống chi tiết Tiền mặt, Hàng tồn kho.

---

#### **3.3.2 Tích hợp dữ liệu và xây dựng Dashboard**

**1\. Tích hợp và Mô hình hóa dữ liệu (Data Modeling)**

* **Kết nối dữ liệu:** Mở Power BI Desktop, chọn "Get Data" từ SQL Server và kết nối tới database MSH\_Financial\_DW đã xây dựng.  
* **Xây dựng Star Schema:** Import các bảng Dim\_Date, Dim\_Account, Dim\_Statement\_Type và Fact\_Financial\_Snapshot.  
* **Thiết lập Relationship:** Tạo các mối quan hệ 1-nhiều (1-to-many) từ các bảng Dimension tới bảng Fact. Ví dụ: Nối cột Date\_Key của Dim\_Date với Date\_Key của bảng Fact. Điều này giúp các bộ lọc thời gian hoặc khoản mục hoạt động chính xác trên toàn bộ Dashboard.

**2\. Tạo các Measure bằng ngôn ngữ DAX (Business Logic)** 

*Lưu ý quan trọng:* Đối với dữ liệu tài chính, các tỷ suất (như ROE, Biên lợi nhuận) là dữ liệu không cộng gộp (non-additive facts), tuyệt đối không được cộng dồn từ bảng Fact mà phải tính toán bằng DAX trong Power BI.

Một số công thức DAX tiêu biểu cần viết cho dự án MSH:

* *Lợi nhuận sau thuế:* LNST \= CALCULATE(SUM(Fact\_Financial\_Snapshot\[Amount\]), Dim\_Account\[Account\_Name\] \= "Lợi nhuận sau thuế")  
* *Vốn chủ sở hữu:* VCSH \= CALCULATE(SUM(Fact\_Financial\_Snapshot\[Amount\]), Dim\_Account\[Account\_Name\] \= "Tổng Vốn chủ sở hữu")  
* *Tính Tỷ suất sinh lời ròng của VCSH (ROE):* ROE\_Ratio \= DIVIDE(\[LNST\], \[VCSH\], 0\)

**3\. Thiết kế 03 Dashboard chính** 

Sau khi dữ liệu đã sẵn sàng, hệ thống sẽ được trình bày thành 3 trang Dashboard chuyên sâu:

* **Dashboard 1: Tổng quan quy mô & Cấu trúc tài chính (Financial Overview)**  
  * *Nội dung:* Thể hiện sức khỏe tài chính và quy mô vốn của MSH.  
  * *Trực quan:* Các thẻ Card hiển thị Tổng tài sản, Vốn CSH hiện tại. Một biểu đồ *Cột chồng (Stacked Column)* thể hiện tỷ trọng Nợ vay vs Vốn CSH qua 4 năm để CFO thấy rõ mức độ sử dụng đòn bẩy tài chính.  
* **Dashboard 2: Phân tích Hiệu quả sinh lời (Profitability Analysis)**  
  * *Nội dung:* Theo dõi kết quả hoạt động kinh doanh và khả năng sinh lời.  
  * *Trực quan:* Biểu đồ *Đường (Line chart)* vẽ các đường ROS, ROA, ROE song song qua 4 năm. Thêm một biểu đồ Thác nước (Waterfall chart) để bóc tách lợi nhuận, cho thấy Doanh thu đã bị trừ đi Giá vốn và các Chi phí quản lý như thế nào để ra được LNST cuối cùng.  
* **Dashboard 3: Phân tích Dòng tiền & Khả năng thanh toán (Cash Flow & Liquidity)**  
  * *Nội dung:* Cảnh báo rủi ro thâm hụt tiền và đo lường sức mạnh tạo tiền.  
  * *Trực quan:* Sử dụng biểu đồ *Cột kết hợp (Combo chart)* so sánh Dòng tiền thu vào (Inflows) và Dòng tiền chi ra (Outflows). Một Gauge Chart (Biểu đồ đồng hồ) thể hiện Hệ số thanh toán hiện hành so với ngưỡng an toàn (ví dụ: mục tiêu \> 1.0).

Việc phân rã thành các Dashboard như vậy không chỉ giải quyết triệt để sự phân tán dữ liệu của 12 file Excel ban đầu mà còn giúp ban lãnh đạo MSH chỉ cần 1 cú click chuột (tương tác với Slicer năm/quý) là thấy ngay biến động tài chính của toàn doanh nghiệp.

# C4

### **CHƯƠNG 4: ĐÁNH GIÁ VÀ PHÂN TÍCH KẾT QUẢ**

#### **4.1. Đánh giá hiệu quả của Data Warehouse**

Sau khi xây dựng thành công kho dữ liệu (Data Warehouse) trên nền tảng SQL Server bằng mô hình Star Schema, hệ thống đã giải quyết triệt để các vấn đề lưu trữ phân tán của MSH. Hiệu quả được đánh giá qua các tiêu chí:

* **Tính toàn vẹn dữ liệu (Data Integrity):** Dữ liệu từ 12 sheet Excel (Bảng CĐKT, KQKD, LCTT của 4 năm) đã được hợp nhất thành "Một phiên bản sự thật duy nhất" (Single Source of Truth). Hệ thống loại bỏ hoàn toàn sự không nhất quán về tên gọi khoản mục giữa các năm.  
* **Khả năng mở rộng (Scalability):** Thiết kế mô hình Star Schema với bảng Sự kiện Fact\_Financial\_Snapshot ở trung tâm và các bảng Chiều (Dimensions) bao quanh giúp hệ thống dễ dàng mở rộng. Khi MSH có dữ liệu báo cáo năm 2025, hệ thống chỉ cần nạp thêm dòng sự kiện mới mà không làm vỡ cấu trúc.  
* **Khả năng truy vấn (Query Performance):** Với sự hỗ trợ của các khóa thay thế (Surrogate Keys) kiểu số nguyên và các chỉ mục (indexing), tốc độ truy vấn chuỗi thời gian 4 năm để so sánh (YoY, MoM) diễn ra chỉ trong vài giây, thay vì phải dùng hàm VLOOKUP nặng nề trên Excel.  
* **Tính hỗ trợ quyết định:** Cấu trúc dữ liệu đã được tối ưu hóa cho các thao tác phân tích tài chính (Drill-down từ Tổng tài sản xuống Tiền mặt), giúp bộ phận quản trị không cần can thiệp vào dữ liệu thô mà vẫn có ngay số liệu để đánh giá.

#### **4.2. Hiệu quả của quy trình ETL**

Việc sử dụng Visual Studio (công cụ SSIS) để thiết kế luồng ETL đã chứng minh được tính ưu việt trong việc xử lý dữ liệu kế toán/tài chính:

* **Tự động hóa quy trình (Automation):** SSIS đã tự động hóa thao tác "Unpivot" – chuyển đổi cấu trúc cột ngang (các năm tài chính) trên báo cáo Excel thành cấu trúc dòng dọc chuẩn của cơ sở dữ liệu.  
* **Làm sạch và chuẩn hóa (Data Cleansing):** Luồng ETL đã xử lý triệt để các giá trị rỗng (NULL), đồng nhất mã/tên tài khoản và sử dụng component Lookup để ánh xạ chính xác các khoản mục tài chính vào Dim\_Account.  
* **Tính minh bạch và lưu vết (Auditability):** Mọi dòng dữ liệu không khớp mã tài khoản hoặc sai định dạng đều được tự động chuyển hướng (Redirect Row) ghi vào tệp nhật ký lỗi (Error\_Log). Điều này đảm bảo tính minh bạch tuyệt đối của số liệu tài chính.

#### **4.3. Phân tích kết quả báo cáo trực quan (Dashboard Power BI)**

Kết nối Data Warehouse với Power BI, dự án đã cung cấp một hệ thống Dashboard động thay thế hoàn toàn các báo cáo tĩnh, mang lại các giá trị phân tích sâu sắc:

* **Giám sát Tăng trưởng & Sinh lời:** Dashboard giúp ban lãnh đạo nhìn rõ bức tranh phục hồi và tăng trưởng của MSH. Ví dụ, theo dõi trực quan đà tăng của Doanh thu thuần lên mức 5.280 tỷ VNĐ vào năm 2024, đi kèm Lợi nhuận sau thuế đạt hơn 442 tỷ VNĐ. Các chỉ số sinh lời phi cộng gộp (ROA, ROE, ROS) được tính toán chính xác bằng hàm DAX.  
* **Cảnh báo Rủi ro Dòng tiền:** Nhờ tích hợp Báo cáo Lưu chuyển tiền tệ, Dashboard trực quan hóa sức mạnh tạo tiền. Biểu đồ đã thành công trong việc làm nổi bật (highlight) tín hiệu cảnh báo khi Dòng tiền thuần từ hoạt động kinh doanh năm 2023 của MSH bị âm (-7,6 tỷ VNĐ), hỗ trợ CFO ra quyết định điều chỉnh chính sách tín dụng/hàng tồn kho kịp thời.  
* **Phân tích Cấu trúc Tài chính:** Tính năng Drill-down cho phép người dùng bóc tách nguyên nhân biến động. Từ biểu đồ cơ cấu nguồn vốn, lãnh đạo dễ dàng theo dõi Hệ số đòn bẩy tài chính (Nợ/Vốn CSH), đánh giá mức độ rủi ro trong chính sách huy động vốn qua từng năm.  
* **Tính tương tác cao:** Người dùng có thể tùy ý sử dụng Slicer (bộ lọc) để cắt lớp dữ liệu theo Quý, Năm, hoặc theo Khoản mục, đưa ra các phân tích đối chiếu (Drill-across) một cách linh hoạt.

#### **4.4. So sánh kết quả đạt được với mục tiêu đề ra**

Dự án đã đáp ứng hoàn toàn các mục tiêu kinh doanh và kỹ thuật được thiết lập từ Chương 1\.

| Mục tiêu đề ra (KPI dự án) | Kết quả đạt được |
| ----- | ----- |
| **1\. Xây dựng kho dữ liệu tài chính tập trung** | Thiết kế và triển khai thành công mô hình Star Schema trên SQL Server, hợp nhất toàn bộ dữ liệu 3 loại báo cáo tài chính của 4 năm. |
| **2\. Tự động hóa xử lý dữ liệu thủ công** | Hoàn thiện luồng ETL bằng SSIS, tự động Unpivot, làm sạch, và map dữ liệu Excel vào Database, tiết kiệm hàng chục giờ gom file. |
| **3\. Trực quan hóa dữ liệu hỗ trợ quyết định** | Tạo hệ thống báo cáo đa chiều trên Power BI gồm 4 chuyên đề: Quy mô, Chính sách, Tiềm lực, và Tăng trưởng tài chính. |
| **4\. Giải quyết bài toán quản trị của MSH** | Cung cấp cho Ban giám đốc công cụ chẩn đoán sức khỏe doanh nghiệp theo thời gian thực (như phát hiện thâm hụt dòng tiền, đo lường ROE chính xác), xóa bỏ tình trạng "ốc đảo dữ liệu". |

**Kết luận chương:** Các kết quả thu được khẳng định dự án đã ứng dụng hiệu quả các công nghệ Data Engineering (SQL Server, SSIS) và Business Intelligence (Power BI) vào lĩnh vực Tài chính doanh nghiệp. Cấu trúc dữ liệu đã được tổ chức bài bản, có khả năng mở rộng cao và trực tiếp hỗ trợ giải quyết các câu hỏi quản trị chiến lược của công ty MSH.

# Cải tiến

# SSIS sang Python

**3.2 Thực hiện quy trình ETL bằng Python trong VS Code**  
**3.2.1. Khái quát quy trình ETL với Python**   
Thay vì dùng các component kéo-thả của SSIS, bạn sẽ viết các hàm Python (Python functions) sử dụng thư viện **Pandas** (thư viện mạnh mẽ nhất để thao tác dữ liệu dạng bảng). VS Code sẽ là trình soạn thảo mã (IDE) gọn nhẹ để bạn viết, chạy và debug các script này.  
**3.2.2. Kết nối và trích xuất dữ liệu (Extract)**

* **Công cụ:** Thư viện pandas.  
* **Thực hiện:** Bạn sử dụng các hàm như pd.read\_excel() hoặc pd.read\_csv() để đọc 12 sheet báo cáo tài chính của MSH từ các file Excel vào bộ nhớ dưới dạng các DataFrames (các bảng dữ liệu 2 chiều tương tự như bảng tính).  
* *Ví dụ code:*

**3.2.3. Các bước xử lý dữ liệu: Làm sạch và chuẩn hóa (Transform)**   
Đây là nơi Python và pandas thực sự tỏa sáng nhờ sự linh hoạt tuyệt đối.

* **Unpivot (Melt):** Để chuyển cột các năm thành các dòng (chuyển từ cấu trúc ngang sang dọc), bạn dùng hàm pd.melt().  
* **Làm sạch dữ liệu:** Bạn có thể dùng hàm df.dropna() để xóa các dòng trống, hoặc df.fillna() để thay thế các giá trị bị khuyết (NULL/NaN).  
* **Chuẩn hóa kiểu dữ liệu:** Sử dụng pd.to\_datetime() để ép kiểu cột ngày tháng, hoặc chuyển tên cột sang chữ in hoa/in thường đồng nhất bằng list comprehension.  
* **Thay thế khóa ngoại (Lookup / Surrogate Key):** Thay vì dùng component *Lookup* của SSIS, bạn sẽ load bảng Dim\_Account từ database lên thành một DataFrame, sau đó dùng hàm df.merge() (hoặc df.join()) để nối (map) ID tương ứng vào dữ liệu tài chính.

**3.2.4. Nạp dữ liệu vào Data Warehouse (Load)**

* **Công cụ:** Thư viện kết nối CSDL như pyodbc hoặc SQLAlchemy.  
* **Thực hiện:** Sau khi DataFrame đã được làm sạch và chuẩn hóa, bạn kết nối Python với SQL Server. Thư viện pandas cung cấp sẵn hàm df.to\_sql() giúp bạn đẩy (insert) hàng loạt dữ liệu trực tiếp vào các bảng Fact và Dim trên SQL Server một cách dễ dàng và nhanh chóng.

\--------------------------------------------------------------------------------

**Mở rộng dự án: Tự động hóa Pipeline (Orchestration)**  
Nếu dùng SSIS, bạn sẽ dùng SQL Server Agent để lên lịch chạy tự động. Khi chuyển sang viết bằng Python, bạn có thể thiết lập **Apache Airflow** – nền tảng điều phối dữ liệu phổ biến nhất hiện nay.  
Trong Airflow, bạn sẽ định nghĩa một Đồ thị (DAG) bằng code Python, quy định thứ tự chạy: *Task 1 (Extract Excel) \-\> Task 2 (Transform bằng Pandas) \-\> Task 3 (Load vào SQL Server)*. Airflow sẽ tự động chạy pipeline của bạn định kỳ (ví dụ: mỗi tháng 1 lần), kiểm soát lỗi, chạy lại khi thất bại và gửi thông báo cho bạn.

# AI Agent

### **1\. Bản chất của AI Agent trong tháp phân tích dữ liệu**

Hiện tại, hệ thống DW/BI bằng SQL Server và Power BI của bạn đang thực hiện rất tốt 2 cấp độ đầu tiên: **Phân tích mô tả** (Chuyện gì đã xảy ra?) và **Phân tích chẩn đoán** (Tại sao lại xảy ra?).

Việc tích hợp AI Agent sẽ đưa hệ thống vươn tới 2 đỉnh cao nhất của phân tích dữ liệu:

* **Phân tích dự đoán (Predictive Analytics):** AI sử dụng các mô hình học máy (Machine Learning \- ML) để học quy luật từ dữ liệu 4 năm của MSH, từ đó dự báo xu hướng tương lai (ví dụ: dự báo dòng tiền tháng tới).  
* **Phân tích đề xuất (Prescriptive Analytics):** Trả lời câu hỏi *"Chúng ta nên làm gì?"*. AI Agent sẽ mô phỏng các kịch bản và đưa ra các gợi ý hành động cụ thể cho Giám đốc tài chính (CFO) để tối ưu hóa kết quả kinh doanh.

Theo "Tháp nhu cầu Khoa học Dữ liệu" (Data Science Hierarchy of Needs), AI và Machine Learning nằm ở đỉnh tháp, và chúng chỉ có thể hoạt động chính xác khi bạn đã xây dựng thành công nền tảng luồng dữ liệu, làm sạch và lưu trữ (Data Warehouse) vững chắc ở các tầng dưới.

### **2\. Lộ trình triển khai AI Agent cho dự án tài chính MSH**

Để hệ thống AI Agent có thể "học" và trợ giúp ra quyết định, bạn cần thiết kế một **Vòng lặp phân tích khép kín (Closed Loop Analytic)** thông qua các bước sau:

**Bước 1: Huấn luyện AI từ dữ liệu lịch sử trong Data Warehouse**

* Dữ liệu tài chính đã được chuẩn hóa trong các bảng Fact và Dimension là nguồn thức ăn hoàn hảo cho AI.  
* Bạn có thể trích xuất các tập dữ liệu quan sát này giao cho đội ngũ Data Science (hoặc tự sử dụng các mô hình AutoML) để chạy các thuật toán như Cây quyết định (Decision Trees) hoặc Mạng nơ-ron (Neural Networks).  
* **Cách AI học:** AI sẽ đọc các chuỗi dữ liệu lịch sử (Time series) về doanh thu, chi phí, tỷ lệ nợ, đối chiếu với các chỉ số vĩ mô để tìm ra **các mô hình tiềm ẩn và nhận diện sự bất thường (anomalies)** mà mắt người phân tích khó thấy được.

**Bước 2: Chuyển đổi từ "Nhìn báo cáo" sang "Tự động hóa hành động"**

* Các chuyên gia dữ liệu hiện đại đặt câu hỏi: *"Tại sao phải nhìn vào một báo cáo để quyết định hành động, trong khi bạn có thể tự động hóa luôn hành động đó?"*.  
* Thay vì đợi CFO mở Power BI lên xem, AI Agent sẽ giám sát dữ liệu chạy ngầm (backend). Nếu AI phát hiện tỷ lệ rủi ro (ví dụ: Hệ số thanh toán nhanh sụt giảm xuống dưới mức an toàn), nó sẽ lập tức phát cảnh báo gửi thẳng vào email hoặc ứng dụng nội bộ của ban lãnh đạo.

**Bước 3: Sử dụng kỹ thuật Reverse ETL (ETL ngược) để trả kết quả về hệ thống**

* Đây là một xu hướng rất mạnh hiện nay. Sau khi AI Agent chấm điểm rủi ro hoặc dự báo luồng tiền, dữ liệu này không chỉ nằm trong Data Warehouse mà sẽ dùng kỹ thuật **Reverse ETL** để đẩy ngược về các hệ thống vận hành (như hệ thống ERP, CRM, phần mềm kế toán).  
* Điều này giúp tích hợp trực tiếp các chỉ đạo của AI Agent vào ngay quy trình làm việc hàng ngày của nhân viên, tạo ra sự giảm thiểu ma sát lớn nhất cho người dùng cuối.

### **3\. Kịch bản ứng dụng (Use Cases) viết vào định hướng dự án**

Để nhà tuyển dụng thấy bạn hiểu sâu về bài toán tài chính, hãy đưa ra các ví dụ cụ thể về những gì AI Agent này sẽ làm cho công ty MSH:

* **Tự động cảnh báo thâm hụt dòng tiền (Cashflow Anomaly Detection):** Dựa trên lịch sử thanh toán của khách hàng và chu kỳ trả nợ nhà cung cấp, AI Agent liên tục đối chiếu thực tế với kế hoạch. Nếu AI tính toán xác suất 80% tháng tới dòng tiền thuần từ HĐKD sẽ bị âm, nó sẽ tự động gửi cảnh báo ("Alert") kèm đề xuất ("Nên hoãn thanh toán khoản nợ X hoặc đẩy mạnh thu hồi công nợ nhóm khách hàng Y").  
* **Mô phỏng kịch bản (What-if) và Stress Test:** AI Agent có thể học cách các chỉ số tài chính tương tác với nhau (Mô hình DuPont). CFO có thể hỏi (thông qua chatbot ngôn ngữ tự nhiên): *"Nếu chi phí lãi vay tăng 2% trong quý tới, ROE sẽ giảm bao nhiêu?"*. AI sẽ tính toán tức thời và đưa ra kết quả.  
* **Tiến tới Live Data Stack (Ngăn xếp dữ liệu trực tiếp):** Tầm nhìn dài hạn là kết hợp AI vào luồng dữ liệu theo thời gian thực (Streaming Data). Các ứng dụng và AI sẽ được hợp nhất: AI tiếp nhận dữ liệu thời gian thực, ra quyết định/dự báo trong vài mili-giây, tạo ra một chu trình ứng dụng ngày càng thông minh hơn và mang lại giá trị kinh doanh liên tục.

**Gợi ý cách viết vào CV/Báo cáo:**

*"**Hướng phát triển tương lai:** Mở rộng hệ thống thành Vòng lặp phân tích khép kín (Closed-loop Analytics) bằng cách tích hợp AI/Machine Learning. Triển khai mô hình Predictive & Prescriptive Analytics nhằm dự báo sức khỏe dòng tiền, phát hiện bất thường (anomalies) trong chi phí, và ứng dụng công nghệ Reverse ETL để đẩy các đề xuất ra quyết định tự động từ AI Agent trực tiếp đến hệ thống quản trị của Ban Giám đốc."*

