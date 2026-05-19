patient_name = input("Xin chào! Vui lòng nhập họ và tên của bạn: ")
patient_age = int(input(f"Cảm ơn, {patient_name}! Vui lòng nhập tuổi của bạn (VD: 30): "))
spo2_level = int(input(f"Tiếp theo, {patient_name}, vui lòng nhập nồng độ oxy trong máu của bạn (SpO2) dưới dạng phần trăm (VD: 95): "))
heart_rate = int(input(f"Gần xong rồi, {patient_name}! Vui lòng nhập nhịp tim của bạn (VD: 80): "))
has_insurance_input = input(f"Cuối cùng, {patient_name}, bạn có thẻ Bảo hiểm Y tế không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ")

has_insurance = True if has_insurance_input.lower() == 'yes' else False

if spo2_level < 90 or heart_rate > 120:
    triage_level = "ĐỎ (Cấp cứu khẩn)"
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    triage_level = "VÀNG (Theo dõi sát)"
else:
    triage_level = "XANH (Khám thường)"

if patient_age < 6 or patient_age >= 80:
    fee = 0
elif has_insurance:
    fee = 250000
else:
    fee = 500000

print(
    "\n==============================\n"
    "PHIẾU KHÁM BỆNH ĐIỆN TỬ\n"
    "==============================\n"
    f"Họ và tên: {patient_name}\n"
    f"Tuổi: {patient_age}\n"
    f"Nồng độ oxy trong máu (SpO2): {spo2_level}%\n"
    f"Nhịp tim: {heart_rate} nhịp/phút\n"
    f"Phân luồng y khoa: {triage_level}\n"
    f"Viện phí tạm ứng: {fee} VNĐ"
)

print(
    "\n==============================\n"
    "LOG HỆ THỐNG\n"
    "==============================\n"
    f"patient_name: {type(patient_name)}\n"
    f"patient_age: {type(patient_age)}\n"
    f"spo2_level: {type(spo2_level)}\n"
    f"heart_rate: {type(heart_rate)}\n"
    f"has_insurance: {type(has_insurance)}"
)
