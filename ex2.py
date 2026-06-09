"""
Input: lựa chọn menu (1–7), thông tin sổ tiết kiệm (mã, tên KH, số tiền, kỳ hạn, lãi suất, trạng thái), số tháng thực gửi

Output: danh sách sổ, thông báo thêm/cập nhật/tất toán, kết quả tính lãi, thông báo lỗi khi nhập sai

Giải pháp
Dùng list để lưu danh sách saving_accounts.
Mỗi sổ là một dictionary với các key: account_id, customer_name, balance, term_months, interest_rate, status
Vòng lặp while True để hiển thị menu và xử lý lựa chọn
Kiểm tra dữ liệu hợp lệ theo các Edge cases:
Mã trùng, tên trống, số tiền/kỳ hạn không hợp lệ, lãi suất không hợp lệ
Không thao tác với sổ đã tất toán (status = "closed")
Kiểm tra rút trước hạn với số tháng thực gửi hợp lệ

while True:
    in ra menu
    nhập lựa chọn
    nếu 1: in danh sách
    nếu 2: nhập thông tin, kiểm tra hợp lệ, thêm mới
    nếu 3: nhập mã, tìm sổ, kiểm tra trạng thái, cập nhật
    nếu 4: nhập mã, tìm sổ, đổi trạng thái thành closed
    nếu 5: nhập mã, tính lãi dự kiến nếu active
    nếu 6: nhập mã, nhập số tháng, kiểm tra rút trước hạn
    nếu 7: break
    ngược lại: báo lỗi nhập sai

"""


saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    choice = input("Mời bạn chọn chức năng (1-7): ")
    if choice == "1":
        if not saving_accounts:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("Danh sách sổ tiết kiệm:")
            for i, acc in enumerate(saving_accounts, start=1):
                print(f"{i}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                    f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                    f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
    elif choice == "2":
        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        customer_name = input("Nhập tên khách hàng: ").strip()
        if not customer_name:
            print("Tên khách hàng không được để trống")
            continue
        if any(acc["account_id"] == account_id for acc in saving_accounts):
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue
        try:
            balance = int(input("Nhập số tiền gửi: "))
            term_months = int(input("Nhập kỳ hạn gửi (tháng): "))
            interest_rate = float(input("Nhập lãi suất năm: "))
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn hoặc lãi suất không hợp lệ!")
            continue
        if balance <= 0 or term_months <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        if interest_rate <= 0:
            print("Lãi suất không hợp lệ!")
            continue
        saving_accounts.append({
            "account_id": account_id,
            "customer_name": customer_name,
            "balance": balance,
            "term_months": term_months,
            "interest_rate": interest_rate,
            "status": "active"
        })
        print("Đã mở sổ tiết kiệm mới.")

    elif choice == "3":
        account_id = input(
            "Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                found = True
                if acc["status"] == "closed":
                    print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                    break
                customer_name = input("Nhập tên khách hàng mới: ").strip()
                if not customer_name:
                    print("Tên khách hàng không được để trống")
                    break
                try:
                    balance = int(input("Nhập số tiền gửi mới: "))
                    term_months = int(input("Nhập kỳ hạn mới (tháng): "))
                    interest_rate = float(input("Nhập lãi suất năm mới: "))
                except ValueError:
                    print("Số tiền gửi hoặc kỳ hạn hoặc lãi suất không hợp lệ!")
                    break
                if balance <= 0 or term_months <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    break
                if interest_rate <= 0:
                    print("Lãi suất không hợp lệ!")
                    break
                acc["customer_name"] = customer_name
                acc["balance"] = balance
                acc["term_months"] = term_months
                acc["interest_rate"] = interest_rate
                print("Đã cập nhật thông tin sổ tiết kiệm.")
                break
        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")
    elif choice == "4":
        account_id = input(
            "Nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                acc["status"] = "closed"
                print("Đã tất toán sổ tiết kiệm")
                found = True
                break
        if not found:
            print("Không tìm thấy mã sổ tiết kiệm")
    elif choice == "5":
        account_id = input(
            "Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                found = True
                if acc["status"] == "closed":
                    print("Không thể tính lãi cho sổ tiết kiệm đã tất toán")
                    break
                interest = acc["balance"] * acc["interest_rate"] / \
                    100 * acc["term_months"] / 12
                total = acc["balance"] + interest
                print(f"Tiền lãi dự kiến: {interest}")
                print(f"Tổng tiền nhận khi đến hạn: {total}")
                break
        if not found:
            print("Không tìm thấy mã sổ tiết kiệm")
        elif choice == "6":
            account_id = input(
                "Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            found = False
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found = True
                    if acc["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break
                    try:
                        months = int(input("Nhập số tháng thực gửi: "))
                    except ValueError:
                        print("Số tháng thực gửi không hợp lệ!")
                        break
                    if months <= 0:
                        print("Số tháng thực gửi không hợp lệ!")
                        break
                    if months < acc["term_months"]:
                        rate = 0.5
                        print("Khách hàng rút trước hạn, áp dụng lãi suất 0.5%/năm")
                    else:
                        rate = acc["interest_rate"]
                        print("Khách hàng đủ kỳ hạn, áp dụng lãi suất gốc")
                    interest = acc["balance"] * rate / 100 * months / 12
                    total = acc["balance"] + interest
                    print(f"Tiền lãi thực nhận: {interest}")
                    print(f"Tổng tiền thực nhận: {total}")
                    break
        if not found:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == "7":
        print("👋 Thoát chương trình. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
