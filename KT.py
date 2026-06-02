list_nv = []
index = 100
choice = ""

while True:
    print("""QUẢN LÍ NHÂN SỰ - STAFF MANAGER    
            1. Thêm nhân viên mới
            2. Danh sách nhân viên
            3. Tìm kiếm nhân viên
            4. Xóa nhân viên
            5. Thoát chương trình""")
    
    choice = input("Nhập vào lựa chọn: ").strip()
    
    match choice:
        case '1':
            index += 1
            
            while True:
                new_nv_name = input('Nhập vào tên nhân viên mới: ').strip()
                if not new_nv_name:
                    print('Không được bỏ trống!')
                else:
                    break

            while True:
                new_nv_salary = input('Nhập vào mức lương: ').strip()
                if not new_nv_salary:
                    print('Không được bỏ trống!')
                    continue
                
                try:
                    float_salary = float(new_nv_salary)
                    if float_salary <= 0:
                        print('Mức lương phải lớn hơn 0!')
                    else:
                        break
                except ValueError:
                    print('Mức lương phải là một số hợp lệ!')

            new_nv = {
                'ID': index,
                'TÊN NHÂN VIÊN': new_nv_name,
                'MỨC LƯƠNG': float_salary
            }

            list_nv.append(new_nv)
            print(f"Thêm nhân viên thành công! ID: {index}")
        
        case '2':
            print(' Hiển thị danh sách')

            if not list_nv:
                print('Chưa có nhân sự!')
                continue
            
            print(f"{'ID':<10}|{'TÊN':<20}|{'LƯƠNG':<10}")
            print("-" * 45)
            for key, value in enumerate(list_nv):
                print(f"{value['ID']:<10} {value['TÊN NHÂN VIÊN']:<20} {value['MỨC LƯƠNG']:<10}")
            
        case '3':
            print('Tìm kiếm theo ID')
            search_id = input('Nhập vào ID tìm kiếm: ').strip()

            found = False
            for idx, value in enumerate(list_nv):
                if str(value['ID']) == search_id:
                    found = list_nv[idx]
                    break
                    
            if not found:
                print(f"Không tìm thấy nhân viên có ID [{search_id}]!")
            else:
                print(found)

        case '4':
            print('Xóa nhân viên')
            delete_id = input('Nhập ID nhân viên cần xóa: ').strip()

            found = False
            for idx, value in enumerate(list_nv):
                if str(value['ID']) == delete_id:
                    del list_nv[idx]
                    print(f"Đã xóa nhân viên ID [{delete_id}] thành công!")
                    found = True
                    break
                    
            if not found:
                print("Không tìm thấy nhân viên để xóa!")

        case '5':
            print('Thoát chương trình!')
            break

        case _:
            print('Lựa chọn không hợp lệ! Vui lòng nhập (1-5)')