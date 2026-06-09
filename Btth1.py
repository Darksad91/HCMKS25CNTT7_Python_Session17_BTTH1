raw_logs = []
processed_logs = []

def clean_and_load_logs(raw_input):
    """
    Làm sạch dữ liệu log thô bằng cách loại bỏ ký tự đặc biệt
    và tách chuỗi theo dấu chấm phẩy
    """
    # Định nghĩa các ký tự cần loại bỏ
    special_chars = "!@#$%^&*()"
    translation_table = str.maketrans('', '', special_chars)
    
    # Loại bỏ ký tự đặc biệt từ chuỗi input
    cleaned_input = raw_input.translate(translation_table)
    
    # Tách chuỗi theo dấu chấm phẩy và loại bỏ khoảng trắng
    logs_list = [log.strip() for log in cleaned_input.split(';') if log.strip()]
    
    return logs_list


def filter_critical_alerts():
    """
    Lọc các log cảnh báo mức độ cao (ERROR/CRITICAL)
    sử dụng List Comprehension
    """
    global processed_logs
    
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    
    # Sử dụng List Comprehension để lọc
    processed_logs = [log for log in raw_logs 
                      if 'ERROR' in log.upper() or 'CRITICAL' in log.upper()]
    
    print("\n--- LỌC CẢNH BÁO ---")
    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")
    else:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")


def mask_ip_addresses():
    """
    Mã hóa địa chỉ IP bằng cách thay thế 2 dải số cuối bằng *.*
    """
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    
    if not processed_logs:
        print("Chưa có dữ liệu cảnh báo, vui lòng thực hiện chức năng 2")
        return
    
    masked_logs = []
    
    for log in processed_logs:
        # Tách log thành các từ
        words = log.split()
        
        # Xử lý từng từ để tìm và che giấu IP
        processed_words = []
        for word in words:
            # Kiểm tra xem từ có chứa dấu chấm (dấu hiệu của IP)
            if '.' in word:
                # Tách IP thành các phần
                parts = word.split('.')
                # Kiểm tra xem có 4 phần số hay không (định dạng IP)
                if len(parts) >= 4 and all(part.isdigit() or part == '*' for part in parts[:4]):
                    # Che giấu 2 dải số cuối
                    masked_ip = '.'.join(parts[:2]) + '.*.*'
                    processed_words.append(masked_ip)
                else:
                    processed_words.append(word)
            else:
                processed_words.append(word)
        
        # Ghép các từ lại
        masked_log = ' '.join(processed_words)
        masked_logs.append(masked_log)
    
    print("\n--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for idx, log in enumerate(masked_logs, 1):
        print(f"{idx}. {log}")
    
    return masked_logs


def input_and_clean():
    """
    Nhập dữ liệu log thô từ người dùng và làm sạch
    """
    global raw_logs
    
    print("\n--- NẠP DỮ LIỆU LOG ---")
    raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    
    if not raw_input.strip():
        print("Dữ liệu rỗng, vui lòng nhập lại.")
        return
    
    raw_logs = clean_and_load_logs(raw_input)
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def main():
    """
    Hàm chính - Giao diện dòng lệnh
    """
    while True:
        menu_title = f" SECURITY LOG ANALYZER ".center(50, "=")
        user_choice = input(f"""{menu_title}
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
{'='*len(menu_title)}
Chọn chức năng (1-4): """)
        
        if user_choice == '1':
            input_and_clean()
        elif user_choice == '2':
            filter_critical_alerts()
        elif user_choice == '3':
            mask_ip_addresses()
        elif user_choice == '4':
            print("\nCảm ơn đã sử dụng Security Log Analyzer. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn 1-4.")


main()