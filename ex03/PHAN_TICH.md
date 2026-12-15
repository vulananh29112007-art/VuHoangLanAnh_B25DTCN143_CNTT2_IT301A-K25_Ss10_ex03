# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem các mẫu in** | Không nhập (`templates`: `list[str]`) | In danh sách đánh số từ 1: `1. <mẫu 1>`, `2. <mẫu 2>`... | - Danh sách trống: `"Chưa có mẫu in nào."`. |
| **2. Thêm mẫu in** | `raw_text` (`str` độ dài 1–200 sau khi bỏ khoảng trắng hai đầu) | Thêm vào `templates` và in `"Đã thêm mẫu <số lượng>."`. | - Rỗng hoặc > 200 ký tự: `"Lỗi: Mẫu in phải có từ 1 đến 200 ký tự"`.<br>- Sai ngoặc hoặc nháy kép: `"Lỗi: <thông báo lỗi của check_template>"` và không thêm vào danh sách. |
| **3. Kiểm tra một mẫu** | `mode` (`str`: `"1"` hoặc `"2"`), `raw_text` (`str`) | - Cách `1`: `"Hợp lệ"` hoặc `"Không hợp lệ"`.<br>- Cách `2`: `"Hợp lệ"` hoặc dòng lỗi chi tiết kèm vị trí đếm từ 1. | - Chọn cách kiểm tra khác `"1"`, `"2"`: `"Lựa chọn không hợp lệ."`.<br>- Mẫu rỗng hoặc > 200 ký tự: `"Lỗi: Mẫu in phải có từ 1 đến 200 ký tự"`.<br>- Bẫy sai thứ tự `([)]`, lỗi đầu tiên `a)(`, nhiều ngoặc mở `{[(`, ngoặc trong nháy kép `"{" "}"`, nháy kép chưa đóng `"abc`: trả về đúng lỗi đầu tiên. |
| **Menu chính** | `choice` (`str`: `"1"`–`"4"`) | Điều hướng tới chức năng tương ứng; chọn `"4"` thoát chương trình. | - Nhập ngoài `"1"`–`"4"`: `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."`. |

## 2. Luồng chương trình

```text
1. Khởi tạo danh sách mẫu templates = make_templates() gồm 3 mẫu mặc định.
2. Lặp vô tận:
   - In menu chính (1..4) và nhận lựa chọn choice.
   - choice == "1": gọi view_templates(templates) để in từng mẫu theo thứ tự.
   - choice == "2": nhận chuỗi mẫu -> gọi add_template() -> bắt ValueError nếu sai độ dài hoặc lỗi cú pháp ngoặc/nháy kép.
   - choice == "3": hiện menu phụ (1: đúng/sai, 2: chi tiết lỗi) -> kiểm tra lựa chọn -> làm sạch bằng clean() và gọi is_balanced() hoặc check_template().
   - choice == "4": in "Đã lưu các mẫu in. Tạm biệt!" và thoát vòng lặp.
   - Lựa chọn sai: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4." và quay lại menu mà không dừng chương trình.