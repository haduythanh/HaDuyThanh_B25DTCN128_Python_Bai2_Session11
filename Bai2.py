"""
    employee[0]: Dictionary không có thứ tự chỉ số giống List. Phải đổi thành employee["employee_id"].
    employee["name"]: Trong khai báo ban đầu dùng key là "full_name", nên khi gọi ra phải dùng đúng từ khóa đó.
    employee["status"] = "official": Lệnh này sẽ tạo ra một key mới hoàn toàn. Để cập nhật, bạn cần ghi đè vào key "status" cũ.
    employee.append(...): Hàm .append() chỉ dành cho List. Với Dictionary, chỉ cần gán dict[key] = value.
    del employee["team"]: Key "team" không tồn tại trong dữ liệu ban đầu, cố xóa sẽ gây lỗi KeyError. Phải sửa thành "department".
"""
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

emp_id = employee["employee_id"]
print("Mã nhân viên:", emp_id)

emp_name = employee["full_name"]
print("Họ tên nhân viên:", emp_name)

employee["status"] = "official"

employee["basic_salary"] = 15000000

del employee["department"]

print("Thông tin nhân viên sau xử lý: ")
print(employee)
