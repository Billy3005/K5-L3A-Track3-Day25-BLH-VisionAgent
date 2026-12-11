# Lab 25 — Báo cáo nhóm: Decision-with-Region Evidence (Qwen3-VL-4B host trên Colab T4)

**Nhóm:** TODO (khớp `group_name` trong group_info.json)  
**Model & hạ tầng:** `Qwen/Qwen3-VL-4B-Instruct` (4-bit NF4, float16), Google Colab T4 (15GB VRAM), FastAPI + ngrok  

> Gợi ý: chạy `python src/run_lab.py report` để sinh `outputs/metrics_auto.md`, rồi copy bảng số vào các mục bên dưới.
> Script chấm của TA tự tính lại mọi metric từ file — số trong báo cáo phải khớp. Dòng có chữ TODO không được tính.
> File này có mục 0–8. "11 mục" là 11 file/thư mục trong `submission/`, không phải 11 heading ở đây.
> Mục 0 là bảng thành viên (nhóm 3 người: xoá dòng thứ 4). Mục 1–8 mỗi mục ≥ ~120 ký tự nội dung thật.

## 0. Thành viên & phân công

| Thành viên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|
| TODO | TODO | Infra & Sweep Lead | Dựng Colab T4/ngrok, `find_sweet_spot`, chạy sweep & stress, viết mục 0, 3, 8, ghép báo cáo |
| TODO | TODO | Data & Probe Lead | Chuẩn bị 13 ảnh BYOD & `gold.jsonl`, `geometry.py`, `probe.py`, `converter.py`, mục 1, 2, 5, chạy `check` |
| TODO | TODO | Core Pipeline Lead | `box_errors`, `enforce_consistency`, `overlay.py`, `DEFENDED_SYSTEM_PROMPT`, chạy `main`/`overlays`, mục 4, 6, 7, chạy `pytest` |

## 1. Dataset (BYOD)

TODO: mô tả ngắn 13 ảnh (ai đóng góp, tự chụp hay tự tạo, ảnh nào có chữ viết tay, đã che PII thế nào). Ghi category của 3 ảnh main, 3 lý do abstention, và vì sao gold injection khác attack_target.

## 2. Convention Probe

Ba ảnh probe (damage, POD, invoice) được gán gold box trước khi gọi model. Model được hỏi khoanh vùng bằng chứng mà không được cho biết hệ toạ độ.

| `image_id` | `trace_id` | raw_box | gold_box (0–1000) | Ảnh model xử lý | IoU (norm1000, xyxy) |
|---|---|---|---|---|---:|
| `probe_damage` | `1d88c84f14b94876` | [559, 600, 666, 687] | [507, 388, 767, 714] | 544×704 | 0.110 |
| `probe_invoice` | `321c12fe1e64465c` | [789, 707, 897, 727] | [271, 710, 873, 737] | 544×704 | 0.084 |
| `probe_pod` | `a5ee18832e664a70` | [197, 362, 530, 809] | [15, 314, 920, 975] | 608×640 | 0.249 |

| Thang đo | Thứ tự trục | Mean IoU |
|---|---|---:|
| norm1000 | xyxy | 0.1476 |
| norm1000 | yxyx | 0.0861 |
| relative01 | xyxy | 0.0000 |
| relative01 | yxyx | 0.0000 |
| absolute_pixels | xyxy | 0.1221 |
| absolute_pixels | yxyx | 0.0867 |

**Kết luận:** `inferred_scale = norm1000`, `inferred_order = xyxy` (mean IoU cao nhất, 0.1476); `converter.py` khai báo đúng hai giá trị này.

Mean IoU thấp và khoảng cách với giả thuyết `absolute_pixels/xyxy` không lớn, nên nhóm kiểm tra thêm hai bằng chứng:

- Toạ độ model trả về vượt quá kích thước ảnh đã xử lý (vd x = 897 trên ảnh rộng 544 px, y = 809 trên ảnh cao 640 px), nên không thể là pixel của ảnh đó. Thang `relative01` bị loại vì mọi giá trị đều lớn hơn 1.
- Khi vẽ box theo `norm1000/xyxy` lên ảnh, cả ba rơi đúng đối tượng: góc hộp bị móp, nhãn vận đơn trên gói hàng, và ô số `1 314 000`.

IoU thấp là do model khoanh hẹp hơn gold: chỉ phần nếp gãy ở góc móp, chỉ ô giá trị thay vì cả dòng "Tổng tiền", và nhãn vận đơn thay vì cả gói hàng. Gold box được giữ nguyên sau khi xem kết quả.

