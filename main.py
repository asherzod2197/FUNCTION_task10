# 41
def orta_arifmetik(a, b):
    return (a + b) / 2

# 42
def bosh_harf_katta(soz):
    return soz.capitalize()

# 43
def son_teskari(n):
    return int(str(n)[::-1])

# 44
def juft_elementlar(lst):
    return [x for x in lst if x % 2 == 0]

# 45
def takrorlanmagan(lst):
    return [x for x in lst if lst.count(x) == 1]

# 46
def birlashtir(a, b):
    return a + b

# 47
def bosh_oxir_boshjoy(s):
    return s.strip()

# 48
def har_soz_bosh_katta(matn):
    return matn.title()

# 49
def darajaga_oshir(n, d):
    return n ** d

# 50
def yigindi(lst):
    return sum(lst)

print(orta_arifmetik(4, 6))
print(bosh_harf_katta("python"))
print(son_teskari(12345))
print(juft_elementlar([1, 2, 3, 4, 5, 6]))
print(takrorlanmagan([1, 2, 2, 3, 4, 4, 5]))
print(birlashtir("Salom ", "dunyo"))
print(bosh_oxir_boshjoy("  Python  "))
print(har_soz_bosh_katta("men python o'rganaman"))
print(darajaga_oshir(2, 10))
print(yigindi([1, 2, 3, 4, 5]))
