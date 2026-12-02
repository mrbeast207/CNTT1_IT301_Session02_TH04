Phân tích và thiết kế: TGDĐ Sales Board CLI

1. Input / Output

- Chức năng 1 (Xem bảng): chọn cách xem `1` theo thứ tự gốc, `2` xếp hạng giảm dần). In danh sách có STT, bằng nhau giữ thứ tự bảng; nếu bảng rỗng in `Chưa có nhân viên nào.`. Menu phụ sai in `Lựa chọn không hợp lệ.`.

- Chức năng 2 (Cập nhật nhân viên): chọn `1` cộng doanh số (nhập mã, doanh số thêm) -> in `Đã cập nhật: <định dạng>`; chọn `2` xóa nhân viên (nhập mã) -> in `Đã xóa <MÃ> - <Tên>. Còn <n> nhân viên.`. Mã không có báo `Lỗi: Không có nhân viên <MÃ>`, doanh số sai báo `Lỗi: Doanh số phải là số nguyên dương`, bảng giữ nguyên. Menu phụ sai in `Lựa chọn không hợp lệ.`.

- Chức năng 3 (Cao nhất và thấp nhất): không nhập gì, in hai dòng `Cao nhất: ...` và `Thấp nhất: ...`, bằng nhau lấy người đứng trước. Bảng rỗng in `Chưa có nhân viên nào.`.

- Chức năng 4 (Thống kê): chọn `1` nhập ngưỡng KPI -> in `Đạt KPI <ngưỡng> triệu: <đạt>/<tổng> nhân viên.` (ngưỡng sai báo `Lỗi: Ngưỡng KPI phải là số nguyên dương`); chọn `2` in `Doanh số trung bình: <x,y> triệu.` (bảng rỗng in `Chưa có nhân viên nào.`). Menu phụ sai in `Lựa chọn không hợp lệ.`.

- Chức năng 5 & Menu chính: chọn `5` in `Đã chốt bảng doanh số. Tạm biệt!` rồi thoát. Nhập menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại.

2. Luồng chương trình

Khởi tạo `staff = make_staff()`, lặp `while True`: in menu chính -> đọc lựa chọn -> nhánh `1..4` gọi menu phụ hoặc `best_and_worst` (bắt `ValueError` để in `Lỗi: ...` và không dừng chương trình) -> nhánh `5` in câu chốt rồi `break` -> chọn khác in báo lỗi menu chính và lặp lại.

 3. Xếp hạng: so sánh sort() và sorted()

- `list.sort()` sắp xếp tại chỗ nên đổi luôn thứ tự gốc của `staff` (dùng cho chấm công), bộ nhớ phụ là $O(1)$ hoặc $O(n)$ tùy cài đặt.

- `sorted(...)` trả về list mới nên giữ nguyên thứ tự gốc của `staff`, tốn thêm bộ nhớ phụ $O(n)$ cho danh sách kết quả/tạm.

- Mình chọn `sorted(staff, key=lambda s: -s[2])` vì yêu cầu bảng gốc không bị đổi thứ tự và sort ổn định của Python giữ nguyên thứ tự khi doanh số bằng nhau.

4. Cao nhất và thấp nhất trong một lượt

- Duyệt 1 vòng lặp qua `n` nhân viên, chỉ cập nhật khi lớn hơn hẳn hoặc nhỏ hơn hẳn nên bằng nhau sẽ lấy người đứng trước.

- Big-O thời gian là $O(n)$, bộ nhớ phụ là $O(1)$ (chỉ giữ 2 biến tham chiếu `best` và `worst`), nhanh và ít tốn bộ nhớ hơn cách sắp xếp rồi lấy đầu/cuối vốn tốn $O(n \log n)$ thời gian.

```[cite: 5, 6, 7]