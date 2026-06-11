def menu():
    print(
"""
====================================
1. Hiển thị danh sách hóa đơn
2. Lập hóa đơn mới tại quầy
3. Cập nhật thông tin hóa đơn
4. Hủy hóa đơn lỗi
5. Tìm kiếm hóa đơn
6. Thống kê phân loại doanh thu
7. Phân loại hóa đơn tự động
8. Thoát chương trình
====================================
""")

def validate_input(prompt: str, type_input: str = "string"):
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Dữ liệu không được rỗng. Nhập lại")
            continue
        
        if type_input == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương. Nhập lại")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ!")
        return user_input
    

def classify_bill(total_amount):
    if total_amount < 1000000:
        return "Nhỏ"
    elif total_amount < 5000000:
        return "Vừa"
    elif total_amount  < 15000000:
        return "Lớn"
    else: 
        return "Cao cấp"



def display_bill(bills):
    if not bills:
        print("Danh sách đơn hàng không được để trống!")
        return
    print("===== HIỂN THỊ DANH SÁCH HÓA ĐƠN =====")
    print(f"{'id':<8} | {'pro_name':<25} | {'pro_price':<15} | {'pro_quantity':<15} | {'voucher':<15} | {'total_amount':<15} | {'classify':<20}")

    for i in bills:
        print(f"{i.get('id'):<8} | {i.get('pro_name'):<25} | {i.get('pro_price'):<15} | {i.get('pro_quantity'):<15} | {i.get('voucher'):<15} | {i.get('total_amount', 'Chưa có'):<15} | {i.get('classify', 'Chưa có'):<20}")


def add_bill(bills):
    while True:
        id_bill = validate_input("Nhập vào mã hóa đơn: ")
        for i in bills:
            if id_bill.lower() == i.get('id').lower():
                print("Mã hóa đơn trung lặp. Nhập lại")
                break

        else:
            pro_name = validate_input("Nhập tên sản phẩn: ")
            pro_price = validate_input("Nhập đơn giá sản phẩm: ", "int")
            pro_quantity = validate_input("Nhập số lượng sản phẩm: ", "int")
            voucher = validate_input("Nhập số tiền giảm giá: ", "int")
            total_amount = ((pro_price * pro_quantity) - voucher) * 1.1
            classify = classify_bill(total_amount)

            new_bill = {
                "id": id_bill,
                "pro_name": pro_name,
                "pro_price": pro_price,
                "pro_quantity": pro_quantity,
                "voucher": voucher,
                "total_amount": ((pro_price * pro_quantity) - voucher) * 1.1,
                "classify": classify_bill(total_amount)
            }

            bills.append(new_bill)
            break
        
def update_bill(bills):
    if not bills:
        print("Danh sách hóa đơn không được để trống")
        return
    
    id_update = validate_input("Nhập mã hóa đơn cần cập nhật: ")
    for i in bills:
        if id_update.lower() == i.get('id').lower():
            print("Đã tìm thấy, cập nhật lại hóa đơn mới!")
            pro_price = validate_input("Nhập đơn giá sản phẩm: ", "int")
            pro_quantity = validate_input("Nhập số lượng sản phẩm: ", "int")
            voucher = validate_input("Nhập số tiền giảm giá", "int")
            total_amount = ((pro_price * pro_quantity) - voucher) * 1.1
            classify = classify_bill(total_amount)
            i.update({
                "pro_price": pro_price,
                "pro_quantity": pro_quantity,
                "voucher": voucher,
                "total_amount": total_amount,
                "classify": classify
            })

    else:
        print("Không tìm thấy hóa đơn!")




def main():
    bills = [
            {"id": "HD001", "pro_name": "Ban Phím Co Corsair", "pro_price": 1800000, "pro_quantity": 2, "voucher": 200000, "total_amount": 37400000, "classify": "Lớn"},
            {"id": "HD002", "pro_name": "Laptop", "pro_price": 78800000, "pro_quantity": 5, "voucher": 2200000 }
        ]
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn từ (1-8): ")
        match choice:
            case "1":
                display_bill(bills)
            case "2":
                add_bill(bills)
            case "3":
                update_bill(bills)
            case "4":
                print()
            case "5":
                print()
            case "6":
                print()
            case "7":
                print()
            case "8":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()