# PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP1. Phân tích Input / OutputDữ liệu đầu vào (Input):choice: Lựa chọn tính năng từ menu (str).num_branches: Số lượng chi nhánh cần nhập liệu, kiểu số nguyên dương (int).num_classes: Số lượng lớp học của một chi nhánh cụ thể, kiểu số nguyên dương (int).student_count: Số lượng học viên của một lớp học, kiểu số nguyên không âm (int).Dữ liệu đầu ra (Output):Giao diện Menu CLI tương tác, điều hướng liên tục.Bảng hoặc danh sách thống kê chi tiết: Tổng số học viên mỗi chi nhánh, tên chi nhánh đứng đầu về quy mô, danh sách các lớp cần hỗ trợ (sĩ số $< 10$).Bảng hướng dẫn sử dụng hệ thống trực quan.2. Đề xuất giải pháp kỹ thuậtCấu trúc lưu trữ dữ liệu: Để hệ thống hoạt động thực tế và có chiều sâu, chúng ta sẽ sử dụng cấu trúc Dictionary lồng Dictionary để quản lý cấu trúc phân cấp: Chi nhánh -> Lớp học -> Sĩ số.Ví dụ: {"Chi nhánh 1": {"Lớp 1": 25, "Lớp 2": 8}}Xử lý cấu trúc lặp:Sử dụng vòng lặp while True ở ngoài cùng để duy trì menu chương trình chạy liên tục cho đến khi người dùng chủ động chọn Thoát (Chức năng 3).Sử dụng vòng lặp for lồng nhau để duyệt nhập liệu: Vòng lặp ngoài duyệt qua danh sách chi nhánh, vòng lặp trong duyệt qua danh sách lớp của chi nhánh đó.Kiểm soát bẫy dữ liệu (Edge Cases):Bẫy 1 (Số học viên âm): Ép người dùng nhập lại tại chỗ bằng vòng lặp while True kết hợp phương thức .isdigit() (phương thức này trả về False nếu chuỗi chứa dấu trừ - hoặc chữ cái).Bẫy 2 (Lựa chọn menu sai): Dùng cấu trúc rẽ nhánh if - elif - else. Nhánh else cuối cùng sẽ bắt trọn các ký tự lạ hoặc số nằm ngoài phạm vi 1-3 và phát cảnh báo yêu cầu nhập lại mà không làm crash chương trình.Bẫy 3 (Không có lớp nào < 10 học viên): Sử dụng một biến cờ hiệu (flag) dạng Boolean hoặc một danh sách tạm thời để gom các lớp dưới 10 học viên. Nếu danh sách này rỗng sau khi duyệt xong, hệ thống sẽ in thông báo: "Không có lớp nào dưới 10 học viên".
branch_data_store = {}

while True:
   
    print("\n===== RIKKEI EDUCATION - THỐNG KÊ HỌC VIÊN =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hiển thị hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    print("=================================================")
    
    choice = input("Nhập lựa chọn của bạn (1-3): ").strip()
    
    if choice == "1":
        
        branch_data_store.clear()
        
        
        while True:
            num_branches_str = input("\nNhập số lượng chi nhánh: ").strip()
            if num_branches_str.isdigit() and int(num_branches_str) > 0:
                num_branches = int(num_branches_str)
                break
            print("[Lỗi] Số lượng chi nhánh phải là số nguyên dương lớn hơn 0!")

      
        for b_idx in range(1, num_branches + 1):
            branch_name = f"Chi nhánh {b_idx}"
            branch_data_store[branch_name] = {}
            print(f"\n--- Nhập dữ liệu cho [{branch_name}] ---")
            
         
            while True:
                num_classes_str = input(f" Nhập số lớp học của {branch_name}: ").strip()
                if num_classes_str.isdigit() and int(num_classes_str) > 0:
                    num_classes = int(num_classes_str)
                    break
                print("[Lỗi] Số lớp học phải là số nguyên dương lớn hơn 0!")
                
           
            for c_idx in range(1, num_classes + 1):
                class_name = f"Lớp {c_idx}"
                
                # Bẫy 1: Xử lý nhập số học viên âm hoặc ký tự lạ
                while True:
                    student_count_str = input(f"   + Nhập số học viên của {class_name}: ").strip()
                    if student_count_str.isdigit():  
                        student_count = int(student_count_str)
                        break
                    print("   [Cảnh báo] Số học viên không hợp lệ. Vui lòng nhập lại số nguyên không âm.")
                
              
                branch_data_store[branch_name][class_name] = student_count

      
        print("\n" + "="*20 + " BÁO CÁO THỐNG KÊ HỌC VIÊN " + "="*20)
        
        max_students = -1
        top_branch = ""
        low_enrollment_classes = [] 
        
      
        for branch, classes in branch_data_store.items():
            total_branch_students = sum(classes.values())
            print(f"• {branch}: Có tổng cộng {total_branch_students} học viên đi học.")
            
            
            if total_branch_students > max_students:
                max_students = total_branch_students
                top_branch = branch
                
         
            for class_name, count in classes.items():
                if count < 10:
                    low_enrollment_classes.append(f"{branch} - {class_name} ({count} học viên)")

        print("-" * 67)
    
        if top_branch:
            print(f"🏆 Chi nhánh có tổng số học viên cao nhất: {top_branch} ({max_students} học viên)")
        
     
        print("\n📢 DANH SÁCH LỚP SĨ SỐ THẤP ĐANG CẦN HỖ TRỢ (DƯỚI 10 HỌC VIÊN):")
        if low_enrollment_classes:
            for low_class in low_enrollment_classes:
                print(f"  [!] {low_class}")
        else:
            print("  [✓] Tuyệt vời! Không có lớp nào dưới 10 học viên.")
        print("=" * 67)

    elif choice == "2":
      
        print("\n" + "*"*20 + " HƯỚNG DẪN SỬ DỤNG " + "*"*20)
        print("1. Quy trình nhập dữ liệu:")
        print("   Khai báo Số chi nhánh -> Số lớp mỗi chi nhánh -> Sĩ số từng lớp.")
        print("2. Quy tắc nghiệp vụ phân loại hệ thống:")
        print("   - Sĩ số hợp lệ: Phải là số nguyên lớn hơn hoặc bằng 0.")
        print("   - Cảnh báo sĩ số thấp: Hệ thống tự quét và gom nhóm các lớp < 10 học viên.")
        print("   - Đánh giá xếp hạng: Tự động tính tổng và tìm chi nhánh dẫn đầu quy mô.")
        print("*" * 59)
        
    elif choice == "3":
     
        print("\nThoát chương trình. Hệ thống thống kê Rikkei Education xin chào tạm biệt!")
        break
        
    else:
       
        print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số trong phạm vi từ 1 đến 3!")