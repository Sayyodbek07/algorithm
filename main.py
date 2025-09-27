# Algoritm bu muamoni   hal qilish uchun aniq ketma-ketlikda berilgan korsatmalar toplami
# Yaxshi algoritmni belgilari:
#  Kirish (muammo) va chiqsh (yechim) aniq berilgan bolishio kerak.
# Algoritmning har bir bosqichi aniq va ravshan bolishi kerak
# Algoritm muamoni hal qilishning turli usullari orasida eng samaralisi bolishi kerak
# Algoritmda komp kodi bolmasligi kerak. Buning orniga algoritm turli xil dasturlash tillarida ishlatilishi mumkin bolgantarzda yozilishi kerak
#
#
# algorithmga misollar:
# 1. Start
# 2. son1, son2va summa ozgaruvchilarini yaratamiz.
# 3. son1 va son2 qiymatlrini qabul qilamiz
# 4. son1 va son2 qiymatlarini qoshamiz, natijasini summa ga yuklaymiz:
# summa=son1+son2
# 5 summa ni foydalanuvchiga qaytaramiz\
# 6. stop

# UCHTA SONDAN KEYIN ENG KATTASINI TOPISH ALGORITMI
# 1. Start
# 2. a,b va c ozgaruvchilarini yaratamiz
# 3. agar a>b bolsa
#     agar son a>c bolsa
#       b eng katta son deb qaytar
#     aks holda 1
#       c eng katta deb qaytar

# N faktorialni hisoblash algoritmi
#
# Start
# N, faktorial va i o'zgaruvchilarini yaratamiz
# faktorial va i ga 1 qiymatini yuklaymiz:
# faktorial = 1, i = 1
# Foydalanuvchidan N qiymatini qabul qilamiz
# i = N bo'lgunga qadar quyidagi qadamlarni takrorlaymiz:
# faktorial = faktorial * i
# i = i + 1
# faktorial qiymatini qaytar

# N faktorial deb 1 dan N gacha bo'lgan sonlarning ko'paytmasiga aytiladi.
# Masalan N=5 bo'lsa, 5 faktorial 1*2*3*4*5 = 120 ga teng.


# BINARY SEARCH
#
# N ta elementdan iborat A ro’yxati berilgan:
# [A₀, A₁, A₂, ..., Aₙ₋₁]
#
# T — biz ro’yxat ichidan qidirayotgan qiymat
# Bizga T ning indeksi kerak
#
# Algoritm:
#
# Pastki chegarani L = 0, tepa chegarani H = N - 1 deb belgilaymiz
# Agar L > H bo’lsa — qidirmaymiz (element topilmadi)
# O’rta qiymatning indeksini topamiz: m = (L + H) / 2
# Agar Aₘ = T bo’lsa — m ni qaytaramiz. Dastur to’xtaydi.
# Agar Aₘ < T bo’lsa, L = m + 1 qilamiz va 2-qadamga qaytamiz
# Agar Aₘ > T bo’lsa, H = m - 1 qilamiz va 2-qadamga qaytamiz


# ALGORITM QADAMLARI
#
# Linear Search (Chiziqli qidiruv)
# N ta elementdan iborat ro’yxat uchun:
# • Maksimum qadamlar soni N ga teng
# Binary Search (Ikkilik qidiruv)
# N ta elementdan iborat ro’yxat uchun:
# • Maksimum qadamlar soni log₂(N) ga teng

def linear_search(list,item):
    for n in range(len(list)):
        if list[n]==item:
            return n
        return None

def binary_search(list,item):
    low = 0
    high = len(list)-1
    while low <= high:
        mid = (low+high)//2
        if list[mid]==item:
            return mid
        if list[mid]<item:
            low = mid-1
            if list[mid]>item:
                high = mid+1
            else:
                low = mid+1
        return None

# myList1 = [1,2,3,4,5]
# print(binary_search(myList1,7)
# print(linear_search(myList1,7))

myList2 = [1,2,3,4,5]
myList2.sort()
print(binary_search(myList2,7))
print(binary_search(myList2,8))


# Big O
# Ba’zi algoritmlarning tezligi:
#
# O(log₂n) — Binary search
# O(n) — Linear search
# O(n × log₂n) — Quicksort Algorithm
# O(n²) — Slow sorting Algorithm
# O(n!) — Traveling salesperson

# ARRAY
# ARRAY — bir turdagi ma’lumotlar (elementlar) uchun konteyner
# Har bir element aniq qiymatga ega: 'olma', -22, 'anvar@mail.ru'
# Har bir element o’zining indeksiga (tartib raqamiga) ega
# Elementlarga indeks orqali murojaat qilinadi

