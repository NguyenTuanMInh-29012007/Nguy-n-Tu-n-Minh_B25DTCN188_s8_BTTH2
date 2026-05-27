shop_name = ""
list_discount = []

while True:
    print("="*60)
    print(f'|{" HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE":^58}|')
    print(f"|{' 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê':<58}|")
    print(f"|{' 2. Chuẩn hóa tên shop':<58}|")
    print(f"|{' 3. Kiểm tra mã giảm giá hợp lệ':<58}|")
    print(f"|{' 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm':<58}|")
    print(f"|{' 5. Thoát chương trình':<58}|")
    print("="*60)
    choice = input("> Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Nhập lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            shop_name = input("Nhập tên shop: ").strip()
            product_name = input("Nhập Tên sản phẩm: ").strip().title()
            description = input("Nhập Mô tả sản phẩm: ").strip()
            category = input("Nhập Danh mục sản phẩm: ").strip().lower()
            word_search = input("Nhập vào danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy: ").strip()

            print(f"Tên shop: {shop_name}")
            print(f"Tên sản phẩm: {product_name}")
            print(f"Mô tả sản phẩm: {description}")
            print(f"Độ dài mô tả: {len(description)}")
            print(f"Danh mục: {category}")
            print(f"Danh sách từ khóa tìm kiếm: {word_search.split(',')}")
            print(f"Số lượng từ khóa tìm kiếm: {len(word_search.split(','))}")
            print(f"Mô tả sản phẩm được chuyển hóa thành chữ thường: {description.lower()}")
            print(f"Mô tả sản phẩm được chuyển hóa thành chữ HOA: {description.upper()}")
            

        case 2:
            if shop_name == "":
                print("Chưa có tên shop ban đầu!")
            else:
                print(f"Tên shop ban đầu: {shop_name}")

                new_shop_name = shop_name.strip().lower().split()
                new_name = "shop-" + "-".join(new_shop_name)
                print("Tên shop sau khi được chuẩn hóa: ", new_name)
        case 3:
            input_id = input("Nhập mã giảm giá: ").strip()

            if input_id == "":
                print("mã giảm giá không được để trống!")
            elif len(input_id) < 6 or len(input_id) > 12:
                print("Mã giảm giá chỉ có độ dài từ (6-12) ký tự!")
            elif not input_id.isupper():
                print("Mã giảm giá phải được viết HOA toàn bộ!")
            elif not input_id.isalnum():
                print("Mã chỉ được chứa Số hoặc Chữ!")
            elif input_id[:4] != 'SALE':
                print("Mã phải bắt đàu bằng 'SALE'")
            else:
                print("Mã giảm giá hợp lệ!")
                list_discount.append(input_id)

                print(f"Danh sách mã giảm giá: {list_discount}")
            
        case 4:
            if description == "":
                print("Chưa có mô tả sản phẩm!")
            else:
                find_word = input("Nhập từ khóa cần tìm: ").strip()
                replace_word = input("Nhập từ khóa thay thế: ").strip()

                if find_word in description:

                    count_word = description.count(find_word)

                    new_description = description.replace(find_word, replace_word)

                    print(f"Số lần xuất hiện của từ khóa: {count_word}")
                    print("Mô tả sau khi thay thế:", new_description)

                else:
                    print("Không tìm thấy từ khóa trong mô tả sản phẩm!")
        case 5:
            print("Thoát chương trình...")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại (1-5): ")