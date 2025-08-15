from datetime import datetime
import matplotlib.pyplot as plt

class Shift:
    def __init__(self, name, date, start_time, end_time):
        self.name = name
        self.date = date
        self.start_time = start_time
        self.end_time = end_time

    def __str__(self):
        return f"{self.name},{self.date},{self.start_time},{self.end_time}"


class Employee:
    def __init__(self, name, age, position):
        self.name = name
        self.age = age
        self.position = position
        self.shifts = []

    def add_shift(self, shift):
        self.shifts.append(shift)

    def __str__(self):
        return f"{self.name},{self.age} tuổi,{self.position}"


employees = []
shift_slots = [
    ("08:00", "12:00"),
    ("12:00", "16:00"),
    ("16:00", "20:00"),
    ("20:00", "23:00")
]

menu = [
    ("1", "Nhập thông tin"),
    ("2", "Chức năng check trùng lịch"),
    ("3", "Vẽ biểu đồ lịch làm việc của nhân viên"),
    ("4", "Thống kê số lượng nhân viên theo khung làm việc ngày nào đó"),
    ("5", "Thoát")
]


def show_menu():
    print("\n===== Menu =====")
    for key, text in menu:
        print(f"{key}. {text}")


def employee_add():
    try:
        name = input("Tên: ")
        age = int(input("Tuổi: "))
        position = input("Vị trí làm việc: ")
        date = input("Nhập ngày (dd/mm/yyyy): ")
        start_time = input("Nhập giờ bắt đầu (HH:MM): ")
        end_time = input("Nhập giờ kết thúc (HH:MM): ")

        date_obj = datetime.strptime(date, "%d/%m/%Y").date()
        start_time_obj = datetime.strptime(start_time, "%H:%M").time()
        end_time_obj = datetime.strptime(end_time, "%H:%M").time()

        emp = next((e for e in employees if e.name == name), None)
        if emp is None:
            emp = Employee(name, age, position)
            employees.append(emp)

        shift = Shift(name, date_obj, start_time_obj, end_time_obj)
        emp.add_shift(shift)
        print("Đã thêm ca làm!")

    except Exception as e:
        print(f"Lỗi khi tạo employee: {e}")


def check_work_schedule():
    duplicates = []
    for emp in employees:
        for i in range(len(emp.shifts)):
            for j in range(i + 1, len(emp.shifts)):
                s1 = emp.shifts[i]
                s2 = emp.shifts[j]
                if s1.date == s2.date:
                    if not (s1.end_time <= s2.start_time or s2.end_time <= s1.start_time):
                        duplicates.append((emp.name, s1, s2))

    if duplicates:
        print("\nCác ca bị trùng:")
        for name, s1, s2 in duplicates:
            print(f"{name} ({s1.date}) : {s1.start_time}-{s1.end_time} trùng với {s2.start_time}-{s2.end_time}")
    else:
        print("Không có ca nào bị trùng.")


def draw_schedule():
    if not employees:
        print("Chưa có dữ liệu nhân viên.")
        return

    fig, ax = plt.subplots()
    y_labels = []
    y_pos = 0

    for emp in employees:
        for shift in emp.shifts:
            start_dt = datetime.combine(shift.date, shift.start_time)
            end_dt = datetime.combine(shift.date, shift.end_time)
            duration = (end_dt - start_dt).seconds / 3600
            ax.barh(y_pos, duration, left=start_dt.hour + start_dt.minute / 60, height=0.4)
            y_labels.append(f"{emp.name} ({shift.date})")
            y_pos += 1

    ax.set_yticks(range(len(y_labels)))
    ax.set_yticklabels(y_labels)
    ax.set_xlabel("Giờ trong ngày")
    ax.set_ylabel("Nhân viên / Ngày")
    ax.set_title("Biểu đồ lịch làm việc")
    plt.grid(True, axis='x', linestyle='--', alpha=0.7)
    plt.show()


def statistic_by_slot():
    if not employees:
        print("Chưa có dữ liệu nhân viên")
        return

    date_str = input("Nhập ngày cần thống kê (dd/mm/yyyy): ")
    try:
        date_obj = datetime.strptime(date_str, "%d/%m/%Y").date()
    except:
        print("Ngày không hợp lệ!")
        return

    stats = {slot: 0 for slot in shift_slots}

    for emp in employees:
        for shift in emp.shifts:
            if shift.date == date_obj:
                for slot in shift_slots:
                    slot_start = datetime.strptime(slot[0], "%H:%M").time()
                    slot_end = datetime.strptime(slot[1], "%H:%M").time()
                    if shift.start_time == slot_start and shift.end_time == slot_end:
                        stats[slot] += 1

    print(f"\nThống kê nhân viên theo khung giờ ({date_obj}):")
    for slot, count in stats.items():
        print(f" {slot[0]} -> {slot[1]}: {count} nhân viên")


def exit_program():
    print("Thoát chương trình!")
    exit()


while True:
    show_menu()
    choice = input("Nhập lựa chọn của bạn (từ 1-5): ")
    if choice == "1":
        employee_add()
    elif choice == "2":
        check_work_schedule()
    elif choice == "3":
        draw_schedule()
    elif choice == "4":
        statistic_by_slot()
    elif choice == "5":
        exit_program()
    else:
        print("Nhập không hợp lệ!")
