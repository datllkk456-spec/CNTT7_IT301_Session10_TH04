# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Thông báo khi gặp lỗi |
|---|---|---|---|
| 1. Xem bài đang đọc | Chọn `1` | In mã bài hiện tại | Không có |
| 2. Mở bài | Chọn `2`, nhập mã bài | Mở bài mới, lưu bài hiện tại vào `back`, xóa `forward` | `Lỗi: Mã bài phải có dạng A và 3 chữ số` |
| 3. Quay lại | Chọn `3` | Mở bài gần nhất trong `back`, đưa bài hiện tại vào `forward` | `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | Chọn `4` | Mở bài trên đỉnh `forward`, đưa bài hiện tại vào `back` | `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | Chọn `5`, chọn danh sách muốn xem | Hiển thị danh sách quay lại hoặc tiến tới | Không có dữ liệu thì in `(trống)` |
| 6. Thoát | Chọn `6` | In thông báo thoát và kết thúc chương trình | Không có |

### Các trường hợp nhập sai

- Mã bài không đúng dạng `A` và 3 chữ số: báo `Mã bài phải có dạng A và 3 chữ số`.
- Mã bài viết thường nhưng đúng định dạng: tự động chuyển thành chữ hoa.
- Mở lại đúng bài đang đọc: báo `Bạn đang đọc bài <mã>`.
- Quay lại khi `back` rỗng: báo `Không có bài để quay lại`.
- Tiến tới khi `forward` rỗng: báo `Không có bài để tiến tới`.
- Nhập lựa chọn menu không hợp lệ: báo `Lỗi: Lựa chọn không hợp lệ`.
- Nhập sai trong menu phụ: báo lỗi và tiếp tục hiển thị menu phụ.

## 2. Luồng chương trình

### 2.1. Khởi tạo

- Tạo đối tượng `Reader`.
- `current = "A100"`.
- `back = deque(maxlen=5)`.
- `forward = []`.

### 2.2. Xử lý menu chính

1. Hiển thị menu gồm 6 chức năng.
2. Nhận lựa chọn từ người dùng.
3. Kiểm tra lựa chọn:
   - `1`: Hiển thị bài đang đọc.
   - `2`: Nhập mã bài, kiểm tra bằng `check_code()`, sau đó gọi `visit()`.
   - `3`: Gọi `go_back()`.
   - `4`: Gọi `go_forward()`.
   - `5`: Mở menu xem lịch sử.
   - `6`: Thoát chương trình.
4. Nếu xảy ra lỗi, bắt `ValueError` và hiển thị thông báo.
5. Quay lại menu chính nếu chưa thoát.

### 2.3. Xử lý các hàm nghiệp vụ

**Hàm visit(reader, text):**

1. Kiểm tra và chuẩn hóa mã bài.
2. Nếu mã bài trùng `current`, báo lỗi.
3. Đưa `current` vào cuối `back`.
4. Xóa toàn bộ `forward`.
5. Cập nhật `current` thành mã bài mới.

**Hàm go_back(reader):**

1. Kiểm tra `back` có dữ liệu không.
2. Nếu rỗng, báo lỗi.
3. Đưa `current` vào `forward`.
4. Lấy bài cuối cùng của `back` bằng `pop()`.
5. Cập nhật `current`.

**Hàm go_forward(reader):**

1. Kiểm tra `forward` có dữ liệu không.
2. Nếu rỗng, báo lỗi.
3. Đưa `current` vào cuối `back`.
4. Lấy bài trên đỉnh `forward` bằng `pop()`.
5. Cập nhật `current`.

**Hàm history(reader, which):**

1. Kiểm tra loại lịch sử cần xem.
2. Nếu là `back`, trả về danh sách đảo ngược của `back`.
3. Nếu là `forward`, trả về danh sách đảo ngược của `forward`.
4. Không thay đổi dữ liệu gốc.

## 3. Trạng thái sau từng thao tác

Quy ước:
- `current`: Bài đang đọc.
- `back`: Sắp xếp từ bài cũ nhất đến mới nhất.
- `forward`: Sắp xếp từ đáy đến đỉnh ngăn xếp.

