
"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in Lỗi."""
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                # Xem bài hiện tại
                print(f"Đang đọc: {reader.current}")

            elif choice == "2":
                # Nhập mã và mở bài mới
                text = input("Mã bài: ")
                code = visit(reader, text)
                print(f"Đang đọc: {code}")

            elif choice == "3":
                # Quay lại bài trước
                code = go_back(reader)
                print(f"Đang đọc: {code}")

            elif choice == "4":
                # Tiến tới bài vừa rời đi
                code = go_forward(reader)
                print(f"Đang đọc: {code}")

            elif choice == "5":
                # Menu phụ xem lịch sử
                while True:
                    print()
                    print("===== XEM LỊCH SỬ =====")
                    print("1. Danh sách quay lại")
                    print("2. Danh sách tiến tới")
                    print("3. Quay về menu chính")

                    sub_choice = input("Chọn chức năng (1-3): ").strip()

                    try:
                        if sub_choice == "1":
                            items = history(reader, "back")
                            if items:
                                print("Danh sách quay lại:")
                                for item in items:
                                    print(item)
                            else:
                                print("(trống)")

                        elif sub_choice == "2":
                            items = history(reader, "forward")
                            if items:
                                print("Danh sách tiến tới:")
                                for item in items:
                                    print(item)
                            else:
                                print("(trống)")

                        elif sub_choice == "3":
                            break

                        else:
                            print("Lỗi: Lựa chọn không hợp lệ")

                    except ValueError as error:
                        print(f"Lỗi: {error}")

            elif choice == "6":
                print("Đã thoát chương trình")
                break

            else:
                print("Lỗi: Lựa chọn không hợp lệ")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
