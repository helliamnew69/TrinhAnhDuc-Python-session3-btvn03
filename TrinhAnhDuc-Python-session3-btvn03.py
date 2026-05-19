print("=== KIOSK NHAP LIEU NHAN SU SO ===")


for employee_number in range(1, 4):

    print("\nNhan vien", employee_number)


    employee_id = input("Nhap ma nhan vien (VD: NV001): ").strip()

    employee_name = input("Nhap ho ten nhan vien: ").strip()

    department_name = input("Nhap phong ban (VD: IT): ").strip()

    if employee_id == "" or employee_name == "":
        print("\n[CANH BAO] Du lieu ten hoac ma khong hop le!")
        print("Huy bo tao ho so cho nhan vien nay.")
        continue


    print("\n==============================")
    print(" HO SO NHAN SU DIEN TU ")
    print("==============================")
    print("Ma nhan vien :", employee_id)
    print("Ho ten       :", employee_name)
    print("Phong ban    :", department_name)
    print("==============================")

print("\nDa hoan thanh onboarding cho 3 nhan vien!")
print("Chuong trinh ket thuc.")