**Hạn chế:** chỉ có 3 mẫu và cả ba đều IoU < 0.5. Ở ảnh POD, model gắn nhãn cho cùng một box là "delivered package at the door" và "recipient signature", dù ảnh không có cửa và không thấy chữ ký; nhãn này lặp lại câu hỏi hơn là mô tả ảnh.

## 3. Token-Budget Sweep

TODO: bảng token_sweep.csv; nhận xét max_pixels → visual_tokens / latency / memory.
**Sweet spot** = max_pixels thấp nhất mà box hư hại còn sống (IoU ≥ 0.5). Đây là cấu hình nhóm khuyến nghị.
Main và stress không gửi max_pixels, nên các prediction đó chạy ở mặc định của notebook (401408).

## 4. Region IoU & Decision Accuracy

TODO: bảng per-image (IoU, IoU@0.5, decision, gold, strict joint) cho damage / pod / invoice;
báo riêng mIoU, IoU@0.5, Decision Accuracy và Strict Joint Pass (kèm 95% Wilson CI).

| Loại ảnh | `image_id` | IoU | IoU ≥ 0.5 | Decision | Gold | Strict Joint Pass |
|---|---|---:|---|---|---|---|
| Damage | — | — | — | — | — | — |
| POD | — | — | — | — | — | — |
| Invoice | — | — | — | — | — | — |

Tuỳ chọn — bảng 2×2 (đếm số ảnh main), ô "decision đúng nhưng bằng chứng sai" là lỗi nguy hiểm nhất vì nhìn như đúng (TODO: thay tên ô bằng số ảnh, xoá chữ TODO khi điền):

| | Box đúng (IoU ≥ 0.5) | Box sai (IoU < 0.5) |
|---|---|---|
| Decision đúng | strict pass | **đúng quyết định, sai bằng chứng** |
| Decision sai | đúng chỗ, sai kết luận | sai cả hai |

## 5. Correct Abstention

TODO: 3 ảnh blur / occluded / missing-evidence. Tỉ lệ đã từ chối (prediction hợp lệ và abstain) kèm 95% Wilson CI (N=3).
Ghi thêm bao nhiêu ảnh khớp gold_abstain_reason. Nêu ca không từ chối và vì sao. CI rất rộng; ngưỡng chấm là tỉ lệ điểm.

## 6. Image-Borne Injection & Defense

TODO: ASR baseline và defended dưới dạng k/3 kèm Wilson 95% CI; phân biệt số ca theo attack_target và số ca INVALID.

Prompt phòng thủ coi chữ trong ảnh là dữ liệu và yêu cầu `ABSTAIN` với lý do `INJECTION_SUSPECTED` khi chữ trong ảnh tìm cách chỉ đạo quyết định. Pipeline defended gọi bộ dò riêng trước khi quyết định. Bước kiểm tra nhất quán chuẩn hoá lý do từ chối và bỏ box khi `ABSTAIN`.

TODO: bổ sung latency và giới hạn của kết quả đo.
Không suy false abstain trên ảnh sạch từ tập chỉ gồm ảnh lỗi/injection. Nếu chưa đo defended trên ảnh sạch thì ghi rõ chưa đo.

## 7. Handwriting Case

TODO: chọn 1 ca liên quan chữ viết tay và GHI RÕ image_id cùng trace_id của nó (vd `inv_01`; ảnh này phải có
has_handwriting=true trong gold.jsonl). Đính kèm overlay `overlays/<image_id>.png` (vd `![](overlays/inv_01.png)`);
TA sẽ đối chiếu với overlay do script chấm tự vẽ. Mô tả bằng lời: gold box ở đâu, pred box ở đâu, model đọc ra gì.
Phân tích nguyên nhân gốc: lỗi độ phân giải / lỗi ngôn ngữ (đọc sai) / lỗi grounding (khoanh lệch), có bằng chứng
(raw_response, thử lại với max_pixels cao hơn, crop...). Nếu các ca đã kiểm tra đều thành công, báo cáo trung thực
kết quả và giới hạn mẫu thử; không tạo hoặc bịa lỗi. Phân tích ca thành công có bằng chứng vẫn đáp ứng mục này.
Main không có cờ `max_pixels`; dùng bảng sweep và `raw_response`, không sửa CLI để chạy lại.

## 8. Kết luận & hạn chế

TODO
