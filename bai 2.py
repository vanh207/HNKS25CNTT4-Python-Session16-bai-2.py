# (1) Phân tích lỗi

# Tại sao dòng lệnh new_prescription.append("Oresol") lại làm thay đổi cả biến yesterday_prescription 
# nằm tít ở ngoài hàm? Giải thích bản chất của phép gán new_prescription = old_prescription.
# Phép gán new_prescription = old_prescription không tạo ra một danh sách mới mà chỉ tạo ra một tham chiếu mới
# trỏ đến cùng một vùng nhớ chứa danh sách gốc. Vì vậy, new_prescription và old_prescription đang cùng trỏ
# đến một đối tượng list duy nhất. Khi thay đổi new_prescription thì old_prescription cũng thay đổi theo.

# Để thực sự tạo ra một "bản sao" (copy) độc lập của List mà không ảnh hưởng đến List gốc, 
# ta có thể dùng những cách nào trong Python? (Kể tên ít nhất 2 cách).
# Cách 1: Dùng list() constructor: new_prescription = list(old_prescription)
# Cách 2: Dùng slice notation: new_prescription = old_prescription[:]

# Tại sao lệnh new_prescription[0].replace("Panadol", "Paracetamol") không có tác dụng?
# Vì string trong Python là kiểu dữ liệu bất biến (immutable). Phương thức replace() không thay đổi chuỗi gốc
# mà trả về một chuỗi mới đã được thay thế. Tuy nhiên, kết quả này không được gán lại vào vị trí index 0,
# nên phần tử trong list vẫn giữ nguyên giá trị cũ "Panadol".

# Cần sửa lại cú pháp ở câu 3 như thế nào để phần tử ở vị trí index 0 của danh sách thực sự 
# được cập nhật thành tên thuốc mới?
# Cần gán lại kết quả của replace() vào vị trí index 0 của list:
# new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")

# (2) Sửa lỗi

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription[:]
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)