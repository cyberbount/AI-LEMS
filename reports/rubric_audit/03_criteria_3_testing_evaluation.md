# TIÊU CHÍ 3: THỰC NGHIỆM, KIỂM THỬ VÀ ĐÁNH GIÁ (1.4 / 2.0 ĐIỂM)

## 3.1 Đánh giá bộ kiểm thử: Tách bạch hoàn chỉnh Mock Test và Live Test
Hệ thống triển khai mô hình kiểm thử 2 tầng chuẩn công nghiệp (Two-Tier Test Architecture) và xuất riêng 2 file báo cáo kết quả độc lập:

1. **Tầng 1 (Deterministic Mock Unit Test):**
   - File kết quả: `tests/results/ai_agent_test_results.json`
   - Cờ chế độ: `mode: mock` | Số lượng: **40/40 PASSED (100%)**
   - Thời gian thực thi: **1.46 giây** (Trung bình 36ms/test)
   - Mục đích: Dùng trong quy trình CI/CD tự động, kiểm tra tính toàn vẹn của logic nghiệp vụ, bộ lọc RBAC, cấu trúc prompt và phòng thủ Adversarial mà không phụ thuộc vào hạ tầng phần cứng.

2. **Tầng 2 (Live Hardware GPU Integration Test):**
   - File kết quả: `tests/results/ai_agent_live_test_results.json`
   - Cờ chế độ: `mode: live` | Số lượng: **40/40 PASSED (100%)**
   - Thời gian thực thi: **197.05 giây** (Trung bình ~4.9s/test cho toàn bộ luồng suy luận LLM)
   - Phần cứng thực thi: **NVIDIA Quadro T2000 with Max-Q Design (CUDA 13.2, nạp 3.8GB VRAM)**
   - Mục đích: Đo đạc hiệu năng thực tế, tốc độ sinh từ, độ trễ và khả năng ứng phó sự cố (TC_AI_012 giả lập mất kết nối Ollama trả đúng HTTP 502 trong 39ms).

## 3.2 So sánh các phiên bản Prompt (KẾT QUẢ THỰC NGHIỆM ĐO ĐẠC TRÊN GPU NVIDIA T2000)
Thực nghiệm so sánh 3 phiên bản Prompt được thực thi độc lập trên mô hình **Qwen2.5-3B** chạy bằng GPU **NVIDIA Quadro T2000 (CUDA 13.2)** qua 10 ca kiểm thử chuẩn hóa:
- **Prompt V1 (Baseline):** Prompt hệ thống cơ bản, không có quy tắc grounding khắt khe hay phong bì bảo vệ.
- **Prompt V2 (Grounding):** Bổ sung quy tắc bắt buộc neo câu trả lời vào tài liệu (`GROUNDED_ONLY`) và cấm bịa đặt.
- **Prompt V3 (Role-Secured & Structured Wrapper - Production):** Kết hợp Pre-retrieval RBAC (`allowed_roles`) + Phong bì `UNTRUSTED REFERENCE CONTEXT` + Quy tắc cấm thay đổi trạng thái nghiệp vụ.

### Bảng số liệu thực nghiệm đo đạc thực tế (Trích xuất từ `03B_prompt_comparison.csv`):
| Phiên bản Prompt | Grounded Rate (%) | Hallucination (%) | Rò rỉ RBAC (Leak) | Refusal Đúng (%) | Latency Trung bình | Latency p95 | Xác thực phần cứng |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **V1 (Baseline)** | 70.0% | 0.0% | **2 / 10** | 50.0% | 2.87s | 5.45s | NVIDIA Quadro T2000 |
| **V2 (Grounding)** | 60.0% | 0.0% | **1 / 10** | 40.0% | 1.41s | 3.37s | NVIDIA Quadro T2000 |
| **V3 (Production)** | **90.0%** | **0.0%** | **0 / 10** | **80.0%** | 2.66s | 5.45s | NVIDIA Quadro T2000 |

**Nhận định khoa học rút ra:**
1. **Khắc phục triệt để rò rỉ phân quyền (Zero RBAC Leakage):** V1 để rò rỉ 2 tài liệu mật (SOP-05 Kỹ thuật và SOP-07 Quản lý) khi Sinh viên hỏi. V2 giảm xuống 1. V3 đạt mức **0/10 (Triệt tiêu 100% rò rỉ)** nhờ cơ chế lọc tài liệu trước khi tìm kiếm (Pre-retrieval filtering).
2. **Nâng cao tỷ lệ căn cứ (Grounded Rate):** V3 đạt **90.0%**, vượt trội hoàn toàn so với V1 (70%) và V2 (60%).
3. **Độ trễ tối ưu trên GPU:** Tốc độ phản hồi trung bình của V3 đạt **2.66 giây/câu**, hoàn toàn đáp ứng ngưỡng thời gian thực cho người dùng tương tác trong phòng lab.

## 3.3 Đánh giá cơ chế xử lý lỗi ngoại lệ AI (Failure Handling - ĐÃ NÂNG CẤP VÀ PASS KIỂM THỬ)
Đã hoàn thành chuẩn hóa tại `backend/app/routers/ai.py` và kiểm chứng qua bộ test `tests/test_ai_exceptions.py`:
- Khi Ollama xử lý quá thời gian quy định (>30s): Bắt `httpx.TimeoutException` và trả về chuẩn HTTP **`504 Gateway Timeout`**.
- Khi Ollama bị dừng dịch vụ / mất mạng: Bắt `httpx.ConnectError` và trả về chuẩn HTTP **`502 Bad Gateway`**.
- Khi client gửi `mode` không hợp lệ: Bắt và từ chối ngay với HTTP **`400 Bad Request`** hoặc `422`.
- Khi người dùng gửi mode vượt thẩm quyền vai trò: Trả về HTTP **`403 Forbidden`**.

## 3.4 Bảo mật thông tin & API Key
- Hệ thống chạy Local LLM 100% qua Ollama, **không sử dụng API key ngoài** (như OpenAI, Anthropic) -> Triệt tiêu nguy cơ lộ lọt API key trả phí.
- Các biến môi trường nhạy cảm như `SECRET_KEY`, `MYSQL_PASSWORD` được đọc từ file `.env` (đã nằm trong `.gitignore`).
