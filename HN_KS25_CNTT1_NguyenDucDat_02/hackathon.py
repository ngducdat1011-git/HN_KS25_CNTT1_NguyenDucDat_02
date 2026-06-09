products = [
    {
        'id':"SP001",
        'name':"Chuot khong day Logitech",
        'price':250000,
        'stock_quantity':15,
        'safety_stock':20,
        'quantity_sum':3750000,
        'status':"Cảnh báo"
    }
]

def find_product_index(products_list, product_id):
    product_id = product_id.strip().upper()
    for index in range(len(products_list)):
        if products_list[index]['id'] == product_id:
            return index
    return -1

def show_products(products_list):
    if not products:
        print("Không có sản phẩm nào trong kho hàng")
        return
    
    for i, prod in enumerate(products_list, 1):
        print(f"ID: {prod['id']} | Tên sản phẩm: {prod['name']} | Giá: {prod['price']} | Số lượng tồn: {prod['stock_quantity']} | Định mức tối thiểu: {prod['safety_stock']} | Tổng giá trị: {prod['quantity_sum']} | Trạng thái: {prod['status']} ")

def add_products(products_list):
    while True:
        product_id = input("Nhập vào mã sản phẩm: ").strip().upper()
        
        if len(product_id) == 0:
            print("Mã sản phẩm không được để trống")    
            continue

        if find_product_index(products_list, product_id) != -1:
            print("Sản phẩm đã tồn tại vui lòng nhập lại")
            continue
        break
    
    while True:
        product_name = input("Nhập tên sản phẩm: ").strip()
        
        if len(product_name) == 0:
            print("Tên sản phẩm không được để trống")
            continue
        break
    
    while True:
        product_price = input("Nhập giá sản phẩm: ").strip()
        if not product_price.isdigit():
            print("Giá sản phẩm phải là số nguyên dương")
            continue
        product_price = int(product_price)
        if product_price <= 0:
            print("Giá sản phẩm phải lớn hơn 0")
            continue
        break
    
    while True:
        stock_quantity = input("Nhập số lượng tồn kho: ").strip()
        if not stock_quantity.isdigit():
            print("Số lượng tồn kho phải là số nguyên dương")
            continue
        stock_quantity = int(stock_quantity)
        if stock_quantity < 0:
            print("Số lượng tồn kho phải lớn hơn hoặc bằng 0")
            continue
        break
    
    while True:
        safety_stock = input("Nhập định mức tối thiểu: ").strip()
        if not safety_stock.isdigit():
            print("Định mức tối thiểu phải là số nguyên dương")
            continue
        safety_stock = int(safety_stock)
        if safety_stock < 0:
            print("Định mức tối thiểu phải lớn hơn hoặc bằng 0")
            continue
        break
    
    quantity_sum = stock_quantity * product_price
    if stock_quantity == 0:
        status = "Hết hàng"
    elif stock_quantity < safety_stock:
        status = "Cảnh báo"
    elif stock_quantity <= safety_stock * 3:
        status = "An toàn"
    else:
        status = "Qúa tải"
    
    new_product = {
        'id': product_id,
        'name': product_name,
        'price': product_price,
        'stock_quantity': stock_quantity,
        'safety_stock': safety_stock,
        'quantity_sum': quantity_sum,
        'status': status
    }
    
    products_list.append(new_product)
    print("THÊM SẢN PHẨM THÀNH CÔNG")
    