# LINKED LISTS
# LINKED LISTS — bu ketma-ketligi xotiradagi joylashuviga bog'liq bo'lmagan chiziqli ma’lumotlar to’plami
# Ro’yxatning har bir elementi keyingi elementga ishora qiladi
# Ma’lumotlar tuzilmasi sifatida LL ni bir-biriga bog’langan tugunlar ko’rinishida tasavvur qilamiz
# Har bir tugun o’z qiymatini va keyingi element manzilini saqlaydi
#  Qisqacha tushuntirish:
#
# Linked List (Bog'langan ro'yxat) — har bir element (tugun / node) o'z ma'lumotini va keyingi tugunga havolani (manzilni) saqlaydi.
# Massivdan farqli o'laroq, elementlar xotirada ketma-ket joylashmaydi — ular faqat bir-biriga "bog'langan".
# Buning afzalligi — element qo'shish/ochirish tezroq (massivda barcha elementlarni surish kerak, LL da faqat havolalarni o'zgartirish yetarli).


# SINGLY LINKED LISTS - bir tomonlama royxat
# CIRCULAR LINKED LISTS - aylana royxat
# DOUBLY LINKED LISTS - ikki tomonlama qoshish

# 10 dan 1gacha sansh dasturi
def sana(n):
    print(n)
# toxtatish sharti
    if n<= 1:
        return n
    else:
        return sana(n-1)

# The Stack
# LIFO Ma’lumot to’plami
# LIFO (Last In First Out) — Oxirgi kirgan, birinchi chiqadi
# Ma’lumotlar to’plam ustiga qo’shiladi va to’plam ustidan olinadi

# Stack (Stek) — bu ma'lumotlarni saqlashning maxsus usuli bo'lib, uning asosiy prinsipi — LIFO (Last In, First Out).

# Stack va Rekursiya
# Rekursiv funksiyalar ham stack asosida ishlaydi
# Dastrulashda bu call stack yoki program stack deyiladi

def fact(x):
    if x == 1:
        return 1
    else:
        return x * fact(x - 1)

# DIVIDE & CONQUER
# Ba’zida muammolarga yechim ko’rinmaydi.
# Yaxshi dasturchi muammo oldida yengilmaydi.
# Kattа muammoni mayda muammolarga bo’lib olib, har bir muammoni alohida hal qiladi.
# Bu divide and conquer metodi deb ataladi.
# Divide and conquer metodi juda ko’p muammolarga yechim bo’lishi mumkin.


# QUICKSORT
# Tasavvur qiling biz biror array elementlarini tartibga keltirmoqchimiz
# Birinchi qiladigan ishimiz — to’xtash sharti (base case) topish
# To’xtash sharti ikki hil bo’lishi mumkin:
# • Bo’sh array [ ]
# • Bir elementdan iborat array [9]
# Yuqoridagi ikki holatda array tartibli bo’ladi

def quicksort(array):
    if len(array) < 2:
        return array


# GREEDY ALGORITHMS
# Ba’zi muammolar hech qanday algoritmga tushmaydi
# Shunday holatda bizga ochko’z algoritmlar yordam beradi
# Ochko’z algoritmlar har qadamda eng optimal yechimni tanlash
# Har doim ham to’g’ri yechimni bermaydi

# NP-MUAMMO BELGILARI
# Kichik sonlar uchun tez, katta sonlar uchun juda sekin ishlaydigan muammolar
# “X ning barcha kombinasiyalarini toping” mazmunidagi muammolar
# Har bir yechimni ko’rib chiqish kerak bo’lgan muammolar
# Ketma-ketliklarni qarab chiqish talab qilinadigan muammolar (musofir muammosi)
# Barcha to’plamlarni ko’rib chiqish talab qilinadigan muammolar
# Set-covering yoki musofir muammosiga tushadigan muammolar

# Dynamic Programming (Dinamik Dasturlash)
# Dynamic Programming chegaralangan vaqt (resurs) bilan optimal yechim topish imkonini beradi
# Dynamic Programming muammoni mayda muammolarga bo’lish orqali yechim qidiradi
# • Mayda muammolar bir-biridan mustaqil bo’lishi shart!
# Dynamic programming jadval tuzishdan boshlanadi
# • Jadvalning har bir katagi alohida muammo
# • Katagdagi qiymatlar siz optimizatsiya qilmoqchi bo’lgan qiymat (narx, masofa, vaqt)



# HyperLogLog
# Amazon e-bozori foydalanuvchi ko’rgan (izlagan) mahsulotlar ro’yxatini saqlab borishi kerak
# Millionlab foydalanuvchilar milliardlab mahsulotlar qidiradi
# Har bir foydalanuvchi haqida bu ma’lumotlarni saqlab borish (logging) xotirada juda katta joy talab qiladi
# Yechim: HyperLogLog
# Bu yechim ham Bloom Filter ka’bi ehtimollar nazariyasiga asoslangan va tahminiy yechim qaytaradi