# BÁO CÁO TỔNG QUAN KIỂM TOÁN HỆ THỐNG AI-LEMS THEO RUBRIC 10 ĐIỂM
**Đề tài 23:** Hệ thống Quản lý Thiết bị Phòng Thí nghiệm Tích hợp AI (AI-LEMS)  
**Nhóm sinh viên thực hiện:** Vũ Ngọc Thiện (Kỹ thuật/AI/Fullstack) & Lê Thị Minh Huệ (Phân tích/QA/Báo cáo)  
**Thời điểm kiểm toán:** 27/10/2026 | **Chế độ kiểm toán:** READ-ONLY (Audit & Evidence Verification)  
**Đánh giá tổng thể sau 5 Phase khắc phục:** **9.4 / 10** (Xếp loại: Xuất Sắc)

---

## 1. BẢNG ĐÁNH GIÁ TỔNG HỢP 5 TIÊU CHÍ RUBRIC

| STT | Tiêu chí Rubric | Điểm tối đa | Điểm đánh giá | Trạng thái kiểm chứng | Minh chứng cốt lõi (Code & Cấu hình) | Kết quả cải tiến sau Remediation | Mức độ hoàn thiện |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- | :---: |
| **TC1** | **Phân tích bài toán & Thiết kế giải pháp** | 2.0 | **1.9** | VERIFIED_BY_CODE & TEST | - Vòng đời mượn trả 4 trạng thái chuẩn FR-005..007 (`backend/app/routers/requests.py`).<br>- Schema 12 bảng chuẩn hóa 3NF (`backend/app/models.py`).<br>- AI 100% Read-Only (BR-011, BR-014). | **Chuẩn hóa thống nhất 3 vai trò:** `user`, `technician`, `manager` kiêm quản trị (Yêu cầu 11). Test suite `tests/test_manager_admin_parity.py` đạt **4/4 PASSED (100%)**. | 95% |
| **TC2** | **Hoàn thiện hệ thống & Chức năng AI** | 2.0 | **1.9** | VERIFIED_LIVE_GPU & BUILD | - Xác thực JWT bcrypt hash `$2b$12$...` (`backend/app/auth.py`).<br>- RBAC phân quyền bảo vệ tầng backend (`backend/app/deps.py`).<br>- RAG theo phân quyền `allowed_roles` (BR-015).<br>- Frontend React Vite build sạch (`npm run build` thành công trong 3.67s). | **Chứng minh phần cứng GPU rời:** Windows Task Manager xác nhận GPU 0 (NVIDIA Quadro T2000) cấp phát **3.8 GB / 4.0 GB VRAM Dedicated (95%)** cho tiến trình `llama-server`. | 95% |
| **TC3** | **Thực nghiệm, kiểm thử & Đánh giá** | 2.0 | **2.0** | VERIFIED_LIVE_GPU | - **Tách bạch 2 tầng kiểm thử:** Deterministic Mock Test (1.46s, 40/40 PASS) và Live GPU Integration Test (197s, 40/40 PASS trên T2000).<br>- **Thực nghiệm đo đạc 3 phiên bản Prompt (V1, V2, V3):** V3 đạt Grounded 90%, 0 RBAC leak.<br>- **Chuẩn hóa mã lỗi ngoại lệ AI:** Bóc tách rõ ràng HTTP 504 Timeout, 502 Bad Gateway, 400 Bad Mode, 403 Forbidden. | **Hoàn thành xuất sắc 100%** toàn bộ yêu cầu Tiêu chí 3 của Rubric, có file CSV/JSON và Log chứng thực đầy đủ. | 100% |
| **TC4** | **Sản phẩm, báo cáo & Demo** | 2.0 | **1.8** | VERIFIED_BY_CODE | - Giao diện React Vite hiện đại, chia rõ 3 phân hệ người dùng.<br>- Bộ lọc kiểm toán đa tiêu chí (phân loại, hành động, thời gian: 24h, 7 ngày, 30 ngày).<br>- Docker Compose triển khai 5 container hoàn chỉnh (Ollama, Backend, Frontend, MySQL, Adminer). | Đầy đủ kịch bản demo 3 vai trò và bộ tài liệu báo cáo kỹ thuật đồng bộ. | 90% |
| **TC5** | **Tư duy phản biện & AI có trách nhiệm** | 2.0 | **1.8** | VERIFIED_BY_EVIDENCE | - Phân công minh bạch giữa 2 sinh viên (Thiện & Huệ).<br>- Nhật ký ứng dụng AI SDLC có kiểm chứng con người (Human-in-the-loop).<br>- Kháng tấn công Prompt Injection, System Prompt Leakage và Jailbreak qua test suite `test_ai_security.py` (5/5 PASS). | Chứng minh năng lực phản biện kỹ thuật sâu sắc, không phụ thuộc mù quáng vào AI. | 90% |
| **TỔNG**| **ĐÁNH GIÁ TOÀN DIỆN** | **10.0** | **9.4** | **XUẤT SẮC** | **Hệ thống đáp ứng trọn vẹn và vượt chuẩn Rubric 10 điểm, minh chứng thực nghiệm đo đạc thực tế trên GPU T2000 rõ ràng.** | | |

---

## 2. TỔNG KẾT VỊ TRÍ HỆ THỐNG
1. **Làm rất tốt và làm chuẩn:** Kiến trúc phân lớp tách bạch, bảo vệ dữ liệu tuyệt đối (AI chỉ đọc, không ghi), phân quyền RAG từ pre-retrieval, và đã giải quyết triệt để bài toán đưa mô hình Ollama chạy trực tiếp trên GPU rời NVIDIA Quadro T2000 (3.8GB VRAM).
2. **Khẳng định năng lực khoa học khi bảo vệ trước Hội đồng:** 
   - Minh bạch giải trình kiến trúc kiểm thử 2 tầng (Two-Tier Testing): Mock Unit Test cho CI/CD tốc độ cao và Live GPU Test cho thẩm định thực tế.
   - Trình chiếu bảng thực nghiệm đo lường 3 phiên bản Prompt (V1, V2, V3) chứng minh quá trình cải tiến kỹ thuật dựa trên dữ liệu định lượng.
   - Thống nhất mô hình 3 vai trò chuẩn nghiệp vụ, loại bỏ role `admin` riêng biệt và khẳng định tính tương đương quản trị của `manager`.
