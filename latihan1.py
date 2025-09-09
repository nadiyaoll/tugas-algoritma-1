print("latihan 1")
# fungsi 1
def hitung_kecepatan(jarak, waktu):
    return jarak / waktu

# data kendaraan
mobil_A_jarak = 2000 # dalam meter
mobil_A_waktu = 90 # dalam detik
motor_B_jarak = 1500
motor_B_waktu = 50
sepeda_C_jarak = 800
sepeda_C_waktu = 40

# menghitung kecepatan euy
kecepatan_mobil_A = hitung_kecepatan(mobil_A_jarak, mobil_A_waktu)
kecepatan_motor_B = hitung_kecepatan(motor_B_jarak, motor_B_waktu)
kecepatan_sepeda_C = hitung_kecepatan(sepeda_C_jarak, sepeda_C_waktu)

# print kecpatan kendaraan
print(f"kecepatan mobil A adalah: {kecepatan_mobil_A:.2f} m/s")
print(f"kecepatan motor B adalah: {kecepatan_motor_B:.2f} m/s")
print(f"kecepatan sepeda C adalah: {kecepatan_sepeda_C:.2f} m/s")



# nilai tertinggi

kendaraan_tercepat = max(kecepatan_mobil_A, kecepatan_motor_B, kecepatan_sepeda_C)

if kendaraan_tercepat == kecepatan_mobil_A:
    yang_tercepat = "Mobil A"
elif kendaraan_tercepat == kecepatan_motor_B:
    yang_tercepat = "Motor B"
else:
    yang_tercepat = "Sepeda C"

    # print hasil

print(f"Kendaraan tercepat adalah: {yang_tercepat} dengan kecepatan {kendaraan_tercepat:.2f} m/s")

