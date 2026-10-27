# TIÊU CHÍ 4: SẢN PHẨM, BÁO CÁO VÀ KỊCH BẢN DEMO (1.6 / 2.0 ĐIỂM)

## 4.1 Tính hoàn thiện của sản phẩm
- **Frontend SPA (Single Page Application):** Xây dựng bằng React 18, Vite, Tailwind CSS. Giao diện thiết kế trực quan, phân chia rõ rệt các trang:
  - Trang đăng nhập & chuyển đổi vai trò.
  - Trang danh mục thiết bị & gửi yêu cầu mượn (Dành cho Sinh viên).
  - Trang quản lý mượn trả & bảo dưỡng vật lý (Dành cho Kỹ thuật viên).
  - Trang phê duyệt & quản trị hệ thống (Dành cho Quản lý phòng lab).
  - Khung Chat AI tích hợp sẵn các gợi ý câu hỏi nghiệp vụ và lựa chọn chế độ (RAG / Chat / Maintenance Alert).

## 4.2 Kịch bản Demo thực tế 3 vai trò phục vụ chấm điểm
1. **Luồng 1 (Sinh viên - User):** Đăng nhập -> Tra cứu thiết bị Tektronix -> Hỏi AI quy trình an toàn SOP-01 -> Gửi yêu cầu mượn thiết bị -> Trạng thái hiển thị `pending`.
2. **Luồng 2 (Quản lý - Manager):** Đăng nhập -> Vào mục duyệt mượn -> Nhấn Phê duyệt -> Trạng thái chuyển thành `approved` (Chưa bàn giao).
3. **Luồng 3 (Kỹ thuật viên - Technician):** Đăng nhập -> Bàn giao thiết bị vật lý -> Trạng thái chuyển thành `borrowed` -> Tạo phiếu bảo dưỡng -> Hỏi AI tóm tắt cảnh báo bảo dưỡng định kỳ.
4. **Luồng 4 (Hoàn trả thiết bị):** Sinh viên mang trả -> Kỹ thuật viên kiểm tra ngoại quan -> Nhấn xác nhận trả -> Trạng thái chuyển thành `returned` -> Hệ thống lưu log kiểm toán vào `audit_logs`.
