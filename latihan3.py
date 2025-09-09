def hitung_kecepatan(jarak, waktu):
    return jarak / waktu

kereta_j = 5000 # dalam meter, j = jarak
kereta_w = 180 # dalam detik, w = waktu
bus_j = 3000
bus_w = 120
truk_j = 2500
truk_w = 120

# kecepatan tiap-tiap kendaraan
kec_kereta = hitung_kecepatan(kereta_j, kereta_w)
kec_bus = hitung_kecepatan(bus_j, bus_w)
kec_truk = hitung_kecepatan(truk_j, truk_w)

# hasil
print(f"kecepatan kereta adalah {kec_kereta:.2f} m/s")
print(f"kecepatan bus adalah {kec_bus:.2f} m/s")
print(f"kecepatan truk adalah {kec_truk:.2f} m/s")

# nilai max
kecepatan_tertinggi = max(kec_kereta, kec_bus, kec_truk)

if kecepatan_tertinggi == kec_kereta:
    tercepat = "kereta"
elif kecepatan_tertinggi == kec_bus:
    tercepat = "bus"
else: 
    tercepat = "truk"

print(f"kendaraan dengan kecepatan tertinggi adalah {tercepat} dengan kecepatan {kecepatan_tertinggi:.2f} m/s")