def update_products(products_list):
    input_id = input("Nhập id sản phẩm cần cập nhật: ").strip().upper()
    
    if len(input_id) == 0:
        print("Mã sản phẩm không được để trống")
        return
    
    index = find_product_index(products_list, input_id)
    if index == -1:
        print("Sản phẩm không tồn tại")
        return
    
    while True:
        new_quantity = input("Nhập số lượng tồn kho mới: ").strip()
        if not new_quantity.isdigit():
            print("Số lượng tồn kho phải là số nguyên dương")
            continue
        new_quantity = int(new_quantity)
        if new_quantity < 0:
            print("Số lượng tồn kho phải lớn hơn hoặc bằng 0")
            continue
        break
    
    while True:
        new_price = input("Nhập giá sản phẩm mới: ").strip()
        if not new_price.isdigit():
            print("Giá sản phẩm phải là số nguyên dương ")
            continue
        new_price = int(new_price)
        if new_price <= 0:
            print("giá sản phẩm phải lớn hơn 0")
            continue
        break
    products_list[index]['stock_quantity'] = new_quantity
    products_list[index]['price'] = new_price
    products_list[index]['quantity_sum'] = new_quantity * new_price
    safety_stock = products_list[index]['safety_stock']
    if new_quantity == 0:
        status = "Hết hàng"
    elif new_quantity < safety_stock:
        status = "Cảnh báo"
    elif new_quantity <= safety_stock * 3:
        status = "An toàn"
    else:
        status = "Qúa tải"
    products_list[index]['status'] = status
    
    print("CẬP NHẬT SẢN PHẨM THÀNH CÔNG")
    
def remove_products(products_list):
    input_id = input("Nhập id cần xóa: ").strip().upper()

    if len(input_id) == 0:
        print("Mã sản phẩm không được để trống")
        return
    
    index = find_product_index(products_list, input_id)
    if index != -1:
        check = input("Bạn có muốn xóa sản phẩm không (Y/N): ").strip().upper()
        if check == "Y":
            products_list.pop(index)
            print("XÓA SẢN PHẨM THÀNH CÔNG")
        else:
            print("Hủy xóa sản phẩm")
    else:
        print("Sản phẩm không tồn tại")
        

def search_for_products(products_list):
    product_input = input("Mời nhập vào id hoặc tên sản phẩm: ").strip()
    
    if len(product_input) == 0:
        print("Không được để trống")
        return

    product_id = product_input.upper()
    index = find_product_index(products_list, product_id)
    if index != -1:
        prod = products_list[index]
        print("Tìm thây sản phẩm")
        print(f"ID: {prod['id']} | Tên sản phẩm: {prod['name']} | Giá: {prod['price']} | Số lượng tồn: {prod['stock_quantity']} | Định mức tối thiểu: {prod['safety_stock']} | Tổng giá trị: {prod['quantity_sum']} | Trạng thái: {prod['status']}")
        return

    input_lower = product_input.lower()
    matches = [prod for prod in products_list if input_lower in prod['name'].lower()]
    if matches:
        print("Tìm thấy sản phẩm:")
        for prod in matches:
            print(f"ID: {prod['id']} | Tên sản phẩm: {prod['name']} | Giá: {prod['price']} | Số lượng tồn: {prod['stock_quantity']} | Định mức tối thiểu: {prod['safety_stock']} | Tổng giá trị: {prod['quantity_sum']} | Trạng thái: {prod['status']}")
    else:
        print("Không tìm thấy sản phẩm ")
        
while True:
    print("=== HỆ THỐNG QUẢN LÝ KHO HÀNG ===")
    print("1. Hiển thị danh sách kho hàng")
    print("2. Khai báo sản phẩm mới")
    print("3. Cập nhật số lượng và giá vốn")
    print("4. Xóa sản phẩm khỏi mục")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thống kê trạng thái kho hàng")
    print("7. Phân loại trạng thái tự động")
    print("8. Thoát chương trình")
    
    choice = input("Mời nhập lựa chọn (1-8): ")
    
    match choice:
        case "1":
            show_products(products)
        case "2":
            add_products(products)
        case "3":
            update_products(products)
        case "4":
            remove_products(products)
        case "5":
            search_for_products(products)
        case "6":
            print("Thống kê trạng thái")
        case "7":
            print('Phân loại trạng thái')
        case "8":
            print("Thoát chương trình, hẹn gặp lại !")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")