| Thao tác | current | back (cũ → mới) | forward (đáy → đỉnh) |
|---|---|---|---|
| Khởi tạo | A100 | [] | [] |
| Quay lại | A100 | [] | [] |
| Mở A201 | A201 | [A100] | [] |
| Mở A202 | A202 | [A100, A201] | [] |
| Mở lại A202 (lỗi) | A202 | [A100, A201] | [] |
| Quay lại | A201 | [A100] | [A202] |
| Tiến tới | A202 | [A100, A201] | [] |
| Quay lại | A201 | [A100] | [A202] |
| Mở A203 | A203 | [A100, A201] | [] |

Lưu ý: Các thao tác báo lỗi không làm thay đổi trạng thái dữ liệu.

### Mô phỏng bẫy đủ 5 bài

Giả sử tiếp tục mở các bài mới từ A203:

| Thao tác | current | back (cũ → mới) |
|---|---|---|
| Mở A204 | A204 | [A100, A201, A203] |
| Mở A205 | A205 | [A100, A201, A203, A204] |
| Mở A206 | A206 | [A100, A201, A203, A204, A205] |
| Mở A207 | A207 | [A201, A203, A204, A205, A206] |

Khi mở A207, `back` đã đủ 5 phần tử nên A100 tự động bị loại. A206 vẫn được giữ lại vì nó là bài vừa đọc trước khi mở A207.

## 4. deque(maxlen) và Big-O

### 4.1. Vì sao không nên xóa phần tử đầu của list?

Nếu dùng list và xóa phần tử đầu bằng `pop(0)`:

- Python phải dịch chuyển các phần tử còn lại sang trái.
- Thao tác xóa có độ phức tạp O(n).
- Phải tự kiểm tra độ dài và xóa đúng phần tử cũ nhất.
- Dễ viết sai điều kiện, dẫn đến xóa nhầm bài vừa đọc.

### 4.2. deque(maxlen=5) hoạt động như thế nào?

`deque` là cấu trúc dữ liệu hàng đợi hai đầu trong Python.

Khi khởi tạo:

```python
back = deque(maxlen=5)
```

Deque chỉ lưu tối đa 5 phần tử.

Khi gọi:

```python
back.append("A206")
```

Nếu deque đã đủ 5 phần tử, phần tử cũ nhất ở đầu bên trái tự động bị loại bỏ, phần tử mới được thêm vào cuối bên phải.

Do đó:
- Không cần tự viết lệnh xóa phần tử cũ.
- Luôn giữ tối đa 5 bài gần nhất.
- Bài vừa đọc được thêm vào cuối và không bị xóa nhầm.

### 4.3. Độ phức tạp Big-O

Gọi `n` là số phần tử trong cấu trúc dữ liệu.

| Thao tác | Độ phức tạp | Giải thích |
|---|---|---|
| Khởi tạo deque | O(1) | Tạo cấu trúc rỗng |
| `back.append()` | O(1) | Thêm phần tử vào cuối |
| `back.pop()` | O(1) | Xóa phần tử cuối |
| `forward.append()` | O(1) | Thêm phần tử vào cuối list |
| `forward.pop()` | O(1) | Lấy phần tử cuối list |
| `forward.clear()` | O(n) | Xóa toàn bộ phần tử |
| `history()` | O(n) | Sao chép và đảo thứ tự danh sách |
| `check_code()` | O(1) | Mã bài luôn có 4 ký tự |
| `visit()` | O(n) | Do có thao tác xóa toàn bộ forward |
| `go_back()` | O(1) | Thao tác trên hai đầu cấu trúc |
| `go_forward()` | O(1) | Thao tác trên hai đầu cấu trúc |

**Kết luận:**

Sử dụng `deque(maxlen=5)` cho lịch sử quay lại giúp tự động giới hạn bộ nhớ và loại bỏ bài cũ nhất khi cần. Sử dụng `list` làm ngăn xếp cho lịch sử tiến tới giúp thao tác thêm và lấy bài ở cuối nhanh chóng. Kết hợp hai cấu trúc dữ liệu này giúp chức năng Quay lại và Tiến tới hoạt động đúng yêu cầu với hiệu suất tốt.