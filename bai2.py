# PHÂN TÍCH LỖI
# Câu 1:
# Dictionary gồm các key: employee_id, full_name, department, status
# Câu 2:
# employee[0] sai vì dictionary không truy cập bằng index
# Câu 3:
# Dictionary không truy cập giống list
# Câu 4:
# Muốn lấy mã nhân viên: employee["employee_id"]
# Câu 5:
# employee["name"] sai vì key "name" không tồn tại
# Câu 6:
# Key đúng là "full_name"
# Câu 7:
# employee["employee_status"] sai vì key đúng là "status"
# Câu 8:
# Muốn cập nhật trạng thái: employee["status"] = "official"
# Câu 9:
# append() không dùng cho dictionary
# Câu 10:
# Dictionary không có append()
# Câu 11:
# Muốn thêm lương: employee["base_salary"] = 15000000
# Câu 12:
# del employee["team"] sai vì key "team" không tồn tại
# Câu 13:
# Muốn xóa phòng ban phải dùng key "department"

# SỬA LỖI
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)