def hitung_kecepatan(jarak, waktu):
    return jarak / waktu

# data 
drone_j = 1200 # dalam meter, j = jarak
drone_w = 60 # dalam detik, w = waktu
kapal_j = 5000
kapal_w = 300
pemain_sepak_bola_j = 60
pemain_sepak_bola_w = 7

# menghitung kecepatan masing-masing
kecepatan_drone = hitung_kecepatan(drone_j, drone_w)
kecepatan_kapal = hitung_kecepatan(kapal_j, kapal_w)
kecepatan_atlet = hitung_kecepatan(pemain_sepak_bola_j, pemain_sepak_bola_w)

#hasil
print(f"kecepatan kapal adalah {kecepatan_kapal:.2f} m/s")
print(f"kecepatan kapal adalah {kecepatan_kapal:.2f} m/s")
print(f"kecepatan pemain sepak bola adalah {kecepatan_atlet:.2f} m/s")

# nilai max
kecepatan_tertinggi = max(kecepatan_kapal, kecepatan_drone, kecepatan_atlet)

if kecepatan_tertinggi == kecepatan_drone:
    tercepat = "drone"
elif kecepatan_tertinggi == kecepatan_kapal:
    tercepat = "kapal"
else:
    tercepat = "pemain sepak bola"

print(f"kecepatan tertinggi adalah {tercepat} dengan kecepatan {kecepatan_tertinggi:.2f} m/s")