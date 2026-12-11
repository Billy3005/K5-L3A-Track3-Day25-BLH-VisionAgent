# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** BLH
- **Level/lớp:** K5-L3A
- **Link repo nhóm:** https://github.com/Billy3005/K5-L3A-Track3-Day25-BLH-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Võ Thị Kim Huyền | 2A202603679 | Infra & Sweep Lead | Dựng Colab T4/ngrok, `find_sweet_spot` |
| 2 | Nguyễn Vũ Thành Long | 2A202603635 | Data & Probe Lead | 13 ảnh và `gold.jsonl`, `geometry.py`, `probe.py`, `converter.py`, chạy probe, report mục 1–2 |
| 3 | Nguyễn Gia Bảo | 2A202603647 | Core Pipeline Lead | `box_errors`, `enforce_consistency`, `overlay.py`, `DEFENDED_SYSTEM_PROMPT` |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## NguyenVuThanhLong-2A202603635

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit): bộ 13 ảnh và `submission/gold.jsonl` (70bca40); `src/lab25/geometry.py`, `src/lab25/probe.py`, `submission/converter.py`, probe trên endpoint của nhóm (127657e); `submission/report.md` mục 1–2
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
