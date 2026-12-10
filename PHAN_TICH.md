# Phân tích và thiết kế: soạn văn bản VNPT Smart Office

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem văn bản | Chọn `1` (str) | Các dòng dạng `<stt>\| <nội dung>` | Khi văn bản rỗng: `(văn bản trống)` |
| 2. Thêm dòng | Chọn `2`, nhập nội dung (str, 1–80 ký tự) | `Đã thêm dòng <n>.` | Trống hoặc > 80 ký tự (Bẫy 5): `Lỗi: Nội dung dòng phải có từ 1 đến 80 ký tự` |
| 3. Sửa dòng | Chọn `3`, nhập số dòng (str) và nội dung mới (str) | `Đã sửa dòng <i>.` | Văn bản rỗng (Bẫy 4): `Lỗi: Văn bản chưa có dòng nào`; sai số dòng: `Lỗi: Dòng phải từ 1 đến <n>`; sai nội dung: `Lỗi: Nội dung dòng phải có từ 1 đến 80 ký tự` |
| 4. Xóa dòng | Chọn `4`, nhập số dòng (str) | `Đã xóa dòng <i>.` | Văn bản rỗng: `Lỗi: Văn bản chưa có dòng nào`; sai số dòng: `Lỗi: Dòng phải từ 1 đến <n>` |
| 5. Hoàn tác | Chọn `5` (str) | `Đã hoàn tác: <mô tả>.` (Bẫy 2) | Không còn thao tác: `Lỗi: Không có thao tác để hoàn tác` |
| 6. Làm lại | Chọn `6` (str) | `Đã làm lại: <mô tả>.` | Không còn thao tác (hoặc vừa có thao tác mới, Bẫy 3): `Lỗi: Không có thao tác để làm lại` |
| 7. Đo so sánh | Chọn `7` (str) | Bảng `n \| bản cũ (ms) \| bản mới (ms)` cho `n = 500, 1000, 2000` | Không có |
| 8. Thoát | Chọn `8` (str) | `Đã lưu văn bản. Tạm biệt!` | Không có |
| Menu chính sai | Chuỗi khác `1`–`8` | Không có | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 8.` |

## 2. Phân tích `SlowEditor`

| Thao tác | Số phần tử bị chép (văn bản n dòng) | Bộ nhớ giữ lại |
|---|---|---|
| `add_line` | $n$ phần tử (chép toàn bộ list cũ sang bản chụp mới) | Thêm 1 bản chụp kích thước $n + 1$ |
| `edit_line` | $n$ phần tử | Thêm 1 bản chụp kích thước $n$ |
| `delete_line` | $n$ phần tử | Thêm 1 bản chụp kích thước $n - 1$ |
| `undo` / `redo` | $0$ (chỉ dịch con trỏ `_at`) | Không tăng thêm |

- Sau $m$ thao tác trên văn bản $n$ dòng: giữ $m + 1$ bản chụp, tổng bộ nhớ $O(m \cdot n)$.
- Tổng cho `workload(n)` (thêm $n$ dòng, sửa $n$ dòng, hoàn tác $n$, làm lại $n/2$):
  - Số phần tử chép: $\sum_{k=0}^{n-1} k + n \cdot n \approx \frac{3}{2} n^2$ -> Thời gian $O(n^2)$, Bộ nhớ $O(n^2)$.

## 3. Thiết kế `FastEditor` và số đo

- **Cấu trúc:** Dùng 1 list `_lines` lưu văn bản hiện tại và 2 ngăn xếp `_undo_stack`, `_redo_stack` lưu mô tả tối thiểu của từng thao tác `(op, idx, old_text, new_text, desc)`:
  - `add_line`: lưu `("add", idx, None, clean_text, desc)` -> hoàn tác bằng `pop()`.
  - `edit_line`: lưu `("edit", idx, old_text, clean_text, desc)` -> hoàn tác bằng gán lại `_lines[idx] = old_text`.
  - `delete_line`: lưu `("delete", idx, old_text, None, desc)` -> hoàn tác bằng `insert(idx, old_text)`.
  - Mọi thao tác mới đều xóa `_redo_stack`.
- **Độ phức tạp:** `add_line`, `edit_line`, `undo`, `redo` đều $O(1)$ (riêng `delete_line` và hoàn tác `delete` là $O(n)$ do `pop(idx)`/`insert(idx)` trên list, không chép toàn bộ văn bản ở mọi thao tác); bộ nhớ $O(n + m)$.

Phiên bản Python, máy đo: Python 3.11.9 (64-bit, Windows).

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 9.0 | 2.1 |
| 1.000 | 41.9 | 5.2 |
| 2.000 | 128.8 | 5.4 |

## Nghiên cứu mở rộng

### Memento và Command

- **Memento (Lưu trạng thái):** Lưu bản chụp toàn bộ trạng thái sau mỗi thao tác (như `SlowEditor`). Ưu điểm: cài đặt đơn giản, dễ hoàn tác nhiều bước phức tạp. Nhược điểm: tốn bộ nhớ và thời gian chép $O(n)$ mỗi lần sửa khi dữ liệu lớn.
- **Command (Lưu thao tác):** Đóng gói mỗi thao tác thành đối tượng/bản ghi kèm cách đảo ngược (như `FastEditor`). Ưu điểm: chỉ tốn $O(1)$ bộ nhớ cho mỗi thao tác, rất nhanh. Nhược điểm: logic đảo ngược cho từng loại thao tác phức tạp hơn.
- **Thực tế:** Các trình soạn văn bản thật (như VS Code, Word) thường dùng **Command** cho từng thao tác nhỏ, kết hợp **Memento** định kỳ (checkpoint) hoặc cấu trúc dữ liệu chuyên dụng (Piece Table, Rope) để vừa nhanh vừa tiết kiệm bộ nhớ.

### Kết quả `nghien_cuu.py`

| n | `SlowEditor` peak (KB) | `FastEditor` peak (KB) |
|---|---|---|
| 1.000 | 12839.5 | 581.0 |
| 2.000 | 49985.9 | 1026.5 |

Nhận xét: Khi $n$ tăng gấp đôi (1.000 -> 2.000), bộ nhớ đỉnh của `SlowEditor` tăng gần 4 lần ($O(n^2)$), trong khi `FastEditor` chỉ tăng khoảng 2 lần ($O(n)$).

### Nguồn đã đọc

1. Refactoring.Guru — *Memento Design Pattern* & *Command Design Pattern* (https://refactoring.guru/design-patterns)
2. Python `tracemalloc` documentation (https://docs.python.org/3/library/tracemalloc.html)
