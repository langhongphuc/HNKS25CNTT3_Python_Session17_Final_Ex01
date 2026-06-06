raw_logs = []
processed_logs = []

def clean_logs(log_text):

    remove_chars = str.maketrans("", "", "!@#$")
    cleaned_text = log_text.translate(remove_chars)
    logs = cleaned_text.split(";")
    logs = [log.strip() for log in logs if log.strip()]

    return logs

def load_logs():
    global raw_logs
    print("--- NẠP DỮ LIỆU LOG ---")

    log_text = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    raw_logs = clean_logs(log_text)
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_warning_logs():
    global processed_logs

    if len(raw_logs) == 0:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    print("--- LỌC CẢNH BÁO ---")

    processed_logs = [
        log
        for log in raw_logs
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]

    if len(processed_logs) == 0:
        print("Không tìm thấy cảnh báo nguy hiểm.")
        return

    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")

    for log in processed_logs:
        print("-", log)


def mask_ip_logs():
    if len(raw_logs) == 0:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return []

    if len(processed_logs) == 0:
        print("Chưa có dữ liệu cảnh báo, vui lòng thực hiện chức năng 2")
        return []

    masked_logs = []

    for log in processed_logs:
        words = log.split()
        for index in range(len(words)):
            if "." in words[index]:
                ip_parts = words[index].split(".")
                if len(ip_parts) == 4:
                    ip_parts[2] = "*"
                    ip_parts[3] = "*"
                    words[index] = ".".join(ip_parts)

        masked_logs.append(" ".join(words))

    return masked_logs


def show_masked_logs():
    print("--- MÃ HÓA IP ---")

    masked_logs = mask_ip_logs()
    if len(masked_logs) == 0:
        return

    print("Báo cáo log an toàn:")

    for index in range(len(masked_logs)):
        print(f"{index + 1}. {masked_logs[index]}")


while True:
    print("\n============= SECURITY LOG ANALYZER =============")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=================================================")

    choice = input("Chọn chức năng (1-4): ")

    match choice:

        case "1":
            load_logs()
        case "2":
            filter_warning_logs()
        case "3":
            show_masked_logs()
        case "4":
            print("Đóng hệ thống thành công!")
            break
        case _:
            print("Lựa chọn không hợp lệ.")