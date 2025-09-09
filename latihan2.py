# fungsi
def hitung_kecepatan(jarak, waktu):
    return jarak / waktu

# data pelari
p1_jarak = 400 # dalam meter
p1_waktu = 50 # dalam detik
p2_jarak = 800
p2_waktu = 120
p3_jarak = 100
p3_waktu = 11

# menghitung kecepatan
kecepatan_p1 = hitung_kecepatan(p1_jarak, p1_waktu)
kecepatan_p2 = hitung_kecepatan(p2_jarak, p2_waktu)
kecepatan_p3 = hitung_kecepatan(p3_jarak, p3_waktu)

# print hasil
print(f"kecepatan pelari 1 adalah {kecepatan_p1:.2f} m/s")
print(f"kecepatan pelari 2 adalah {kecepatan_p2:.2f} m/s")
print(f"kecepatan pelari 3 adalah {kecepatan_p3:.2f} m/s")

# menentukan nilai max
tercepat = max(kecepatan_p1, kecepatan_p2, kecepatan_p3)

if tercepat == kecepatan_p1:
    pelari_tercepat = "Pelari 1"
elif tercepat == kecepatan_p2:
    pelari_tercepat = "Pelari 2"
else:
    pelari_tercepat = "Pelari 3"

print(f"Pelari tercepat adalah {pelari_tercepat} dengan kecepatan {tercepat:.2f} m/s")