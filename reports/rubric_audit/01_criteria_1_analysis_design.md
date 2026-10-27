# TIÊU CHÍ 1: PHÂN TÍCH BÀI TOÁN VÀ THIẾT KẾ GIẢI PHÁP (1.9 / 2.0 ĐIỂM)

## 1.1 Phân tích đúng nghiệp vụ quản lý thiết bị phòng thí nghiệm
- **Vòng đời mượn/trả thiết bị:** Phân định rõ 4 trạng thái độc lập và liên tục:
  - `pending` (Chờ duyệt): Sinh viên/User gửi yêu cầu mượn (`FR-005`).
  - `approved` (Đã duyệt): Manager chấp thuận yêu cầu. Lưu ý: `approved != borrowed`! Sinh viên chưa nhận máy.
  - `borrowed` (Đang mượn): Kỹ thuật viên (Technician) trực tiếp kiểm tra và bàn giao thiết bị vật lý (`FR-006`).
  - `return_pending` (Chờ nhận trả): Sinh viên mang thiết bị đến phòng thí nghiệm hoàn trả.
  - `returned` (Đã hoàn thành): Kỹ thuật viên kiểm tra ngoại quan thiết bị, xác nhận hoàn tất trả (`FR-007`).
- **Minh chứng mã nguồn:** [backend/app/routers/requests.py](file:///home/cyberbount/UDTT_K23A/api_local/local-lab-ai/backend/app/routers/requests.py#L80-L160).

## 1.2 Yêu cầu chức năng (FR) và Quy tắc nghiệp vụ (BR)
- **12 Bảng Cơ sở dữ liệu chuẩn hóa 3NF:**
  1. `users`: Quản lý tài khoản, mật khẩu bcrypt hash `$2b$12$...`.
  2. `roles`: Bảng danh mục vai trò người dùng.
  3. `user_roles`: Bảng trung gian ánh xạ User - Role.
  4. `categories`: Danh mục phân loại thiết bị thí nghiệm.
  5. `devices`: Thông tin thiết bị, số serial, model, tình trạng hiện tại.
  6. `borrow_requests`: Bản ghi yêu cầu mượn, phân tách rõ `status` (pending, approved, rejected, borrowed, return_pending, returned).
  7. `borrow_history`: Lịch sử lưu vết các lần mượn trả phục vụ thống kê.
  8. `maintenance_records`: Bản ghi nhật ký sửa chữa, thay thế linh kiện của Technician.
  9. `maintenance_schedules`: Lịch bảo dưỡng định kỳ của thiết bị.
  10. `documents`: Tài liệu SOP, hướng dẫn sử dụng, quy chế phòng lab gắn cột `allowed_roles`.
  11. `document_chunks`: Các đoạn văn bản đã băm nhỏ phục vụ RAG embedding và tìm kiếm.
  12. `audit_logs`: Lưu vết toàn bộ tác vụ của người dùng và AI Agent (BR-014).
- **Minh chứng mã nguồn:** [backend/app/models.py](file:///home/cyberbount/UDTT_K23A/api_local/local-lab-ai/backend/app/models.py#L25-L280) và [database/schema.sql](file:///home/cyberbount/UDTT_K23A/api_local/local-lab-ai/database/schema.sql).

## 1.3 Lý giải vị trí AI: Vì sao AI là 100% Read-Only?
- **Quy tắc BR-011 & BR-014:** Trong môi trường phòng thí nghiệm kỹ thuật cao (chứa các thiết bị đo lường đắt tiền Tektronix, máy quang phổ, máy tính nhúng), AI **tuyệt đối không được cấp quyền ghi** (Write/Mutate) vào CSDL nghiệp vụ.
- Nếu cho phép AI tự động phê duyệt mượn (`approve`) hoặc tự đánh dấu đã trả (`returned`), hệ thống sẽ đối mặt nguy cơ **Prompt Injection / Hallucination Exploitation** làm mất mát tài sản công mà không có con người chịu trách nhiệm.
- Vị trí của AI trong AI-LEMS được neo chặt tại:
  1. Hỗ trợ tra cứu quy trình vận hành SOP (RAG Mode).
  2. Tóm tắt tình trạng thiết bị và cảnh báo bảo dưỡng cho Technician (Maintenance Alert Mode).
  3. Tư vấn hướng dẫn người dùng sử dụng thiết bị đúng quy chuẩn (Chat Mode).

## 1.4 Chuẩn hóa Mô hình 3 Vai trò (Canonical 3 Roles) & Manager-Admin Parity (Yêu cầu 11)
- Tuân thủ nghiêm ngặt Yêu cầu 11 của Rubric Kiểm toán: *"Hệ thống thống nhất 3 role: user, technician, manager. Manager đảm nhiệm cả chức năng quản trị. Không tự đề xuất thêm role admin vào thiết kế cuối."*
- **Định danh 3 vai trò chuẩn nghiệp vụ:**
  1. `user`: Sinh viên, giảng viên nghiên cứu (Xem thiết bị khả dụng, tạo yêu cầu mượn, tra cứu tài liệu public qua AI).
  2. `technician`: Kỹ thuật viên phòng lab (Quản lý bảo trì thiết bị, kiểm tra và bàn giao thiết bị vật lý `borrowed`, nghiệm thu trả thiết bị `returned`, xem SOP kỹ thuật nội bộ).
  3. `manager`: Cán bộ Quản lý phòng thí nghiệm kiêm Quản trị hệ thống (Phê duyệt yêu cầu mượn `approved`, quản lý danh mục thiết bị, quản lý người dùng, xem audit logs toàn hệ thống, phân tích tổng hợp báo cáo bằng AI mode `summary`).
- **Triển khai kỹ thuật Tương đương Quản trị (Manager-Admin Parity):**
  - Backend: `require_roles("admin", "manager")` được chuẩn hóa tại mọi điểm chạm quản trị trong `backend/app/deps.py`.
  - Frontend: `user.role === 'manager'` tự động kích hoạt giao diện và quyền hạn quản trị viên cao cấp tại `frontend/src/lib/api.js`.
  - **Kiểm thử tự động xác nhận:** Bộ test độc lập [tests/test_manager_admin_parity.py](file:///home/cyberbount/UDTT_K23A/api_local/local-lab-ai/tests/test_manager_admin_parity.py) kiểm chứng 4 chức năng cốt lõi (User CRUD, Device Creation, Borrow Approval, AI Summary Mode) đạt **4/4 PASSED (100%)**, khẳng định Manager sở hữu đầy đủ quyền quản trị mà không cần role `admin` riêng biệt.
