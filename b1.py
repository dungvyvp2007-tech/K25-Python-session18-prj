def input_non_empty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("[!] Dữ liệu không được để trống. Vui lòng nhập lại!")

def input_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("[!] Giá trị phải lớn hơn 0. Vui lòng nhập lại!")
        except ValueError:
            print("[!] Sai định dạng số! Vui lòng nhập một số nguyên.")

def display_orders(orders):
    print("\n" + "="*70)
    print(f"{'DANH SÁCH ĐƠN HÀNG ĐẠI LÝ':^70}")
    print("="*70)
    
    if not orders:
        print(f"{'[!] Hiện tại không có đơn hàng nào trong hệ thống!':^70}")
        print("="*70)
        return

    print(f"{'Mã ĐH':<10}{'Tên Đại Lý':<25}{'Giá Trị (VND)':>18}   {'Trạng Thái':<12}")
    print("-"*70)
    
    for order in orders:
        print(f"{order['id']:<10}{order['name']:<25}{order['price']:>18,}   {order['status']:<12}")
    print("="*70)

def add_order(orders):
    print("\n--- THÊM MỚI ĐƠN HÀNG ---")
    order_id = input_non_empty_string("Nhập mã đơn hàng: ").upper()
    
    for order in orders:
        if order['id'] == order_id:
            print(f"\n[ERR-01]: Mã đơn hàng '{order_id}' đã tồn tại! Thao tác thất bại.")
            return

    name = input_non_empty_string("Nhập tên đại lý: ")
    price = input_positive_integer("Nhập giá trị đơn hàng (VND): ")
    
    new_order = {
        'id': order_id,
        'name': name,
        'price': price,
        'status': 'Unpaid'
    }
    orders.append(new_order)
    print(f"\n[+] Thêm mới đơn hàng '{order_id}' thành công!")

def update_order_status(orders):
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    if not orders:
        print("[!] Hệ thống chưa có đơn hàng nào để cập nhật.")
        return
        
    order_id = input_non_empty_string("Nhập mã đơn hàng cần cập nhật: ").upper()
    
    for order in orders:
        if order['id'] == order_id:
            if order['status'] == 'Paid':
                print(f"\n[ERR-04]: Đơn hàng '{order_id}' đã ở trạng thái 'Paid' từ trước!")
                return
            elif order['status'] == 'Unpaid':
                order['status'] = 'Paid'
                print(f"\n[+] Cập nhật trạng thái đơn hàng '{order_id}' thành công -> 'Paid'!")
                return
                
    print(f"\n[ERR-03]: Không tìm thấy mã đơn hàng '{order_id}' trong hệ thống!")

def calculate_revenue(orders):
    total_revenue = 0
    for order in orders:
        if order['status'] == 'Paid':
            total_revenue += order['price']
            
    if total_revenue >= 100000000:
        discount_percent = 5
    else:
        discount_percent = 0
        
    discount_amount = int(total_revenue * (discount_percent / 100))
    return (total_revenue, discount_percent, discount_amount)

def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]
    
    while True:
        print("\n" + "="*45)
        print(f"{'HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ':^45}")
        print("="*45)
        print(" 1. Xem danh sách đơn hàng hiện có")
        print(" 2. Tạo mới đơn hàng đại lý")
        print(" 3. Cập nhật trạng thái thanh toán")
        print(" 4. Tính tổng doanh thu & Chiết khấu")
        print(" 5. Thoát chương trình")
        print("="*45)
        
        try:
            choice = int(input("Nhập lựa chọn của bạn (1-5): "))
        except ValueError:
            print("\n[!] Lỗi: Vui lòng chỉ nhập số từ 1 đến 5!")
            continue
            
        if choice == 1:
            display_orders(orders)
        elif choice == 2:
            add_order(orders)
        elif choice == 3:
            update_order_status(orders)
        elif choice == 4:
            revenue, discount_pct, discount_val = calculate_revenue(orders)
            print("\n" + "-"*50)
            print(f"{'BÁO CÁO DOANH THU & CHIẾT KHẤU':^50}")
            print("-"*50)
            print(f" Tổng doanh thu thực tế (Paid):  {revenue:>15,} VND")
            print(f" Tỷ lệ chiết khấu áp dụng:     {discount_pct:>15}%")
            print(f" Tiền chiết khấu đại lý:       {discount_val:>15,} VND")
            print("-"*50)
        elif choice == 5:
            print("\n[+] Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\n[!] Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")
main()