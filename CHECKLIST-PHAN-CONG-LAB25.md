# Checklist phân công Lab 25

**A** phụ trách Infra & Sweep, **B** phụ trách Data & Probe, **C** phụ trách Core Pipeline. Trong phần stress và QA, A chạy stress, B phân tích abstention, C viết prompt phòng thủ và phân tích ASR.

**Lượt chạy model** đi theo thứ tự **B `probe` → A `sweep` → C `main` → A `stress`**. Chỉ một máy ghi `submission/raw_traces.jsonl` tại một thời điểm. Khi đổi máy, người trước commit và push trace, người tiếp theo `git pull` rồi mới chạy.

## A — Infra & Sweep

- [ ] **CP1 · 0:00–0:40** — **Làm ngay** · Dựng Colab T4/ngrok và chuẩn bị một ảnh sweep độ phân giải cao. **Chờ** · Runtime và tunnel sẵn sàng để `ping`. **Bàn giao** · Ảnh sweep cho B, endpoint trả `pong` cho cả nhóm. Chia API key qua kênh riêng của nhóm.
- [ ] **CP2 · 0:40–1:10** — **Làm ngay** · Viết và test `find_sweet_spot` offline. **Chờ** · Không có. **Bàn giao** · Hàm `find_sweet_spot` và kết quả test để dùng ở CP3.
- [ ] **CP3 · 1:10–1:40** — **Làm ngay** · Chuẩn bị các mức `max_pixels`. **Chờ** · Converter và lượt ghi trace từ B để chạy `sweep` trên cùng ảnh và prompt, ít nhất 4 mức. **Bàn giao** · `token_sweep.csv`, sweet spot, mục 3 của report và lượt ghi trace cho C.
- [ ] **CP4 · 1:40–2:15** — **Làm ngay** · Giữ endpoint hoạt động, điền mục 0 của report và chuẩn bị checklist nộp. **Chờ** · Nhận lượt ghi trace sau khi C chạy main. **Bàn giao** · Mục 0 và endpoint sẵn sàng cho stress.
- [ ] **CP5 · 2:15–2:45** — **Làm ngay** · Kiểm tra endpoint và chuẩn bị chạy stress. **Chờ** · Prompt phòng thủ từ C và lượt ghi trace sau main. **Bàn giao** · `predictions_stress.jsonl` đủ 6 baseline + 6 defended và số liệu từ `run_lab.py report` cho B, C.
- [ ] **CP6 · 2:45–3:00** — **Làm ngay** · Viết mục 8 và ghép report. **Chờ** · B và C gửi phần report cùng kết quả kiểm tra bản chốt. **Bàn giao** · Cùng trưởng nhóm push lên `main` và gửi link repo kèm SHA cho cả nhóm.

## B — Data & Probe

- [ ] **CP1 · 0:00–0:40** — **Làm ngay** · Gom 13 ảnh theo 5 split, che PII, chạy `prepare_images.py` trước khi gán nhãn và điền `group_info.json` cho 3 người. **Chờ** · A và C gửi ảnh phụ trách, C bàn giao `box_errors` để lưu gold box. **Bàn giao** · Bộ ảnh và `gold.jsonl` đã qua `python src/run_lab.py check`, chốt gold trước khi gọi model trên ảnh.
- [ ] **CP2 · 0:40–1:10** — **Làm ngay** · Hoàn thiện các hàm còn lại trong `geometry.py`, gồm `wilson_ci`, và viết logic trong `probe.py`. **Chờ** · Gold và endpoint để chạy `probe` trên 3 ảnh. **Bàn giao** · `convention_probe.json`, `converter.py` theo kết quả đo và lượt ghi trace cho A.
- [ ] **CP3 · 1:10–1:40** — **Làm ngay** · Viết mục 1–2 và rà ba lý do abstention cùng nhãn stress. **Chờ** · Không có. **Bàn giao** · Mục 1–2 và kết quả rà nhãn cho A.
- [ ] **CP4 · 1:40–2:15** — **Làm ngay** · Chuẩn bị bảng đối chiếu cho ba ảnh main. **Chờ** · Prediction và overlay từ C. **Bàn giao** · Kết quả đối chiếu gold, box và decision để C hoàn thiện mục 4.
- [ ] **CP5 · 2:15–2:45** — **Làm ngay** · Chuẩn bị bảng abstention cho ba lý do. **Chờ** · Số liệu stress từ A. **Bàn giao** · Mục 5 với `k/3`, Wilson 95% CI và số lý do khớp gold cho A.
- [ ] **CP6 · 2:45–3:00** — **Làm ngay** · Chạy `python src/run_lab.py check` và đối chiếu ba thành viên trong `TEAM.md`, `group_info.json` và mục 0 của report. **Chờ** · Bản ghép cuối để rà đủ đúng 11 mục ở cấp `submission/`. **Bàn giao** · Kết quả kiểm tra cho A.

## C — Core Pipeline

- [ ] **CP1 · 0:00–0:40** — **Làm ngay** · Ưu tiên `geometry.box_errors`, chạy `python -m pytest tests/test_public.py -k test_box_errors`. Chuẩn bị 3 ảnh main thuộc `damage`, `pod`, `invoice`, có ít nhất một ảnh chữ viết tay. **Chờ** · Không có. **Bàn giao** · `box_errors` đã qua test cho B trước để B lưu gold box, sau đó gửi 3 ảnh main.
- [ ] **CP2 · 0:40–1:10** — **Làm ngay** · Viết `enforce_consistency` và `overlay.py`, chạy unit test offline. **Chờ** · Converter của B để thử luồng tích hợp. **Bàn giao** · Code và kết quả unit test để chuẩn bị chạy main.
- [ ] **CP3 · 1:10–1:40** — **Làm ngay** · Hoàn thiện test consistency/overlay và soạn `DEFENDED_SYSTEM_PROMPT`. **Chờ** · Lượt ghi trace từ A để chạy main ở CP4. **Bàn giao** · Bản nháp prompt phòng thủ để A chuẩn bị lượt stress.
- [ ] **CP4 · 1:40–2:15** — **Làm ngay** · Chuẩn bị bảng IoU/Decision cho mục 4. **Chờ** · Converter, endpoint và lượt ghi trace sau sweep để chạy `main` rồi `overlays`. **Bàn giao** · Ba prediction và overlay cho B kiểm, lượt ghi trace cho A. Viết mục 4 và 7, kèm `image_id`, `trace_id` và overlay của ca chữ viết tay.
- [ ] **CP5 · 2:15–2:45** — **Làm ngay** · Chốt và gửi prompt cho A trước khi chạy stress. **Chờ** · Số liệu stress từ A. **Bàn giao** · Mục 6 so ASR baseline và defended bằng `k/3` kèm Wilson 95% CI.
- [ ] **CP6 · 2:45–3:00** — **Làm ngay** · Chạy `python -m pytest tests/test_public.py` và đối chiếu trace ca chữ viết tay. **Chờ** · Bản report cuối để rà mục 0–8 hết TODO. **Bàn giao** · Kết quả test và rà report cho A.

**Cả ba ở CP6** — Xoá dòng thành viên thứ tư trong `TEAM.md`, `submission/group_info.json` và mục 0 của `submission/report.md` nếu còn. Mỗi người tự điền phần cá nhân trong `TEAM.md` và tự nộp cùng link repo và SHA trên `main` lên LMS.

[Mốc bài lab](CHECKPOINTS.md) · [Vai trò và đóng góp](TEAM.md) · [Hướng dẫn nộp bài](SUBMISSION.md)
