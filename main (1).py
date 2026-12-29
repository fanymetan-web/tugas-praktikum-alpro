
from doraemon_insurance import Policy, Claim

# Membuat objek klaim
klaim1 = Claim(2000000)
klaim2 = Claim(3000000)
klaim3 = Claim(1500000)

# Menjumlahkan seluruh klaim
total_klaim = klaim1 + klaim2 + klaim3

print("Total seluruh klaim: Rp", total_klaim.jumlah)
