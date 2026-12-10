"""Chương trình menu dòng lệnh soạn văn bản VNPT Smart Office. Chạy: python main.py"""
from soan_van_ban import FastEditor, make_editor, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNPT SMART OFFICE - SOẠN VĂN BẢN =====")
    print("1. Xem văn bản")
    print("2. Thêm dòng")
    print("3. Sửa dòng")
    print("4. Xóa dòng")
    print("5. Hoàn tác")
    print("6. Làm lại")
    print("7. Đo bản cũ và bản mới")
    print("8. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-8; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    editor = make_editor(FastEditor)
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-8): ").strip()
        if choice == "1":
            lines = editor.lines()
            if not lines:
                print("(văn bản trống)")
            else:
                for idx, line in enumerate(lines, 1):
                    print(f"{idx}| {line}")
        elif choice == "2":
            text = input("Nội dung dòng: ")
            try:
                desc = editor.add_line(text)
                print(f"Đã {desc}.")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "3":
            index_text = input("Dòng số: ")
            text = input("Nội dung mới: ")
            try:
                desc = editor.edit_line(index_text, text)
                print(f"Đã {desc}.")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "4":
            index_text = input("Dòng số: ")
            try:
                desc = editor.delete_line(index_text)
                print(f"Đã {desc}.")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "5":
            try:
                desc = editor.undo()
                print(f"Đã hoàn tác: {desc}.")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "6":
            try:
                desc = editor.redo()
                print(f"Đã làm lại: {desc}.")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "7":
            print("n | bản cũ (ms) | bản mới (ms)")
            for n, ms_old, ms_new in benchmark(SIZES):
                print(f"{n} | {ms_old:.1f} | {ms_new:.1f}")
        elif choice == "8":
            print("Đã lưu văn bản. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 8.")


if __name__ == "__main__":
    main()
