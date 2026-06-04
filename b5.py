blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def find_blood_bag_index(inventory, bag_id):
    for index in range(len(inventory)):
        record = inventory[index]
        parts = record.split("-")
        if parts[0] == bag_id:
            return index
    return -1

def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print(f"{'Mã Túi':<7} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | {'Ngày Hết Hạn'}")
    print("-" * 62)

    total_volume = 0
    for record in inventory:
        parts = record.split("-")
        bag_id = parts[0]
        name = parts[1]
        date = parts[-1]
        volume = int(parts[-2])
        blood_type = "-".join(parts[2:-2])

        print(f"{bag_id:<7} | {name:<16} | {blood_type:<8} | {volume:<3} ml   | {date}")
        total_volume += volume

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return
    if find_blood_bag_index(inventory, bag_id) != -1:
        print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    name_input = input("Nhập tên người hiến: ").strip()
    if name_input == "":
        print("\nLỗi: Tên người hiến không được để trống!")
        return
    name = name_input.title()

    blood_type = input("Nhập nhóm máu: ").strip().upper()
    if blood_type == "":
        print("\nLỗi: Nhóm máu không được để trống!")
        return

    volume_input = input("Nhập thể tích (ml): ").strip()
    if volume_input.isdigit() == False:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    
    volume = int(volume_input)
    if volume <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if expiry_date == "":
        print("\nLỗi: Ngày hết hạn không được để trống!")
        return

    new_record = "-".join([bag_id, name, blood_type, str(volume), expiry_date])
    inventory.append(new_record)
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")

def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    if new_expiry == "":
        print("\nLỗi: Ngày hết hạn mới không được để trống!")
        return

    parts = inventory[index].split("-")
    parts[-1] = new_expiry
    new_record = "-".join(parts)
    
    inventory[index] = new_record
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")

def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    inventory.pop(index)
    print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("=======================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()