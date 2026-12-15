"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def view_templates(templates):
    """Chức năng 1: hiển thị danh sách mẫu in hiện có."""
    if not templates:
        print("Chưa có mẫu in nào.")
        return
    for idx, tpl in enumerate(templates, start=1):
        print(f"{idx}. {tpl}")


def handle_add_template(templates):
    """Chức năng 2: nhập và thêm mẫu in mới nếu hợp lệ."""
    raw_text = input("Mẫu in: ")
    try:
        add_template(templates, raw_text)
        print(f"Đã thêm mẫu {len(templates)}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_check_template():
    """Chức năng 3: menu phụ kiểm tra nhanh đúng/sai hoặc xem chi tiết lỗi."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    raw_text = input("Mẫu in: ")
    try:
        cleaned = clean(raw_text)
        if mode == "1":
            print("Hợp lệ" if is_balanced(cleaned) else "Không hợp lệ")
        else:
            error = check_template(cleaned)
            print("Hợp lệ" if error is None else error)
    except ValueError as err:
        print(f"Lỗi: {err}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            view_templates(templates)
        elif choice == "2":
            handle_add_template(templates)
        elif choice == "3":
            handle_check_template()
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()