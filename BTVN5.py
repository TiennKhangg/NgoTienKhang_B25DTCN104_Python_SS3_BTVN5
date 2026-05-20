continue_input = "y"
while continue_input =="y":
    id_employee = input("Nhập ID nhân viên: ")
    name_employee = input("Nhập họ và tên nhân viên: ")
    current_Salary = 0
    while current_Salary <= 0:
        current_Salary = int(input("Nhập số lương nhân viên: "))
        if current_Salary <= 0:
            print(f"Lỗi: lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
    performance_score = 0
    while performance_score < 1 or performance_score > 5:
        performance_score = float(input("Nhập số điểm KPI nhân viên: "))
        if performance_score < 1 or performance_score > 5:
            print(f"Lỗi: Điểm KPT phải nằm trong khoảng từ 1.0 đến 5.0")
    year_exp = 0
    while year_exp < 0:
        year_exp = int(input("Nhập số năm kinh nghiệm nhân viên"))
        if(year_exp < 0):
            print(f"Lỗi: số năm kinh nghiệm không thể âm")

    print(f"E - Profile cập nhật")

    print(f"ID:         {id_employee}")
    print(f"Name:       {name_employee}")
    print(f"Salary:     {current_Salary}")
    print(f"KPI Score:  {performance_score}/5.0")
    print(f"Experience: {year_exp} year(s)")

    print(f"IT SYSTEM LOG")

    print(f"employee_id         {type(id_employee)}")
    print(f"employee_name       {type(name_employee)}")
    print(f"current_salary      {type(current_Salary)}")
    print(f"performance_score   {type(performance_score)}")
    print(f"experience_year     {type(year_exp)}")

    continue_input = input("Muốn nhập thêm thông tin nhân viên khác? (y/n): ")
print(f"Đã thoát chương trình")