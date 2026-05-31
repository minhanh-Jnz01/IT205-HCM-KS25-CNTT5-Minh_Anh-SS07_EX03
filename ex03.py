
# Phân tích Input/Output
# Input:
# - Người dùng nhập lựa chọn menu từ 1 đến 4.
# - Người dùng nhập mã nhân viên cần tìm.

# Output:
# - Hiển thị dữ liệu gốc.
# - Hiển thị danh sách nhân viên đã chuẩn hóa.
# - Hiển thị thông tin nhân viên được tìm thấy.
# - Thông báo không tìm thấy nhân viên.
# - Thông báo thoát chương trình.\

# Đề xuất giải pháp
# - Dùng while True để hiển thị menu liên tục.
# - Dùng match-case để xử lý từng chức năng.
# - Dùng split("|") để tách từng nhân viên.
# - Dùng split(";") để tách các thông tin của nhân viên.
# - Dùng strip() để xóa khoảng trắng thừa.
# - Dùng upper() để chuẩn hóa ID và phòng ban.
# - Dùng title() để chuẩn hóa họ tên.
# - Dùng replace("-", "") để xóa dấu gạch ngang trong số điện thoại.
# - Dùng isdigit() để kiểm tra số điện thoại hợp lệ.
# - Dùng vòng lặp for để duyệt từng nhân viên.
# - Nếu tìm thấy mã nhân viên thì in thông tin, ngược lại thông báo không tìm thấy

while True: 
    print("""=== HỆ THỐNG QUẢN LÝ NHÂN SỰ ===
        1. Hiển thị chuỗi dữ liệu gốc
        2. Chuẩn hóa du lieu và in báo cáo
        3. Tìm kiem nhan vien theo ma ID
        4. Thoat chưong trình""")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ")
    choice = int(choice)
    raw_data = " eMP-001; nguyen van a ;0987654321; sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT"

    match choice:
        case 1:
            print(raw_data)
        case 2: 
            employees = raw_data.split("|")

            print(f"\n{'ID':<10}{'HỌ TÊN':<25}{'SĐT':<15}{'PHÒNG BAN':<10}")

            for emp in employees:
                parts = emp.split(";")

                emp_id = parts[0].strip().upper()
                name = parts[1].strip().title()
                phone = parts[2].strip()
                dept = parts[3].strip().upper()

                phone = phone.replace("-", "")

                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                print(f"{emp_id:<10}{name:<25}{phone:<15}{dept:<10}")
        case 3:
            search_id = input("Nhập mã nhân viên cần tìm: ")
            search_id = search_id.strip().upper()

            found = False

            employees = raw_data.split("|")

            for emp in employees:
                parts = emp.split(";")

                emp_id = parts[0].strip().upper()
                name = parts[1].strip().title()
                phone = parts[2].strip()
                dept = parts[3].strip().upper()

                if emp_id == search_id:
                    print("\n=== THÔNG TIN NHÂN VIÊN ===")
                    print("ID:", emp_id)
                    print("Họ tên:", name)
                    print("SĐT:", phone)
                    print("Phòng ban:", dept)
                    found = True
                    break

            if not found:
                print("Không tìm thấy nhân viên")
        
        case 4:
            print("Thoát chương trình!")
            break
        case _:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")