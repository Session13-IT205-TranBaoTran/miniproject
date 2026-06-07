car_list = []

while True:

    print('\n============================================')
    print('QUẢN LÝ BÃI XE - SMART PARKING')
    print('============================================')
    print('1. Check-in (Đăng ký xe vào)')
    print('2. Báo cáo tồn kho (Hiển thị danh sách)')
    print('3. Tìm kiếm xe (Theo biển số)')
    print('4.Check-out (Xử lý xe ra & Tính phí)')
    print('5.Thoát chương trình')
    print('============================================')

    user_choice = input('Nhập lựa chọn của bạn(1-5): ').strip()

    if not user_choice.isdigit():
        print('[LỖI] Vui lòng nhập số từ 1-5!')
        continue

    user_choice = int(user_choice)

    if(user_choice > 5 or user_choice < 1):
        print('Lựa chọn của bạn không hợp lệ')
        continue

    match user_choice:

        case 1:

            next_id = 0
            check = True

            user_plate = input('Nhập biển số xe: ').strip().upper()

            while user_plate == '':
                print('[LỖI] Biển số xe không được để trống !')
                user_plate = input('Nhập biển số xe: ').strip().upper()

            for item in car_list:
                if(item["plate"] == user_plate):
                    check = False
                    print('Biển số xe đã tồn tại trong danh sách!')
                    break

            if check:

                next_id = len(car_list) + 1

                while True:

                    car_type = input('Nhập loại xe (1-Xe máy | 2-Ô tô): ').strip()

                    if car_type == '1':
                        car_type = 'XE MÁY'
                        break

                    elif car_type == '2':
                        car_type = 'Ô TÔ'
                        break

                    else:
                        print('[LỖI] Chỉ được nhập 1 hoặc 2!')

                while True:

                    entry_time = input('Nhập thời gian vào: ').strip()

                    if entry_time == '':
                        print('[LỖI] Giờ vào không được để trống!')
                        continue

                    if not entry_time.isdigit():
                        print('[LỖI] Giờ vào phải là số nguyên!')
                        continue

                    entry_time = int(entry_time)
                    break

                new_car = {
                    "id": next_id,
                    "plate": user_plate,
                    "type": car_type,
                    "entry_time": entry_time
                }

                car_list.append(new_car)
                print('Thêm xe thành công!')

        case 2:

            if(len(car_list) == 0):
                print('[Thông báo: Bãi xe hiện đang trống!]')

            else:

                print(f"{'ID':<2} | {'Biển số xe':<12} | {'Loại xe':<10} | {'Giờ vào'}")
                print('-' * 55)

                for item in car_list:
                    print(f"{item['id']:<2} | {item['plate']:<12} | {item['type']:<10} | {item['entry_time']}")

        case 3:

            check = False
            user_found = input('Nhập biển số xe cần tìm: ').strip().upper()

            while user_found == '':
                print('[LỖI] Biển số xe không được để trống!')
                user_found = input('Nhập biển số xe cần tìm: ').strip().upper()

            for item in car_list:
                if(item['plate'] == user_found):
                    check = True
                    print(f'Thông tin chi tiết: {item}')
                    break

            if not check:
                print(f"[LỖI]: Không tìm thấy biển số {user_found} trong hệ thống!")

        case 4:

            check = False
            user_plate = input('Nhập biển số xe cần check-out: ').strip().upper()

            while user_plate == '':
                print('[LỖI] Biển số xe không được để trống!')
                user_plate = input('Nhập biển số xe cần check-out: ').strip().upper()

            for item in car_list:

                if item['plate'] == user_plate:
                    check = True

                    while True:
                        time_out = input('Nhập thời gian ra: ').strip()

                        if time_out == '':
                            print('[LỖI] Giờ ra không được để trống!')
                            continue

                        if not time_out.isdigit():
                            print('[LỖI] Giờ ra phải là số nguyên!')
                            continue

                        time_out = int(time_out)
                        if time_out < item['entry_time']:
                            print('[LỖI] Giờ ra phải >= giờ vào')
                            continue

                        break

                    total_time = time_out - item['entry_time']

                    if item['type'] == 'XE MÁY':
                        fee = total_time * 5000
                    else:
                        fee = total_time * 10000

                    print('\n========== HÓA ĐƠN ==========')
                    print(f"Biển số xe: {item['plate']}")
                    print(f"Loại xe: {item['type']}")
                    print(f"Giờ vào: {item['entry_time']}")
                    print(f"Giờ ra: {time_out}")
                    print(f"Tổng thời gian gửi: {total_time}")
                    print(f"Phí gửi xe: {fee} VNĐ")

                    car_list.remove(item)

                    print('Check-out thành công!')
                    break

            if not check:
                print(f'[LỖI] Không tìm thấy biển số {user_plate} trong bãi xe!')

        case 5:

            print('Đã thoát chương trình!')
            break