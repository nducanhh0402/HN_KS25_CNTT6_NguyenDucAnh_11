product=[
    {
        'id':'TS001',
        'San_pham': 'May tinh Dell XPS 15',
        'nguoi_phong': 'Phòng Công Nghệ',
        'gia_mua_ban_dau':35000000,
        'so_nam_sd':5,
        'so_nam_thuc_te':2,
        'gia_tri_con_lai':21000000,
        'trang_thai':'Khấu hao nhanh'
    },
    {
        'id':'TS002',
        'San_pham': 'May tinh Dell XPS 16',
        'nguoi_phong': 'Phòng Công Nghệ',
        'gia_mua_ban_dau':35000000,
        'so_nam_sd':5,
        'so_nam_thuc_te':2,
        'gia_tri_con_lai':21000000,
        'trang_thai':'Khấu hao nhanh'
    }
]

def show_product(products):
    print(f"{'Mã TS':<7} | {'Tên tài sản':<25} | {'Người sử dụng':<25} | {'Nguyên giá':<15} | {'Năm hữu ích':<15} | {'Năm đã khấu hao':<15} | {'Giá trị còn lại':<15} | {'Trạng thái':<20}")
    for i in products:
        print(f"{i['id']:<7} | {i['San_pham']:<25} | {i['nguoi_phong']:<25} | {i['gia_mua_ban_dau']:<15} | {i['so_nam_sd']:<15} | {i['so_nam_thuc_te']:<15} | {i['gia_tri_con_lai']:<15} | {i['trang_thai']:<20}")

def add_product(products):
    new_product = {}
    new_product['id'] = input('Nhập mã TS mới: ')
    new_product['San_pham'] = input('Nhập tên tài sản: ').strip()
    new_product['nguoi_phong'] = input('Nhập phòng ban sử dụng: ').strip()
    new_product['gia_mua_ban_dau'] = float(input('Nhập nguyên giá: '))
    new_product['so_nam_sd'] = int(input('Nhập năm hữu ích: '))
    new_product['so_nam_thuc_te'] = int(input('Nhập năm đã khấu hao: '))
    new_product['gia_tri_con_lai'] = float(input('Nhập giá trị còn lại: '))
    products.append(new_product)

def update_time(products):
    id = input('Nhập mã TS cần cập nhật: ')
    for i in products:
        if i['id'] == id:
            new_time = int(input('Nhập số năm đã khấu hao mới: '))
            i['so_nam_thuc_te'] = new_time
            print('Cập nhật thành công')
            return
    print('Không tìm thấy tài sản với mã TS đã nhập')

def delete_product(products):
    id = input('Nhập mã TS cần xóa: ').strip()
    for i in products:
        if i['id'] == id:
            confirm = input('Bạn có chắc muốn xóa tài sản này khỏi danh mục không? (Y/N): ').strip().upper()
            if confirm == 'Y':
                products.remove(i)
                print('Xóa thành công')
            else:
                print('Đã hủy thao tác xóa')
            return  
    print('Không tìm thấy tài sản với mã TS đã nhập')

def search_product(products):   
    keyword = input('Nhập từ khóa tìm kiếm (mã TS hoặc tên tài sản): ').strip().lower()
    a = []
    for i in products:
        if keyword in i['id'].lower() or keyword in i['San_pham'].lower():
            a.append(i)
    if a:
        show_product(a)
    else:
        print('Không tìm thấy tài sản nào phù hợp với từ khóa đã nhập')


def thong_ke_trang_thai(products):
    count_khau_hao_nhanh = 0
    count_dang_khau_hao = 0
    count_da_khau_hao_het = 0
    for i in products:
        if i['trang_thai'] == 'Khấu hao nhanh':
            count_khau_hao_nhanh += 1
        elif i['trang_thai'] == 'Đang khấu hao':
            count_dang_khau_hao += 1
        elif i['trang_thai'] == 'Đã khấu hao hết':
            count_da_khau_hao_het += 1
    print(f"Thống kê trạng thái tài sản:")
    print(f"Khấu hao nhanh: {count_khau_hao_nhanh}")
    print(f"Đang khấu hao: {count_dang_khau_hao}")
    print(f"Đã khấu hao hết: {count_da_khau_hao_het}")

def khau_hao(products):
    for i in products:
        if i['so_nam_thuc_te'] < i['so_nam_sd']:
            khau_hao_hang_nam = i['gia_mua_ban_dau'] / i['so_nam_sd']
            gia_tri_con_lai = i['gia_mua_ban_dau'] - (khau_hao_hang_nam * i['so_nam_thuc_te'])
            i['gia_tri_con_lai'] = gia_tri_con_lai
            if gia_tri_con_lai <= 0:
                i['trang_thai'] = 'Đã khấu hao hết'
            else:
                i['trang_thai'] = 'Đang khấu hao'
        else:
            i['gia_tri_con_lai'] = 0
            i['trang_thai'] = 'Đã khấu hao hết'
    print('Tính toán khấu hao tự động hoàn tất')



while True: 
    choice=input('''--------------MENU--------------
1.Hiển thị danh sách tài sản
2.Khai báo tài sản mới
3.Cập nhật thời gian khấu hao
4.Xóa tài sản khỏi danh mục
5.Tìm kiếm tài sản
6.Thống kê trạng thái tài sản
7.Tính toán khấu hao tự động
8.Thoát chương trình
--------------------------------
Vui lòng nhập lựa chọn của bạn (1-8):
''')
    match choice:
        case "1":
            show_product(product)
        case "2":
            add_product(product)
        case "3":
             update_time(product)
        case "4":
            delete_product(product)
        case "5":
            search_product(product)
        case "6":
            thong_ke_trang_thai(product)
        case "7":
            khau_hao(product)
        case "8":
            print('Thoát chương trình thành công')
            break
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại')



