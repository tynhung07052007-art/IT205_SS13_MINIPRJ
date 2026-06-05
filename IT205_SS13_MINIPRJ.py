import datetime

parking_lot = []
next_id = 1

def format_table():
    print(f"{'STT':<5} {'ID':<5} {'Biển số':<15} {'Loại xe':<10} {'Giờ vào':<20}")
    for i, car in enumerate(parking_lot, start=1):
        print(f"{i:<5} {car['id']:<5} {car['plate']:<15} {car['type']:<10} {car['entry_time']:<20}")

def get_vehicle_type():
    while True:
        try:
            vtype = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
            if vtype in [1, 2]:
                return vtype
            else:
                print("ERR-02: Loại xe không hợp lệ. Vui lòng nhập lại.")
        except ValueError:
            print("ERR-01: Dữ liệu nhập không hợp lệ. Vui lòng nhập số.")

while True:
    print("""
SMART PARKING SYSTEM
1. Check-in xe
2. Báo cáo tồn kho
3. Tìm kiếm xe theo biển số
4. Check-out xe
5. Thoát chương trình
""")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if choice == "1":
        plate = input("Nhập biển số xe: ").strip()
        if plate == "":
            print("ERR-01: Biển số không được để trống.")
            continue

        # Kiểm tra trùng biển số
        found = any(car["plate"] == plate for car in parking_lot)
        if found:
            print("ERR-03: Xe đã tồn tại trong bãi.")
            continue

        vtype = get_vehicle_type()
        entry_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        parking_lot.append({
            "id": next_id,
            "plate": plate,
            "type": "Xe máy" if vtype == 1 else "Ô tô",
            "entry_time": entry_time
        })
        print(f"=> Xe {plate} đã check-in thành công với ID {next_id}.")
        next_id += 1

    elif choice == "2":
        if len(parking_lot) == 0:
            print("ERR-05: Bãi xe hiện đang trống.")
        else:
            print("--- DANH SÁCH XE TRONG BÃI ---")
            format_table()

    elif choice == "3":
        plate = input("Nhập biển số cần tìm: ").strip()
        found = False
        for car in parking_lot:
            if car["plate"] == plate:
                print("--- THÔNG TIN XE ---")
                print(car)
                found = True
                break
        if not found:
            print("ERR-04: Không tìm thấy xe trong bãi.")

    elif choice == "4":
        plate = input("Nhập biển số xe cần check-out: ").strip()
        found = False
        for i, car in enumerate(parking_lot):
            if car["plate"] == plate:
                while True:
                    try:
                        exit_time = input("Nhập giờ ra (YYYY-MM-DD HH:MM:SS): ")
                        exit_dt = datetime.datetime.strptime(exit_time, "%Y-%m-%d %H:%M:%S")
                        entry_dt = datetime.datetime.strptime(car["entry_time"], "%Y-%m-%d %H:%M:%S")
                        if exit_dt < entry_dt:
                            print("ERR-06: Giờ ra không hợp lệ (nhỏ hơn giờ vào). Nhập lại.")
                            continue
                        duration = (exit_dt - entry_dt).seconds // 3600 + 1
                        fee = duration * (5000 if car["type"] == "Xe máy" else 20000)
                        print(f"=> Xe {plate} đã check-out. Thời gian: {duration} giờ. Phí: {fee} VND")
                        del parking_lot[i]
                        found = True
                        break
                    except ValueError:
                        print("ERR-01: Định dạng giờ không hợp lệ. Vui lòng nhập lại.")
                break
        if not found:
            print("ERR-04: Không tìm thấy xe trong bãi.")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ!")
