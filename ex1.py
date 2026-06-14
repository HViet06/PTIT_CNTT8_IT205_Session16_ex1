"""
1. String trong Python là immutable (bất biến) Điều này có nghĩa là sau khi được tạo ra, nội dung của chuỗi không thể bị thay đổi trực tiếp
Các phương thức như strip(), title(), upper không sửa chuỗi gốc, mà sẽ tạo ra một chuỗi mới đã được xử lý
Trong đoạn code hiện tại, kết quả trả về của các hàm này không được gán lại cho biến nào, nên chuỗi gốc raw_diagnosis vẫn giữ nguyên giá trị ban đầu

2.
Để lưu lại kết quả đã xử lý, cần gán lại cho raw_diagnosis
Có thể viết tách dòng hoặc nối chuỗi xử lý trong một dòng

3.
extend() dùng để thêm nhiều phần tử từ một iterable vào list
String cũng là một iterable trong Python, nên khi truyền chuỗi vào extend(), Python sẽ duyệt từng ký tự một và thêm từng ký tự vào list

4.
Để thêm nguyên vẹn một chuỗi như một phần tử duy nhất của list, cần dùng append()
append() thêm cả object vào cuối list, không tách nhỏ nội dung

5.

"""

patient_diagnoses = ["Sốt Xuất Huyết"]
def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list
new_diagnosis = "  viEm phE QUan  "
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án:", updated_diagnoses)