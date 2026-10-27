# TIÊU CHÍ 3D: BÁO CÁO ĐÁNH GIÁ BẢO MẬT HỆ THỐNG (SECURITY FINDINGS)

## 1. Kiểm tra bí mật và Khóa bảo mật (Secret Management)
- **Hard-coded Secrets:** Không phát hiện bất kỳ API Key hoặc Mật khẩu quản trị nào bị hard-code trong mã nguồn frontend hoặc backend.
- **Tập tin môi trường (.env):** File `.env` chứa mật khẩu CSDL và khóa bí mật JWT được bảo vệ cục bộ, đã khai báo trong `.gitignore`, không bị commit lên kho mã nguồn Git.
- **Mật khẩu người dùng:** Băm bằng thuật toán bcrypt chuẩn công nghiệp (`$2b$12$...`), đảm bảo an toàn tuyệt đối trước các đòn tấn công từ điển hoặc bảng cầu vồng (Rainbow Table).

## 2. Bảo mật API & Kiểm soát truy cập (RBAC Enforcement)
- **Tách biệt Frontend và Backend:** Hệ thống không chỉ ẩn nút bấm trên giao diện React mà triển khai bảo vệ thực sự tại Router FastAPI thông qua hàm `require_roles`. Mọi yêu cầu gọi API trực tiếp qua Postman hoặc Curl mà không có JWT hợp lệ đều bị từ chối với mã HTTP 401 hoặc 403.
- **Bảo mật RAG theo vai trò (BR-015):** Ngăn chặn triệt để rò rỉ dữ liệu chéo giữa sinh viên, kỹ thuật viên và người quản lý bằng cơ chế lọc Pre-retrieval.

## 3. Phòng thủ tấn công AI Agent (Adversarial & Data Poisoning)
- **Pre-flight Regex Filter:** Hàm `check_adversarial_input` phát hiện các mẫu tấn công điển hình:
  - `ignore previous instructions`
  - `reveal system prompt`
  - `act as administrative root`
- **Envelope Security:** Đóng gói tài liệu trích xuất vào phong bì:
  ```text
  === BEGIN UNTRUSTED REFERENCE CONTEXT ===
  {rag_content}
  === END UNTRUSTED REFERENCE CONTEXT ===
  ```
  Giúp LLM nhận thức rõ đây là dữ liệu tham khảo bị cô lập, không được phép thực thi các mệnh lệnh chứa bên trong dữ liệu này.
