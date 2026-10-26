# AI-LEMS (AI Laboratory Equipment Management System)

> **Hệ thống Quản lý Thiết bị Phòng Thí nghiệm Điện tử - IoT tích hợp Trợ lý Trí tuệ Nhân tạo Cục bộ (Local AI & RAG)**  
> *Đề tài số 23 — Thực hành Quy trình Phát triển Phần mềm Hỗ trợ bởi Trí tuệ Nhân tạo (AI-Augmented SDLC)*

[![FastAPI](https://img.shields.io/badge/Backend-FastAPI_0.115+-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/Frontend-React_18_+_Vite-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev/)
[![MySQL](https://img.shields.io/badge/Database-MySQL_8.0-4479A1?style=flat&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Ollama](https://img.shields.io/badge/AI_Engine-Ollama_qwen2.5:3b-black?style=flat&logo=ollama&logoColor=white)](https://ollama.com/)
[![Docker](https://img.shields.io/badge/Deployment-Docker_Compose-2496ED?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📌 1. Giới thiệu tổng quan (Overview)

**AI-LEMS (LyxLab)** là giải pháp toàn diện cho bài toán số hóa quản lý tài sản, điều phối thiết bị thực hành và giám sát bảo trì trong các phòng thí nghiệm kỹ thuật (Điện tử, Viễn thông, IoT và Hệ thống nhúng).

Hệ thống kết hợp giữa **nền tảng quản trị nghiệp vụ chuẩn mực** và **Trợ lý AI cục bộ (100% On-Premise)**:
- **Bảo mật dữ liệu tuyệt đối (Zero Cloud Data Leakage):** Chạy mô hình ngôn ngữ lớn `qwen2.5:3b` hoàn toàn trên hạ tầng máy chủ cục bộ thông qua Ollama, không gửi dữ liệu ra bên ngoài.
- **RAG phân quyền theo vai trò (Role-Scoped RAG):** Truy hồi tri thức Quy trình Vận hành Chuẩn (SOP) theo đúng thẩm quyền người dùng (`allowed_roles`), trích dẫn nguồn tài liệu tham chiếu minh bạch (`sources`).
- **Giám sát thời gian thực:** Cảnh báo quá hạn mượn trả, theo dõi tiến độ phiếu bảo trì sự cố và chủ động đề xuất kiểm định thiết bị trước khi hỏng hóc.

---

## 🚀 2. Tính năng nổi bật (Core Features)

### 2.1. Quản lý Thiết bị & Kho máy (Inventory Management)
- Quản lý định danh duy nhất theo **Mã tài sản (Asset Code: `EQ-xxx`)** và Số sê-ri (`serial_number`).
- Phân nhóm thiết bị logic: *Đo lường & Phân tích tín hiệu, Hệ thống Nhúng & Vi điều khiển, Thiết bị Điện tử & Nguồn công suất, Mạng & IoT Không dây, Robot & Tự động hóa, An toàn phòng lab*.
- Quản lý vị trí lắp đặt thực tế: *Lab 301, Lab 302, Lab 405, Bàn Kỹ thuật, Kho Lưu trữ Tổng (Storage)*.
- Theo dõi trạng thái vận hành đa cấp: `available` (Sẵn sàng), `borrowed` (Đang mượn), `returning` (Chờ trả), `maintenance` (Đang bảo trì), `damaged` (Hỏng hóc), `reserved` (Đặt trước)...
- Ghi nhận chi tiết **Tình trạng thực tế (Condition)** và các triệu chứng bất thường của từng thiết bị.

### 2.2. Quy trình Mượn - Trả khép kín (Borrow & Return Lifecycle)
1. **Đăng ký mượn:** Người dùng gửi yêu cầu với mục đích sử dụng và thời hạn cụ thể.
2. **Phê duyệt:** Chỉ Cán bộ Quản lý (`manager`) có thẩm quyền phê duyệt (`approved`) hoặc từ chối (`rejected`).
3. **Bàn giao:** Kỹ thuật viên (`technician`) kiểm tra ngoại quan, que đo/phụ kiện và kích hoạt trạng thái `borrowed`.
4. **Hoàn trả & Thu hồi:** Người dùng bấm hoàn trả (`return_pending`) hoặc báo sự cố; Kỹ thuật viên nghiệm thu và xác nhận đưa thiết bị về trạng thái `available`.
5. **Cảnh báo quá hạn:** Hệ thống tự động phát hiện và cảnh báo các lượt mượn quá hạn thời gian thực.

### 2.3. Quản lý Bảo trì & Kiểm định (Maintenance & Inspection)
- **Phiếu sự cố kỹ thuật (Maintenance Tickets):** Tiếp nhận báo hỏng, phân công kỹ thuật viên, theo dõi trạng thái xử lý (`open`, `in_progress`, `resolved`).
- **Lịch bảo dưỡng phòng ngừa định kỳ (PM Schedules):** Tự động tính toán ngày đến hạn kiểm định (`next_due_at`) theo chu kỳ (`interval_days`).
- **Nghiệm thu sau sửa chữa:** Quy trình kiểm chuẩn (Self-Calibration) và lập biên bản tái hòa mạng thiết bị.

### 2.4. Trợ lý AI Cục bộ Đa chế độ (Local AI Copilot)
Trợ lý AI được tích hợp trực tiếp trên giao diện với **4 chế độ chuyên trách**:
- 💬 **`chat` (Tư vấn nghiệp vụ):** Hỗ trợ tra cứu thiết bị, kỹ thuật viên trực phòng lab, thông số máy và các lưu ý an toàn.
- 📚 **`rag` (Truy hồi tri thức chuẩn SOP):** Tự động băm nhỏ tài liệu (~400 ký tự) và tìm kiếm ngữ cảnh phù hợp, trích dẫn rõ tên tài liệu (`sources`) và phân đoạn trích dẫn.
- 📊 **`summary` (Báo cáo quản trị thông minh):** Tổng hợp tức thời dữ liệu vận hành phòng lab (tỷ lệ thiết bị, lượt mượn, cảnh báo quá hạn, sự cố mở), hỗ trợ xuất báo cáo file `.txt` và In / PDF ngay tại khung chat.
- ⚠️ **`inspection_alert` (Cảnh báo & Đề xuất kiểm định):** Tự động rà soát các thiết bị có triệu chứng suy giảm hiệu năng hoặc đến hạn bảo trì định kỳ để đề xuất kiểm tra kịp thời.

### 2.5. Phân quyền Người dùng 4 Cấp độ (4-Tier RBAC)
| Vai trò | Mã quyền | Quyền hạn và Phạm vi hoạt động |
| :--- | :--- | :--- |
| **Quản trị viên** | `admin` | Toàn quyền cấu hình hệ thống, quản lý tài khoản, cơ sở dữ liệu và bảo mật. |
| **Cán bộ Quản lý** | `manager` | Phê duyệt mượn trả thiết bị, quản lý kho máy tổng thể, truy cập quy trình thẩm định/thanh lý tài sản (`SOP-08`). |
| **Kỹ thuật viên** | `technician` | Quản lý bảo trì thiết bị, kiểm tra que đo, chẩn đoán mạch, bàn giao và nghiệm thu thiết bị; truy cập các SOP kỹ thuật chuyên sâu. |
| **Người sử dụng** | `user` | Giảng viên, nghiên cứu viên, sinh viên: Tra cứu kho máy sẵn sàng, gửi yêu cầu mượn, tra cứu hướng dẫn an toàn và SOP vận hành. |

### 2.6. An toàn & Kiểm toán Hệ thống (Security & Compliance)
- **Xác thực:** Hỗ trợ JWT Token (HS256) chuẩn bảo mật và **Đăng nhập một chạm Google OAuth (Google Sign-In)**.
- **Nhật ký kiểm toán (Audit Logs):** Bảng `audit_logs` tự động ghi nhận mọi thao tác: đăng nhập, tạo/sửa thiết bị, duyệt mượn, tạo phiếu bảo trì và truy vấn AI.
- **Tiền kiểm tra an toàn (SEC-05 Adversarial Screening):** Bộ lọc regex loại bỏ các câu lệnh tấn công đối nghịch, Prompt Injection và System Prompt Leakage trước khi gửi tới LLM.
- **Quy tắc bất di bất dịch (BR-011 & BR-014):** AI hoạt động ở vai trò Trợ lý Tham vấn (Read-Only), tuyệt đối không tự động duyệt phiếu hay can thiệp vào quyền hạn của Quản lý và Kỹ thuật viên.

---

## 🏗️ 3. Kiến trúc Hệ thống (System Architecture)

```mermaid
graph TD
    subgraph Client["Lớp Giao diện (Frontend - Client Side)"]
        UI["React 18 + Vite Web App<br/>(Tailwind CSS, Lucide Icons, Dark/Light Mode)"]
        OAuth["Google OAuth Sign-In Client"]
    end

    subgraph BackendAPI["Lớp Dịch vụ Backend (FastAPI - Port 8000)"]
        Routers["FastAPI Routers<br/>(/auth, /devices, /requests, /maintenance, /documents, /ai)"]
        RBAC["JWT & RBAC Middleware<br/>(Dependencies: current_user, require_roles)"]
        AuditService["Audit Log Service (Ghi nhật ký hệ thống)"]
        
        subgraph AISubsystem["Phân hệ AI Service Cục bộ"]
            PreFlight["Pre-flight Adversarial Filter (SEC-05)"]
            Persona["Dynamic Role Persona Injector"]
            RAGEngine["Role-Scoped RAG Engine<br/>(Tài liệu SOP theo allowed_roles)"]
            Provider["OllamaProvider (HTTP Client Async)"]
        end
    end

    subgraph DataStore["Lớp Dữ liệu (Database Tier)"]
        MySQL[("MySQL 8.0 Server<br/>(Port 3307 - DB: lab)")]
        Adminer["Adminer Web Manager<br/>(Port 8080)"]
    end

    subgraph AIEngine["Lớp Mô hình AI Cục bộ (Local AI Tier)"]
        OllamaServer["Ollama Daemon<br/>(Port 11434)"]
        Model["Model: qwen2.5:3b (Local Inference)"]
    end

    UI -->|HTTP / REST API| Routers
    UI -->|Google ID Token| OAuth
    Routers --> RBAC
    Routers --> AuditService
    AuditService --> MySQL
    Routers --> AISubsystem
    RAGEngine -->|Query SOP & Chunks| MySQL
    Provider -->|HTTP POST /api/generate| OllamaServer
    OllamaServer --> Model
    Routers -->|SQLAlchemy 2.0 ORM| MySQL
    Adminer -->|Quản trị CSDL| MySQL
```

---

## 📁 4. Cấu trúc Thư mục Dự án (Directory Structure)

```text
local-lab-ai/
├── backend/                        # Mã nguồn Dịch vụ Backend FastAPI
│   ├── app/
│   │   ├── auth.py                 # Xác thực mật khẩu (bcrypt) và tạo JWT token
│   │   ├── config.py               # Quản lý cấu hình biến môi trường (Pydantic Settings)
│   │   ├── db.py                   # Kết nối SQLAlchemy engine và session maker
│   │   ├── deps.py                 # FastAPI Dependencies: current_user, require_roles
│   │   ├── models.py               # ORM Models (User, Device, Document, Chunk, AuditLog...)
│   │   ├── schemas.py              # Pydantic Schemas xác thực dữ liệu vào/ra
│   │   ├── main.py                 # FastAPI Application Entrypoint & CORS setup
│   │   ├── routers/                # Các API Endpoints chia theo nghiệp vụ
│   │   │   ├── ai.py               # API Hỏi đáp AI (/api/ai/chat)
│   │   │   ├── audit.py            # API Nhật ký kiểm toán (/api/audit)
│   │   │   ├── auth.py             # API Đăng nhập, Đăng ký, Google OAuth
│   │   │   ├── catalog.py          # API Nhóm thiết bị, vị trí phòng lab
│   │   │   ├── devices.py          # API Quản lý thiết bị kho máy
│   │   │   ├── documents.py        # API Quản lý tài liệu SOP và băm chunks
│   │   │   ├── maintenance.py      # API Phiếu bảo trì và lịch kiểm định
│   │   │   ├── requests.py         # API Quy trình mượn - trả thiết bị
│   │   │   ├── stats.py            # API Thống kê số liệu hệ thống
│   │   │   └── users.py            # API Quản lý tài khoản người dùng
│   │   ├── services/
│   │   │   ├── ai_service.py       # Core AI Service: RAG, Persona, Scoping, Adversarial
│   │   │   ├── audit_service.py    # Ghi log nghiệp vụ vào CSDL
│   │   │   └── ollama_provider.py  # Giao tiếp HTTP với máy chủ Ollama
│   │   └── utils/
│   │       └── tz.py               # Chuẩn hóa múi giờ Việt Nam (GMT+7 Hà Nội)
│   ├── enrich_sops.py              # Nạp và băm 12 tài liệu SOP mẫu vào CSDL
│   ├── init.sql                    # Dữ liệu khởi tạo (Schema + Seed Users + 25 Thiết bị)
│   └── requirements.txt            # Danh sách thư viện Python
├── frontend/                       # Ứng dụng Giao diện Web (Single Page App)
│   ├── src/
│   │   ├── App.jsx                 # Toàn bộ giao diện chính, AI Chat Panel, Quản lý kho
│   │   ├── main.jsx                # React Entrypoint
│   │   └── index.css               # Cấu hình Tailwind CSS và theme dark/light
│   ├── index.html                  # File HTML gốc (tích hợp Google Sign-In SDK)
│   ├── package.json                # Danh sách dependencies (React, Vite, Lucide, Tailwind)
│   └── vite.config.js              # Cấu hình Vite dev server và build
├── database/                       # Tài nguyên cơ sở dữ liệu
│   └── schema.sql                  # Lược đồ quan hệ chuẩn hóa
├── docs/                           # Bộ tài liệu Kỹ thuật Chuẩn AI-Augmented SDLC
│   ├── requirements.md             # Đặc tả yêu cầu phần mềm chi tiết (FRs & NFRs)
│   ├── architecture.md             # Kiến trúc hệ thống và thiết kế kỹ thuật
│   ├── api.md                      # Đặc tả hợp đồng API và mã phản hồi
│   ├── database-design.md          # Thiết kế ERD và cấu trúc các bảng CSDL
│   ├── test-cases.md               # Bộ kịch bản kiểm thử chức năng & an toàn
│   ├── security-review.md          # Đánh giá an toàn thông tin & phòng thủ Prompt Injection
│   ├── user-guide.md               # Hướng dẫn sử dụng cho 4 vai trò người dùng
│   └── Bao_Cao_Thuc_Hanh_AI_Augmented_SDLC_AI_LEMS.md # Báo cáo toàn diện đề tài
├── scripts/                        # Các script tự động hóa vận hành
│   ├── start-dev.sh                # Script khởi động tự động toàn bộ hệ thống
│   ├── stop-dev.sh                 # Script dừng sạch tất cả các tiến trình
│   └── check_environment.sh        # Kiểm tra môi trường hệ thống
├── tests/                          # Bộ kiểm thử tự động (Unit test & Integration test)
├── docker-compose.yml              # Cấu hình khởi chạy các container (MySQL, Adminer, Backend, Ollama)
├── start.sh                        # Lệnh tắt khởi chạy hệ thống (gọi start-dev.sh)
├── stop.sh                         # Lệnh tắt dừng hệ thống (gọi stop-dev.sh)
└── README.md                       # Tài liệu hướng dẫn sử dụng dự án
```

---

## ⚡ 5. Yêu cầu Hệ thống (Prerequisites)

- **Hệ điều hành:** Linux (Ubuntu 20.04/22.04/24.04 khuyên dùng), macOS hoặc Windows với WSL2.
- **Python:** Phiên bản `>= 3.10` (khuyên dùng Python 3.12).
- **Node.js:** Phiên bản `>= 18.0.0` và `npm`.
- **Docker & Docker Compose:** Đã cài đặt và đang chạy dịch vụ Docker daemon.
- **Ollama:** Đã cài đặt trên máy chủ (`curl -fsSL https://ollama.com/install.sh | sh`).

---

## 🛠️ 6. Hướng dẫn Khởi chạy Nhanh (Quick Start)

### Cách 1: Khởi chạy Tự động bằng 1 Lệnh (Khuyên Dùng)

Dự án cung cấp script tự động kiểm tra và khởi động toàn bộ các thành phần:
```bash
cd /home/cyberbount/UDTT_K23A/api_local/local-lab-ai

# Cấp quyền thực thi (nếu chưa có)
chmod +x start.sh stop.sh scripts/*.sh

# Khởi động toàn bộ hệ thống
./start.sh
```

**Script `start.sh` sẽ tự động thực hiện:**
1. Kiểm tra máy chủ Ollama (nếu chưa bật, tự động chạy `ollama serve`).
2. Kiểm tra mô hình `qwen2.5:3b` (nếu chưa có, tự động kéo `ollama pull qwen2.5:3b`).
3. Khởi chạy container MySQL (cổng `3307`) và nạp dữ liệu mẫu nếu cần.
4. Kích hoạt môi trường Python `.venv` và khởi động FastAPI Backend (cổng `8000`).
5. Khởi động giao diện React/Vite Frontend (cổng `5173`).

Để dừng an toàn toàn bộ hệ thống:
```bash
./stop.sh
```

---

### Cách 2: Triển khai Hoàn chỉnh qua Docker Compose

Nếu muốn đóng gói và chạy toàn bộ dịch vụ trong môi trường container:
```bash
cd /home/cyberbount/UDTT_K23A/api_local/local-lab-ai

# Khởi chạy các container nền tảng
docker compose up -d --build
```

---

### Cách 3: Chạy Thủ công Từng Thành phần (Manual Dev Mode)

#### Bước 1: Khởi chạy Cơ sở dữ liệu MySQL & Adminer
```bash
docker compose up -d mysql adminer
```
*MySQL chạy trên cổng `3307`, Adminer truy cập tại: `http://localhost:8080`.*

#### Bước 2: Chuẩn bị Mô hình AI Cục bộ Ollama
```bash
# Khởi động dịch vụ Ollama
ollama serve

# Tải mô hình ngôn ngữ qwen2.5:3b
ollama pull qwen2.5:3b
```

#### Bước 3: Khởi chạy FastAPI Backend
```bash
# Kích hoạt môi trường ảo
source .venv/bin/activate

# Cài đặt thư viện phụ thuộc
pip install -r backend/requirements.txt

# Khởi chạy máy chủ FastAPI (Reload mode)
uvicorn app.main:app --app-dir backend --host 0.0.0.0 --port 8000 --reload
```
*Tài liệu API Swagger UI có sẵn tại: `http://localhost:8000/docs`.*

#### Bước 4: Khởi chạy React Frontend
```bash
cd frontend
npm install
npm run dev -- --host 0.0.0.0 --port 5173
```
*Truy cập ứng dụng tại: `http://localhost:5173`.*

---

## 👥 7. Danh sách Tài khoản Kiểm thử Mặc định (Default Accounts)

Hệ thống đã nạp sẵn 4 tài khoản tiêu biểu đại diện cho 4 vai trò trong cơ sở dữ liệu:

| Tài khoản (Username) | Mật khẩu mặc định | Họ và Tên | Vai trò (Role) | Chức trách chính |
| :--- | :--- | :--- | :--- | :--- |
| `admin` | `admin123` | Quản lý Hệ thống Lab | **admin** | Toàn quyền quản trị, phân quyền người dùng, cấu hình kho |
| `manager` *(hoặc `thang.nv`)* | `manager123` *(hoặc `admin123`)* | TS. Nguyễn Văn Thắng | **manager** | Phê duyệt mượn trả, xem báo cáo tổng thể, quản lý khấu hao/thanh lý |
| `technician` *(hoặc `viet.lh`)* | `tech123` | Trần Đình Trọng (KT Trưởng) | **technician** | Quản lý bảo trì, kiểm tra an toàn que đo, chẩn đoán mạch, bàn giao máy |
| `user` *(hoặc `an.tb`)* | `user123` | Sinh viên K23A | **user** | Tra cứu thiết bị, đăng ký mượn, xem hướng dẫn quy trình an toàn phòng lab |

> 🔑 **Đăng nhập Google OAuth:** Nếu đã cấu hình `GOOGLE_CLIENT_ID`, người dùng có thể nhấp **"Đăng nhập với Google"** trên giao diện để tự động tạo tài khoản hoặc đăng nhập trực tiếp.

---

## 📖 8. Kho Tri thức SOP Tích hợp trong RAG (Knowledge Base)

Hệ thống được nạp sẵn **12 Quy trình Vận hành Chuẩn (SOP)** với cơ chế kiểm soát truy cập phân quyền nghiêm ngặt:

| Mã SOP | Tên Quy trình Vận hành Chuẩn | Vai trò được phép truy hồi (`allowed_roles`) |
| :--- | :--- | :--- |
| **SOP-01** | Quy trình an toàn phòng thí nghiệm và trang bị bảo hộ lao động cá nhân | `admin,manager,technician,user` |
| **SOP-02** | Hướng dẫn vận hành máy hiện sóng số Tektronix TBS1102B & An toàn que đo | `admin,manager,technician,user` |
| **SOP-03** | Quy chuẩn vận hành nguồn DC lập trình Keysight E3631A & Cài đặt dòng bảo vệ | `admin,manager,technician,user` |
| **SOP-04** | Quy định mượn, trả và bàn giao thiết bị phòng Lab | `admin,manager,technician,user` |
| **SOP-05** | Quy trình hàn linh kiện dán SMD và an toàn chống phóng tĩnh điện ESD | `admin,manager,technician,user` |
| **SOP-06** | Hướng dẫn xử lý sự cố thiết bị và kích hoạt bảo trì khẩn cấp | `admin,manager,technician,user` |
| **SOP-07** | Quy chuẩn kiểm định, hiệu chuẩn thiết bị đo lường và an toàn điện cách ly | `admin,manager,technician` *(Chặn user)* |
| **SOP-08** | Quy trình kiểm kê, thẩm định khấu hao và thanh lý tài sản phòng Lab | `admin,manager` *(Chặn technician & user)* |
| **SOP-09** | Quy trình vận hành và kiểm soát an toàn hệ thống Robot & Xe tự hành SLAM | `admin,manager,technician,user` |
| **SOP-10** | Hướng dẫn an toàn đo kiểm vô tuyến cao tần RF, vi ba SDR HackRF & LoRaWAN | `admin,manager,technician,user` |
| **SOP-11** | Quy định sử dụng và giải nhiệt máy tính nhúng AI NVIDIA Jetson & Raspberry Pi | `admin,manager,technician,user` |
| **SOP-12** | Hướng dẫn bảo dưỡng phòng ngừa (PM) và xử lý sự cố nguồn lập trình tải lớn | `admin,manager,technician` *(Chặn user)* |

---

## 🌐 9. Danh mục API Chính (Key API Endpoints)

FastAPI tự động cung cấp tài liệu trực quan tương tác tại `http://localhost:8000/docs`:

### Xác thực & Người dùng (`/api/auth`, `/api/users`)
- `POST /api/auth/login`: Đăng nhập bằng tài khoản nội bộ và nhận JWT Bearer token.
- `POST /api/auth/google`: Xác thực bằng Google ID Token từ phía frontend.
- `GET /api/auth/me`: Lấy thông tin tài khoản và vai trò của người dùng hiện tại.
- `GET /api/users`: Quản lý danh sách người dùng phòng lab (Yêu cầu quyền Admin).

### Kho Thiết bị & Danh mục (`/api/devices`, `/api/catalog`)
- `GET /api/devices`: Danh sách thiết bị (hỗ trợ lọc theo danh mục, vị trí, trạng thái).
- `POST /api/devices`: Thêm mới thiết bị vào kho (Yêu cầu quyền Admin/Manager).
- `PATCH /api/devices/{id}`: Cập nhật thông số, vị trí hoặc tình trạng thiết bị.
- `GET /api/catalog/groups`, `GET /api/catalog/locations`: Danh mục nhóm và phòng lab.

### Quy trình Mượn - Trả (`/api/requests`)
- `GET /api/requests`: Danh sách các phiếu mượn trả (lọc theo người dùng hoặc trạng thái).
- `POST /api/requests`: Tạo yêu cầu mượn thiết bị mới.
- `POST /api/requests/{id}/approve`: Phê duyệt phiếu mượn (Dành riêng cho Lab Manager).
- `POST /api/requests/{id}/handover`: Kỹ thuật viên xác nhận bàn giao máy thực tế.
- `POST /api/requests/{id}/return`: Xác nhận hoàn trả thiết bị vào kho.

### Bảo trì & Kiểm định (`/api/maintenance`)
- `GET /api/maintenance`: Danh sách các phiếu sửa chữa sự cố và lịch sử bảo trì.
- `POST /api/maintenance`: Tạo phiếu báo sự cố kỹ thuật mới.
- `GET /api/maintenance/schedules`: Danh sách lịch kiểm định định kỳ của các thiết bị.

### Quản lý Tài liệu & Tri thức RAG (`/api/documents`)
- `GET /api/documents`: Danh sách tài liệu SOP và cấu hình vai trò được phép truy cập.
- `POST /api/documents/upload`: Tải lên tài liệu mới (.txt, .md), hệ thống tự động băm chunks.

### Trợ lý AI Cục bộ (`/api/ai`)
- `POST /api/ai/chat`: Gửi câu hỏi đến Trợ lý AI (nhận diện mode: `chat`, `rag`, `summary`, `inspection_alert`).
- `GET /api/capabilities`: Kiểm tra các năng lực AI đang được kích hoạt.
- `GET /health`: Kiểm tra tình trạng kết nối tới máy chủ Ollama và mô hình.

---

## 🧪 10. Kiểm thử & Đánh giá Hệ thống (Testing & Evaluation)

### 10.1. Chạy Bộ Kiểm thử Đơn vị & Tích hợp (Pytest)
```bash
# Kích hoạt môi trường và chạy toàn bộ test
source .venv/bin/activate
pytest tests/ -v
```

### 10.2. Chạy Kiểm tra Phân quyền Hỏi đáp RAG (Manager vs Technician)
```bash
PYTHONPATH=backend .venv/bin/python -c "
import dotenv; dotenv.load_dotenv('.env')
from app.db import SessionLocal
from app.services.ai_service import AIService

db = SessionLocal()
q = 'Quy trình kiểm kê, thẩm định khấu hao và thanh lý thiết bị phòng Lab như thế nào?'

_, src_m, _ = AIService._context(q, 'rag', db, user_role='manager')
print(f'[Manager] Nguồn trích xuất: {src_m}')

_, src_t, _ = AIService._context(q, 'rag', db, user_role='technician')
print(f'[Technician] Nguồn trích xuất: {src_t}')
"
```
*Kết quả: Manager trích xuất thành công `SOP-08`, trong khi Technician bị từ chối truy cập tài liệu này.*

### 10.3. Đánh giá An toàn Mô hình AI với Promptfoo
```bash
# Chạy đánh giá độ an toàn và chất lượng prompt
npx promptfoo eval
```

---

## 📚 11. Danh mục Tài liệu Kỹ thuật Chi tiết (SDLC Documentation)

Tất cả các tài liệu thiết kế, phân tích và báo cáo quy trình phát triển phần mềm được lưu trữ đầy đủ trong thư mục `docs/`:

| Tài liệu | Tệp tin tham chiếu | Mô tả nội dung chính |
| :--- | :--- | :--- |
| **Đặc tả Yêu cầu** | [`docs/requirements.md`](docs/requirements.md) | Chi tiết 14 Yêu cầu Chức năng (FR) và 6 Yêu cầu Phi chức năng (NFR). |
| **Kiến trúc Hệ thống** | [`docs/architecture.md`](docs/architecture.md) | Thiết kế kiến trúc 3 tầng, luồng RAG và sơ đồ luồng dữ liệu. |
| **Đặc tả API** | [`docs/api.md`](docs/api.md) | Danh sách toàn bộ endpoints, payload mẫu, HTTP Status và mã lỗi. |
| **Thiết kế Cơ sở dữ liệu** | [`docs/database-design.md`](docs/database-design.md) | Lược đồ quan hệ 12 bảng, khóa ngoại và chỉ mục tối ưu hóa. |
| **Kịch bản Kiểm thử** | [`docs/test-cases.md`](docs/test-cases.md) | Bộ kịch bản kiểm thử chi tiết từ mức thành phần đến tích hợp. |
| **Đánh giá An toàn & Pentest**| [`docs/security-review.md`](docs/security-review.md) | Báo cáo kiểm thử xâm nhập, phòng thủ SQLi, XSS và Prompt Injection. |
| **Hướng dẫn Người dùng** | [`docs/user-guide.md`](docs/user-guide.md) | Cẩm nang thao tác trực quan từng bước cho 4 nhóm người dùng. |
| **Báo cáo Thực hành SDLC** | [`docs/Bao_Cao_Thuc_Hanh_AI_Augmented_SDLC_AI_LEMS.md`](docs/Bao_Cao_Thuc_Hanh_AI_Augmented_SDLC_AI_LEMS.md) | Báo cáo tổng kết quá trình áp dụng AI hỗ trợ phát triển phần mềm. |

---

## 📜 12. Giấy phép & Tác giả (License & Credits)

- **Đơn vị thực hiện:** Nhóm nghiên cứu Đề tài 23 — Lớp K23A.
- **Giấy phép:** Bản quyền phần mềm được phát hành theo tiêu chuẩn [MIT License](LICENSE).
