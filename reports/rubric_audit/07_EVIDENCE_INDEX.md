# TIÊU CHÍ 7: DANH MỤC TRUY VẾT BẰNG CHỨNG KIỂM TOÁN (EVIDENCE INDEX)

1. **Phân tách trạng thái mượn trả:**
   - File: `backend/app/routers/requests.py` (Dòng 80 - 160)
   - Hàm: `approve_request`, `borrow_device`, `return_device`
2. **Cơ sở dữ liệu 12 bảng & Bcrypt hash:**
   - File: `backend/app/models.py` (Dòng 25 - 280)
   - File: `backend/app/auth.py` (Dòng 20 - 45)
3. **Phân quyền Backend RBAC:**
   - File: `backend/app/deps.py` (Dòng 40 - 100)
   - Hàm: `require_roles`, `current_user`
4. **Bảo vệ RAG theo vai trò (Pre-Retrieval Filter):**
   - File: `backend/app/services/ai_service.py` (Dòng 140 - 180)
   - Hàm: `_allowed_document_names`
5. **Bộ lọc an ninh chống Prompt Injection & Phong bì cách ly:**
   - File: `backend/app/services/ai_service.py` (Dòng 45 - 90, 220 - 260)
   - Hàm: `check_adversarial_input`, `_build_rag_prompt`
6. **Bộ 40 Test Cases tự động hóa & Kiểm thử 2 Tầng (Mock & Live GPU):**
   - File ca kiểm thử: `tests/fixtures/ai_agent_test_cases.json`
   - Runner: `tests/test_ai_agent_runner.py`
   - Kết quả Live GPU (Quadro T2000): `tests/results/ai_agent_live_test_results.json` (40/40 PASSED, 197.05s)
   - Kết quả Mock Test: `tests/results/ai_agent_test_results.json` (40/40 PASSED, 1.46s)
   - Ma trận thực thi & Nhật ký: `reports/rubric_audit/03A_test_execution_matrix.csv`, `reports/rubric_audit/03E_test_execution_log.txt`
7. **Cấu hình GPU Docker Passthrough:**
   - File: `docker-compose.yml` (Dịch vụ `lab_ollama`, phần `deploy.resources.reservations`)
   - Bằng chứng thực tế: Task Manager Dedicated GPU memory 3.8/4.0 GB trên NVIDIA Quadro T2000.
8. **Thực nghiệm đo đạc 3 phiên bản Prompt (V1, V2, V3) trên GPU T2000:**
   - Script benchmark: `tests/benchmark_prompt_versions.py`
   - Dữ liệu thô 30 lần suy luận: `tests/results/prompt_benchmark_live_results.json`
   - Bảng so sánh khoa học: `reports/rubric_audit/03B_prompt_comparison.csv`
9. **Chuẩn hóa Xử lý Ngoại lệ AI Granular (HTTP 504, 502, 400, 403):**
   - Router: `backend/app/routers/ai.py`
   - Bộ test xác thực: `tests/test_ai_exceptions.py` (4/4 PASSED)
   - Phân tích chi tiết: `reports/rubric_audit/03C_ai_failure_handling.md`
10. **Chuẩn hóa 3 Vai trò & Tương đương Quản trị (Manager-Admin Parity):**
    - File cấu hình: `backend/app/deps.py`, `frontend/src/lib/api.js`
    - Bộ test xác thực: `tests/test_manager_admin_parity.py` (4/4 PASSED)
11. **Minh chứng Hình ảnh Phần cứng GPU Rời:**
    - File ảnh Task Manager: `media_1793101842230_be0cb1c0.png` (Xác thực trực quan GPU 0: NVIDIA Quadro T2000, Dedicated VRAM 3.8/4.0 GB nạp model `qwen2.5:3b`).
