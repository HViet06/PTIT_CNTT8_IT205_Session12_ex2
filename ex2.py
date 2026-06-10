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


# Hệ thống Quản lý Tài khoản Tiết kiệm TechBank

saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50_000_000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120_000_000,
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

    choice = input("Mời bạn chọn chức năng (1-7): ").strip()

    if choice == "1":
        if not saving_accounts:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("\nDanh sách sổ tiết kiệm:")
            for acc in saving_accounts:
                print(f"Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                      f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                      f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")

    elif choice == "2":
        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        if any(acc["account_id"] == account_id for acc in saving_accounts):
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue

        customer_name = input("Nhập tên khách hàng: ").strip()
        if not customer_name:
            print("Tên khách hàng không được để trống")
            continue

        try:
            balance = int(input("Nhập số tiền gửi: "))
            term_months = int(input("Nhập kỳ hạn gửi (tháng): "))
            interest_rate = float(input("Nhập lãi suất năm: "))
        except ValueError:
            print("Dữ liệu nhập không hợp lệ!")
            continue

        if balance <= 0 or term_months <= 0 or interest_rate <= 0:
            print("Số tiền, kỳ hạn hoặc lãi suất không hợp lệ")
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
        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
        account = next((acc for acc in saving_accounts if acc["account_id"] == account_id), None)

        if not account:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue
        if account["status"] == "closed":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            continue

        customer_name = input("Nhập tên khách hàng mới: ").strip()
        if not customer_name:
            print("Tên khách hàng không được để trống")
            continue

        try:
            balance = int(input("Nhập số tiền gửi mới: "))
            term_months = int(input("Nhập kỳ hạn mới (tháng): "))
            interest_rate = float(input("Nhập lãi suất năm mới: "))
        except ValueError:
            print("Dữ liệu nhập không hợp lệ!")
            continue

        if balance <= 0 or term_months <= 0 or interest_rate <= 0:
            print("Số tiền, kỳ hạn hoặc lãi suất không hợp lệ")
            continue

        account.update({
            "customer_name": customer_name,
            "balance": balance,
            "term_months": term_months,
            "interest_rate": interest_rate
        })
        print("Đã cập nhật thông tin sổ tiết kiệm.")

    elif choice == "4":
        account_id = input("Nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()
        account = next((acc for acc in saving_accounts if acc["account_id"] == account_id), None)

        if not account:
            print("Không tìm thấy mã sổ tiết kiệm")
        else:
            account["status"] = "closed"
            print("Đã tất toán sổ tiết kiệm")

    elif choice == "5":
        account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        account = next((acc for acc in saving_accounts if acc["account_id"] == account_id), None)

        if not account:
            print("Không tìm thấy mã sổ tiết kiệm")
        elif account["status"] == "closed":
            print("Không thể tính lãi cho sổ tiết kiệm đã tất toán")
        else:
            interest = account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12
            total = account["balance"] + interest
            print(f"Tiền lãi dự kiến: {interest}")
            print(f"Tổng tiền nhận khi đến hạn: {total}")

    elif choice == "6":
        account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
        account = next((acc for acc in saving_accounts if acc["account_id"] == account_id), None)

        if not account:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue
        if account["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue

        try:
            months = int(input("Nhập số tháng thực gửi: "))
        except ValueError:
            print("Số tháng thực gửi không hợp lệ!")
            continue

        if months <= 0:
            print("Số tháng thực gửi không hợp lệ!")
            continue

        if months < account["term_months"]:
            rate = 0.5
            print("Khách hàng rút trước hạn, áp dụng lãi suất 0.5%/năm")
        else:
            rate = account["interest_rate"]
            print("Khách hàng đủ kỳ hạn, áp dụng lãi suất gốc")

        interest = account["balance"] * rate / 100 * months / 12
        total = account["balance"] + interest
        print(f"Tiền lãi thực nhận: {interest}")
        print(f"Tổng tiền thực nhận: {total}")

    elif choice == "7":
        print("Thoát chương trình. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 7.")
