from student_manager import StudentManager


def print_menu():
    print("========== MENU SYSTEM ==========")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm sinh viên mới")
    print("3. Cập nhật điểm sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Thoát")
    print("=================================")


def get_valid_score(prompt):
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 10:
                return score
            else:
                print("Lỗi: Điểm phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Lỗi: Định dạng điểm không hợp lệ! Vui lòng nhập số thực.")


def main():
    manager = StudentManager()

    while True:
        print_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            manager.show_all()

        elif choice == "2":
            print("\n--- THÊM SINH VIÊN MỚI ---")

            while True:
                student_id = input("Nhập mã sinh viên: ").strip()
                if not student_id:
                    print("Lỗi: Mã sinh viên không được rỗng!")
                elif manager.is_id_existed(student_id):
                    print("Lỗi: Mã sinh viên đã tồn tại trên hệ thống!")
                else:
                    break

            while True:
                name = input("Nhập họ tên sinh viên: ").strip()
                if not name:
                    print("Lỗi: Họ tên sinh viên không được rỗng!")
                else:
                    break

            theory = get_valid_score("Nhập điểm lý thuyết: ")
            practice = get_valid_score("Nhập điểm thực hành: ")
            assignment = get_valid_score("Nhập điểm bài tập: ")

            manager.add_student(student_id, name, theory, practice, assignment)

        elif choice == "3":
            print("\n--- CẬP NHẬT ĐIỂM SINH VIÊN ---")
            student_id = input("Nhập mã sinh viên cần cập nhật: ").strip()

            if not manager.is_id_existed(student_id):
                print("Không tìm thấy sinh viên cần cập nhật!")
            else:
                theory = get_valid_score("Nhập điểm lý thuyết mới: ")
                practice = get_valid_score("Nhập điểm thực hành mới: ")
                assignment = get_valid_score("Nhập điểm bài tập mới: ")
                manager.update_student(student_id, theory, practice, assignment)

        elif choice == "4":
            print("\n--- XÓA SINH VIÊN ---")
            student_id = input("Nhập mã sinh viên cần xóa: ").strip()
            manager.delete_student(student_id)

        elif choice == "5":
            print("\n--- TÌM KIẾM SINH VIÊN ---")
            keyword = input("Nhập từ khóa tìm kiếm (tên): ").strip()
            if not keyword:
                print("Lỗi: Vui lòng nhập từ khóa để tìm kiếm!")
            else:
                manager.search_student(keyword)

        elif choice == "6":

            print("\n Cảm ơn bạn đã sử dụng hệ thống của mình nhé ! Tạm biệt BYE BYE")
            break

        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 6.\n")


if __name__ == "__main__":
    main()
