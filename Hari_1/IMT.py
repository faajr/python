# Input data pengguna
berat = float(input("Masukkan berat badan (kg): "))
tinggi_cm = float(input("Masukkan tinggi badan (cm): "))

# Konversi tinggi ke meter
tinggi_m = tinggi_cm / 100

# Rumus BMI
bmi = berat / (tinggi_m * tinggi_m)

# Menampilkan hasil BMI
# print(f"Nilai BMI / IMT Anda: {bmi}")
print("Nilai BMI / IMT Anda: " + str(bmi))

# Kategori BMI
if bmi < 18:
    kategori = "Berat badan kurang (Underweight)"
elif bmi <= 22:
    kategori = "Berat badan normal"
elif bmi <= 24:
    kategori = "Kelebihan berat badan (Overweight)"
elif bmi <= 29:
    kategori = "Obesitas tingkat 1"
else:
    kategori = "Obesitas tingkat 2"

# Output kategori
print("Kategori:", kategori)