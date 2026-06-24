from students import Student

class StudentManager:
    def __init__(self):
    
        self.students = [] 

    def is_id_existed(self, student_id):
      
        for s in self.students:
            if s.id == student_id:
                return True
        return False

    def show_all(self):

        if not self.students:
            print("Danh sách sinh viên đang rỗng!") 
            return

        print("\n" + "="*85)
        print(f"{'Mã SV':<10} | {'Họ và tên':<25} | {'Lý thuyết':<10} | {'Thực hành':<10} | {'Bài tập':<10} | {'Tổng kết':<10} | {'Học lực'}")
        print("-" * 85)
        for s in self.students:
            print(f"{s.id:<10} | {s.name:<25} | {s.theory_score:<10.2f} | {s.practice_score:<10.2f} | {s.assignment_score:<10.2f} | {s.average_score:<10.2f} | {s.academic_type}")
        print("="*85 + "\n")

    def add_student(self, student_id, name, theory, practice, assignment):

        new_student = Student(student_id, name, theory, practice, assignment) 
        self.students.append(new_student) 
        print("Thêm sinh viên thành công!") 

    def update_student(self, student_id, new_theory, new_practice, new_assignment):
       
        for s in self.students:
            if s.id == student_id:
                s.theory_score = new_theory 
                s.practice_score = new_practice 
                s.assignment_score = new_assignment 
                
               
                s.calculate_average() 
                s.classify_academic() 
                print("Cập nhật điểm sinh viên thành công!") 
                return
        print("Không tìm thấy sinh viên cần cập nhật!")

    def delete_student(self, student_id):
         
        for s in self.students:
            if s.id == student_id:
                while True:
                    confirm = input("Bạn có chắc muốn xóa sinh viên này không? (Y/N): ").strip().lower() 
                    if confirm == 'y':
                        self.students.remove(s) 
                        print("Xóa sinh viên thành công!") 
                        return
                    elif confirm == 'n':
                        print("Đã hủy thao tác xóa!") 
                        return
                    else:
                        print("Lựa chọn không hợp lệ. Vui lòng nhập lại!") 
        print("Không tìm thấy sinh viên cần xóa!") 

    def search_student(self, keyword):
        
        found_students = []
        for s in self.students:
            if keyword.lower() in s.name.lower(): 
             found_students.append(s)
                
        if not found_students:
            print("Không tìm thấy sinh viên phù hợp!") 
            return

        print(f"\nKết quả tìm kiếm cho từ khóa '{keyword}':")
        print("="*85)
        print(f"{'Mã SV':<10} | {'Họ và tên':<25} | {'Lý thuyết':<10} | {'Thực hành':<10} | {'Bài tập':<10} | {'Tổng kết':<10} | {'Học lực'}")
        print("-" * 85)
        for s in found_students:
            print(f"{s.id:<10} | {s.name:<25} | {s.theory_score:<10.2f} | {s.practice_score:<10.2f} | {s.assignment_score:<10.2f} | {s.average_score:<10.2f} | {s.academic_type}")
        print("="*85 + "\n")