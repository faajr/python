import aritmatika as f

# print(f.add(10,6))
# print(f.bmi(50,1.6))

Berat = float(input("Masukkan berat badan (kg): "))
Tinggi_cm = float(input("Masukkan tinggi badan (m): "))

bmi = f.bmi(Berat, Tinggi)
print(f"Nilai BMI Anda adalah", {bmi}")