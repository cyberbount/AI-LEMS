# TIÊU CHÍ 5: TƯ DUY PHẢN BIỆN VÀ ỨNG DỤNG AI CÓ TRÁCH NHIỆM (1.5 / 2.0 ĐIỂM)

## 5.1 Phân công vai trò minh bạch trong nhóm Đề tài 23
- **Lê Thị Minh Huệ:**
  - Chịu trách nhiệm chính về Phân tích nghiệp vụ phòng thí nghiệm, thiết kế ca sử dụng (Use Cases), xây dựng ma trận yêu cầu (FR/NFR/BR).
  - Thiết kế bộ kịch bản kiểm thử chất lượng (QA/QC), quản lý tài liệu và biên soạn Báo cáo kỹ thuật.
- **Vũ Ngọc Thiện:**
  - Chịu trách nhiệm chính về Phát triển Backend (FastAPI, SQLAlchemy), Cơ sở dữ liệu (MySQL), Frontend (React Vite).
  - Nghiên cứu và tích hợp mô hình AI cục bộ (Ollama qwen2.5:3b), cấu hình tối ưu GPU passthrough NVIDIA Quadro T2000, triển khai Docker Compose.

## 5.2 Ứng dụng AI trong các giai đoạn SDLC có kiểm chứng con người (Human-in-the-Loop)
1. **Giai đoạn Thiết kế Database:** Sử dụng AI để gợi ý quan hệ bảng 3NF ban đầu, sau đó nhóm con người đã rà soát và bổ sung thêm các ràng buộc khóa ngoại `ondelete='SET NULL'`, trường `allowed_roles` để bảo vệ phân quyền RAG.
2. **Giai đoạn Viết Prompt & An ninh:** Sử dụng AI để sinh các kịch bản kiểm thử tấn công Jailbreak, sau đó nhóm phát triển tự tay cài đặt bộ lọc Regex `check_adversarial_input` và đóng gói phong bì an ninh `UNTRUSTED REFERENCE CONTEXT`.
3. **Giai đoạn Triển khai Phần cứng:** Trực tiếp phát hiện và xử lý sự cố Ollama chạy nhầm trên CPU/iGPU, chủ động sửa đổi cấu hình Docker Compose để ép mô hình chạy trên GPU chuyên dụng Quadro T2000.
