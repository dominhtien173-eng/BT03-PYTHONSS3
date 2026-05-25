try:
    # Nhap thong tin
    patient_name = input("Nhap ho ten benh nhan: ").strip()
    patient_age = int(input("Nhap tuoi benh nhan: "))

    if (
        patient_name == ""
        or patient_age < 0
        or patient_age > 150
    ):
        print("LOI: Ten khong hop le hoac tuoi ngoai pham vi (0-150)!")

    else:

        if patient_age < 6:
            priority = (
                "UU TIEN: Benh nhi - "
                "Chuyen phong kham Nhi"
            )

        elif patient_age >= 80:
            priority = (
                "UU TIEN: Nguoi cao tuoi - "
                "Ho tro xe lan"
            )

        else:
            priority = (
                "KHAM THUONG: "
                "Lay so thu tu tai sanh"
            )

        print("\n===== PHIEU KHAM BENH =====")
        print(f"Ho ten : {patient_name}")
        print(f"Tuoi   : {patient_age}")
        print(f"Ket qua: {priority}")

except ValueError:
    print("LOI: Du lieu tuoi khong hop le!")