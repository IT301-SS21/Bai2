# Phân tích lỗi `insert_position` và `orders_of` — IT301 Session 19 Ex07

## 1. Chạy tay `insert_position(keys, "KH03")` (mã cũ)
`keys = ["KH01", "KH03", "KH03", "KH03", "KH05", "KH07", "KH07"]` (`len = 7`).

| Vòng | `lo` | `hi` | `mid` | `keys[mid]` | `ket_qua` | Quyết định |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | 0 | 6 | 3 | `"KH03"` | 7 | `keys[mid] == target` -> trả về `3` ngay |

- **Kết quả mã cũ:** `3`
- **Kết quả đúng:** `1`

## 2. Dòng lỗi làm `KH03` thiếu hai đơn, trái bước nào, vì sao `KH01` vẫn đúng?
- **Dòng gây lỗi:** `if keys[mid] == target: return mid`
- **Trái giải thuật:** Bước B3 của đặc tả vị trí chèn không dừng khi bằng nhau; phải ghi `ket_qua = mid` rồi tiếp tục thu hẹp sang trái (`hi = mid - 1`) để tìm chỉ số đầu tiên.
- **Vì sao `KH01` vẫn đúng:** `"KH01"` chỉ xuất hiện 1 lần tại chỉ số `0`, nên dừng sớm tại `0` vẫn trùng với vị trí chèn đầu tiên.

## 3. Chạy tay `orders_of(orders, "KH07")` (mã cũ)
`keys = ["KH01", "KH03", "KH03", "KH03", "KH05", "KH07", "KH07"]` (`len = 7`).
Mã cũ có `insert_position` trả `5`.
- Vòng 1: `i = 5`, `keys[5] = "KH07"` -> append `"GH10160"`, `i = 6`
- Vòng 2: `i = 6`, `keys[6] = "KH07"` -> append `"GH10194"`, `i = 7`
- Vòng 3: `i = 7` -> đánh giá `keys[7] == "KH07"` gây **`IndexError: list index out of range`**.

## 4. Vì sao `IndexError` chỉ xảy ra với khách ở cuối list? Điều kiện `while` đúng & thứ tự hai vế
- Khi khách có đơn ở cuối list, sau khi đọc hết các đơn cuối cùng, `i` tăng lên bằng `len(keys)` (`7`).
- **Điều kiện đúng:** `while i < len(keys) and keys[i] == customer:`
- **Thứ tự hai vế:** Nhờ short-circuit evaluation của `and`, `i < len(keys)` phải đứng trước để chặn `keys[i]` khi `i == len(keys)`.

## 5. Chạy tay `insert_position(keys, "KH03")` (bản đã sửa)
| Vòng | `lo` | `hi` | `mid` | `keys[mid]` | `ket_qua` | Quyết định |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | 0 | 6 | 3 | `"KH03"` | 3 | `>= "KH03"` -> `ket_qua = 3`, `hi = 2` |
| 2 | 0 | 2 | 1 | `"KH03"` | 1 | `>= "KH03"` -> `ket_qua = 1`, `hi = 0` |
| 3 | 0 | 0 | 0 | `"KH01"` | 1 | `< "KH03"` -> `lo = 1` |

Vòng lặp kết thúc (`lo = 1 > hi = 0`), trả về `ket_qua = 1`.

## 6. Số bước của `orders_of` sau khi sửa so với duyệt cả list
- Tìm kiếm nhị phân tốn $O(\log n)$ bước, đi sang phải lấy `k` đơn tốn $O(k)$ bước -> tổng $O(\log n + k)$ bước (tính cả bước tạo `keys` là $O(n)$ nếu không có sẵn chỉ mục).

## 7. Đếm số đơn của khách bằng hai lần tìm nhị phân
- Dùng **lower bound** và **upper bound**, công thức: `count = upper_bound - lower_bound`.

## 8. Năm bộ dữ liệu kiểm thử
| STT | Nhóm bộ test | `orders` | `customer` | Mong đợi | Kết quả thật (sau sửa) |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | List rỗng | `[]` | `"KH01"` | `[]` | `[]` |
| 2 | Khách nhỏ hơn mọi mã | `[("KH03", "GH10047"), ("KH05", "GH10113")]` | `"KH01"` | `[]` | `[]` |
| 3 | Khách lớn hơn mọi mã | `[("KH01", "GH10021"), ("KH03", "GH10047")]` | `"KH09"` | `[]` | `[]` |
| 4 | Nhiều đơn ở giữa | `orders` (kịch bản) | `"KH03"` | `['GH10047', 'GH10052', 'GH10088']` | `['GH10047', 'GH10052', 'GH10088']` |
| 5 | Nhiều đơn ở cuối | `orders` (kịch bản) | `"KH07"` | `['GH10160', 'GH10194']` | `['GH10160', 'GH10194']` |
