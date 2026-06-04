patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for i, p in enumerate(patient_list, 1):
        print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")


def validate_gender(gender_input):
    gender = gender_input.strip().lower()
    return gender in ["nam", "nu"]


def find_patient_index(patient_list, patient_id):
    pid = patient_id.strip().upper()

    for i, p in enumerate(patient_list):
        if p[0].strip().upper() == pid:
            return i
    return -1


def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    pid = input("Nhập mã bệnh nhân: ").strip().upper()
    if pid == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, pid) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()
    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return
    name = " ".join(word.capitalize() for word in name.split())

    gender = input("Nhập giới tính Nam/Nu: ")
    if not validate_gender(gender):
        print("Giới tính không hợp lệ, vui lòng nhập lại!")
        return
    gender = gender.strip().capitalize()

    disease = input("Nhập chẩn đoán bệnh: ").strip()
    if disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return
    disease = disease.capitalize()

    patient_list.append([pid, name, gender, disease])
    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    pid = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    if pid == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, pid)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {pid.strip().upper()}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_disease = input("Nhập chẩn đoán mới: ").strip()
    if new_disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_disease.capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    keyword_lower = keyword.lower()
    result = []

    for p in patient_list:
        if keyword_lower in p[3].lower():
            result.append(p)

    if not result:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        print(f"Có tổng cộng 0 bệnh nhân mắc bệnh liên quan đến '{keyword}'.")
        return

    print("Kết quả tìm kiếm:")
    for i, p in enumerate(result, 1):
        print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

    print(f"\nCó tổng cộng {len(result)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")


def main():
    while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
Nhập lựa chọn của bạn: """)

        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
main()