while True:
    choice = int(input("""
HỆ THONG QUAN LY NOI DUNG TIKTOK
+===============================================+
|   1. Nhập và phân tich thông tin video        |
|   2. Chuẩn hoá tên tài khoản                  |
|   3. Kiểm tra tính hợp lệ của hashtag         |
|   4. Tìm kiểm và thay thế từ khoá trong mô tả |
|   5. Thoát chưong trình                       |
+===============================================+
> Mời bạn chọn chức năng (1-5): """))
    match choice:
        case 1:
            name_acc = input("Nhập tên tài khoản người đăng video: ")
            if name_acc == "":
                print("Tên tài khoản không được rỗng\n")
                continue
            title_vd = input("Nhập tiêu dề video: ")
            caption = input("Nhập mô tả video: ")
            if caption == "":
                print("Mô tả video không được rỗng\n")
                continue
            hashtag = input("Nhập danh sách hashtag, cách nhau bởi dấu phẩy: ")

            name_acc = name_acc.strip()
            title_vd = title_vd.strip().title()
            caption = caption.strip()
            length_cap = len(caption)
            quantity_cap = len(caption.split(" "))
            hashtag = hashtag.strip()
            quantity_htag = len(hashtag.split(","))

            print(f"""
                - Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối: {name_acc}
                - Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {title_vd}
                - Mô tả sau khi loại bỏ khoảng trắng đầu và cuối: {caption}
                - Độ dài mô tả video: {length_cap} 
                - Số lượng từ trong mô tả video {quantity_cap}
                - Danh sách hashtag sau khi chuẩn hóa khoảng trắng {hashtag}
                - Số lượng hashtag: {quantity_htag}
                - Mô tả video được chuyển toàn bộ sang chữ thường: {caption.upper()}
                - Mô tả video được chuyển toàn bộ sang chữ hoa: {caption.lower()}""")
        case 2:
            new_name_acc = "@" + name_acc.lower()
            print(f"""
                    - Tên tài khoản ban đầu: {name_acc}
                    - Tên tài khoản sau khi được chuẩn hoá: {new_name_acc}
                  """)
        case 3:
            new_hashtag = input("Nhập một hashtag: ")
            if new_hashtag.strip() == "":
                print("Hashtag không hợp lệ! Hashtag không được rỗng")
            else: 
                if new_hashtag[:1] != "#":
                    print("Hashtag không hợp lệ! Hashtag phải bắt đầu bằng ký tự #")
                elif len(new_hashtag) < 2:
                    print("Hashtag không hợp lệ! Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
                else:
                    print("Hashtag hợp lệ")
                    hashtag = hashtag + "," + new_hashtag.strip()
        case 4:
            key_text = input("Nhập từ khóa cần tìm: ")
            new_key_text = input("Từ khóa thay thế: ")
            if key_text in caption:
                count_key = caption.count(key_text)
                new_caption = caption.replace(key_text, new_key_text)
                print(f"""
                        Từ khóa "{key_text}" xuất hiện {count_key} lần
                        Mô tả sau khi thay thế: {new_caption}
                """)
                caption = new_caption
            else:
                print("Không tìm thấy từ khóa trong mô tả video")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1-5")