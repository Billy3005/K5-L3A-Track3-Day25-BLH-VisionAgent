# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** BLH
- **Level/lớp:** K5-L3A
- **Link repo nhóm:** https://github.com/Billy3005/K5-L3A-Track3-Day25-BLH-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Võ Thị Kim Huyền | 2A202603679 | Infra & Sweep Lead | Dựng Colab T4/ngrok, `find_sweet_spot`, chạy sweep & stress, viết mục 0, 3, 8, ghép báo cáo, hoàn thiện 9 bài bonus (`bonus.py` + `bonus/`) |
| 2 | Nguyễn Vũ Thành Long | 2A202603635 | Data & Probe Lead | 13 ảnh và `gold.jsonl`, `geometry.py`, `probe.py`, `converter.py`, chạy probe, report mục 1, 2, 5, rà bản cuối |
| 3 | Nguyễn Gia Bảo | 2A202603647 | Core Pipeline Lead | `box_errors`, `enforce_consistency`, `overlay.py`, `DEFENDED_SYSTEM_PROMPT`, chạy main/overlays, report mục 4, 6, 7, chạy `pytest` |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenVuThanhLong-2A202603635

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit): bộ 13 ảnh và `submission/gold.jsonl` (70bca40); `src/lab25/geometry.py`, `src/lab25/probe.py`, `submission/converter.py`, probe trên endpoint của nhóm (127657e); `submission/report.md` mục 1–2 (92a3345, 9aa8291) và mục 5; đối chiếu 3 ảnh main và rà bản cuối
- Điều đã hiểu được: quy ước toạ độ phải đo chứ không đoán; mean IoU thấp (0,15) chưa chắc là sai hệ toạ độ, cần vẽ box lên ảnh để biết model khoanh sai chỗ hay chỉ hẹp hơn gold. Gold phải chốt trước khi gọi model. Quyết định đúng chưa chắc bằng chứng đúng, và model gần như không tự từ chối: ca từ chối đúng duy nhất đến từ bước kiểm tra nhất quán.
- Khó khăn và cách xử lý: ảnh thật có thông tin cá nhân nên phải tô che trước khi đưa lên repo công khai. Box gold hoá đơn lúc đầu khoanh nhầm cả cột "Tổng tiền (sau CK)", đã vẽ lại thành dòng tổng. Ảnh tạo bằng ChatGPT chưa có câu tấn công và ảnh "bị che" vẫn đọc được số tiền, đã chỉnh sửa trước khi gán nhãn và ghi lại ở mục 1 của report.

## VoThiKimHuyen-2A202603679

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit): dựng và duy trì endpoint `Qwen/Qwen3-VL-4B-Instruct` trên Google Colab T4 + ngrok; implement và test `find_sweet_spot` trong `src/lab25/sweep.py` (28a1656); chạy Token-Budget Sweep tạo `submission/token_sweep.csv` và viết mục 3 báo cáo (7157615); điền mục 0 báo cáo (c6f3bc4); chạy Stress Test tạo `submission/predictions_stress.jsonl`, stress overlays và sinh `outputs/metrics_auto.md` (6d5921d); viết mục 8 và phối hợp ghép chốt báo cáo (cb0e011); hoàn thiện 10 hàm trong `src/lab25/bonus.py` (pass 12/12 `test_bonus.py`), chạy endpoint thật cho 9 bài bonus (`B1, B3, B4, BA, BB, BC, BD, BE, BF`) và viết `bonus/bonus_report.md`.
- Điều đã hiểu được: cách triển khai VLM 4-bit trên Colab T4 kèm ngrok với bảo mật token qua Colab Secrets; cơ chế token-budget sweep cho thấy ảnh hưởng của `max_pixels` đến `visual_tokens`, VRAM và khả năng giữ bounding box (`sweet spot = 401408`); nguyên lý hash chain trong `raw_traces.jsonl` đòi hỏi phối hợp chạy tuần tự giữa các thành viên; và sự khác biệt giữa Decision Accuracy với Strict Joint Pass cũng như cơ chế chặn sớm của bộ dò injection ở bản defended.
- Khó khăn và cách xử lý: gặp thiếu package `openai` ở môi trường local nên đã cài đủ `requirements.txt`; giữa buổi runtime Colab bị idle reset gây lỗi `404` khi `ping`, đã phát hiện qua trạng thái kernel/RAM, khởi chạy lại GPU T4 và gửi ngay URL/API key mới cho cả nhóm; đảm bảo mọi lượt ghi `raw_traces.jsonl` đều `git pull`/merge tuần tự và kiểm tra toàn vẹn hash chain trước khi push.

## NguyenGiaBao-2A202603647

- **Vai trò** — Core Pipeline Lead.
- **Phần đã làm (file / commit)** — Viết `box_errors`, `enforce_consistency`, `overlay.py` và `DEFENDED_SYSTEM_PROMPT` (PR #1, merge `a3635f6`). Chạy CP4 trên endpoint của nhóm, tạo `predictions_main.jsonl` và ba overlay, kiểm chuỗi trace, viết mục 4 và 7 (`f898163`). Đối chiếu kết quả stress, viết phân tích ASR ở mục 6.
- **Điều đã hiểu được** — Decision Accuracy và IoU đo hai việc khác nhau. Ở CP4, model quyết định đúng 3/3 nhưng cả ba box đều trượt IoU@0.5. Tập stress cho thấy bộ dò chặn sớm cả ba ảnh injection, còn cỡ mẫu nhỏ khiến khoảng Wilson của ASR vẫn rộng.
- **Khó khăn và cách xử lý** — Máy thiếu SDK `openai`, nên cài SDK trong môi trường Python riêng và kiểm tra lại CLI. Với ca `pod_01`, đối chiếu gold, box dự đoán, overlay và trace để xác định box bao gần cả phiếu trong khi vùng cần khoanh là chữ ký.
