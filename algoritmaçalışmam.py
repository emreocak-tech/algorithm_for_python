"""
try:
    sayı=int(input("Bir sayı giriniz : "))
    if (sayı%2==0) and (not sayı==0):
        print("Sayı çifttir")
    elif sayı%2==1:
        print("Sayı tektir")
    elif sayı==0:
        print("Sayı 0'dır.")
except ValueError as v:
    print("Lütfen geçerli bir değer giriniz")
"""
from pandas.core.interchange.dataframe_protocol import DataFrame

"""
import random


class System:
    def __init__(self,deneme_hakkı,kalan_hak):
        self.deneme_hakkı=deneme_hakkı
        self.kalan_hak=kalan_hak
    def sayı_tahmin_et(self):
        while self.deneme_hakkı>self.kalan_hak:
            try:
                sayı_al = int(input("Tahmininiz 0-100 arasında olmak zorundadır. Tahmininiz : "))
                if 0<=sayı_al<=100:
                    print("Girdiğiniz sayı şartları sağlıyor")
                else:
                    print("0 ile 100 arasında bir değer girmelisiniz")
            except ValueError as v:
                print(f"Lütfen Sayı değeri giriniz , Hata kodu : {v}")
            sayı_oluştur=random.randint(0,101)
            if sayı_oluştur<sayı_al:
                print("Daha küçük bir değer giriniz!")
                self.deneme_hakkı-=self.kalan_hak
            elif sayı_oluştur>sayı_al:
                print("Daha büyük bir sayı giriniz")
                self.deneme_hakkı-=self.kalan_hak
            else:
                print("Tahmininiz Doğru!")
system=System(4,3)
system.sayı_tahmin_et()
"""








"""
try:
    sayı1=int(input("1.sayıyı giriniz : "))
    sayı2=int(input("2.sayıyı giriniz : "))
    if sayı1%sayı2==0:
        print("1.sayı 2. sayının tam katıdır")
    else:
        print("1.sayı 2. sayının tam katı değildir")
except ValueError as v:
    print(f"Lütfen sayı giriniz , Hata Kodu : {v}")
"""

"""
ALGORİTMASI:
1)Kullanıcıdan 1.sayıyı al
2)Kullanıcıdan 2.sayıyı al
3)Kullanıcıdan 3.sayıyı al
4)DataFrame oluştur
5)Sayıları DataFrame kaydet
6)En büyük ve en küçük değerleri yazdır
7)Hata Kontrolü ile Kullanıcının hatalarını yakala



import numpy as np
import pandas as pd
df=pd.DataFrame({})
try:
    sayı1 = int(input("1.sayıyı giriniz : "))
    sayı2 = int(input("2.sayıyı giriniz : "))
    sayı3=int(input("3.sayıyı giriniz : "))
    listem=[sayı1,sayı2,sayı3]
    df=pd.DataFrame({"Sayılar":listem},index=range(1,4))
    en_büyük=df["Sayılar"].max()
    print(f"En Büyük Sayı {en_büyük}")
    en_küçük=df["Sayılar"].min()
    print(f"En Küçük Sayı {en_küçük}")
except ValueError as v:
    print(f"Hata Kodu : {v} , Lütfen Düzgün Değerler Giriniz!")
"""




"""
KULLANICIDAN 3 SAYI AL
eğer 1.sayı büyükse yazdır
eğer 2.sayı büyükse yazdır
eğer 3.sayı büyükse yazdır
Hata kontrolü yap

try:
    listem=[]
    sayı1 = int(input("1.sayıyı giriniz : "))
    sayı2 = int(input("2.sayıyı giriniz : "))
    sayı3=int(input("3.sayıyı giriniz : "))
    if sayı3>sayı2 and sayı3>sayı1:
        print(f"En büyük sayı {sayı3}")
    elif sayı2>sayı1 and sayı2>sayı3:
        print(f"En büyük sayı {sayı2}")
    else:
        print(f"En büyük sayı {sayı1}")
except ValueError as v:
    print(f"Hata Kodu : {v} , Lütfen Düzgün Değerler Giriniz!")
"""






"""
try:
    sayı1 = int(input("1. sayıyı giriniz: "))
    sayı2 = int(input("2. sayıyı giriniz: "))
    sayı3 = int(input("3. sayıyı giriniz: "))

    if sayı1 < sayı2 and sayı1 < sayı3:
        print(f"En küçük sayı: {sayı1}")
    elif sayı2 < sayı1 and sayı2 < sayı3:
        print(f"En küçük sayı: {sayı2}")
    elif sayı3 < sayı1 and sayı3 < sayı2:
        print(f"En küçük sayı: {sayı3}")
    elif sayı1 == sayı2 == sayı3:
        print("Tüm sayılar eşit.")
    else:
        print("Birden fazla sayı en küçük. Eşitlik var.")

except ValueError as v:
    print(f"Hata Kodu: {v} , Lütfen düzgün değerler giriniz!")
"""



"""
toplam=0
sayılar=[]
try:
    kaç_sayı_gireceksiniz=int(input("Kaç sayı gireceksiniz : "))
    if kaç_sayı_gireceksiniz>0:
        for i in range(kaç_sayı_gireceksiniz):
            try:
                x = int(input("Sayıyı Giriniz : "))
                if x >= 0:
                    sayılar.append(x)
                    toplam += x
                else:
                    print("Negatif sayı kabul edilmez!")
            except ValueError as v:
                print(f"Hata Kodu: {v} , Lütfen düzgün değerler giriniz!")
except ValueError as v:
    print(f"Hata Kodu: {v} , Lütfen düzgün değerler giriniz!")
ortalama = toplam / len(sayılar)
print(f"Girilen Sayıların Ortalaması : {ortalama}")
print(sayılar)
print(toplam)
"""



"""
pozitif_sayılar=[]
negatif_sayılar=[]
toplam_pozitif=0
toplam_negatif=0
while True:
    try:
        x=int(input("Sayı Giriniz : "))
        if x<0:
            negatif_sayılar.append(x)
            toplam_negatif += x
        elif x>0:
            pozitif_sayılar.append(x)
            toplam_pozitif += x
        elif x==0:
            if toplam_pozitif>0:
                print(pozitif_sayılar)
                print(f"Toplam {len(pozitif_sayılar)} adet pozitif sayı girildi , Sayıların Ortalaması {toplam_pozitif/len(pozitif_sayılar)}")
            elif toplam_negatif<0:
                print(negatif_sayılar)
                print(f"Toplam {len(negatif_sayılar)} adet negatif sayı girildi , Sayıların Ortalamsı {toplam_negatif/len(negatif_sayılar)}")
            break
    except ValueError as v:
        print(f"Hata Kodu: {v} , Lütfen düzgün değerler giriniz!")
"""







### LEETCODE İÇİN ALIŞTIRMA   25.07.2025




"""
listem=[10,20,30,40,60,50,70,80,90]
for i,num in enumerate(listem):
    print(f"{i}. indeksindeki sayı : {num}")

yeni_liste=sorted(listem)
print(yeni_liste)
"""




"""
nums = [4, 1, 9, 2]

# 1. Hem index hem değerini yazdır
for i,num in enumerate(nums):
    print(f"{i}.indeksindeki sayı {num}")
# 2. En büyük sayıyı bul (max())
en_büyük=max(nums)
print(f"En Büyük Sayı : {en_büyük}")
# 3. Her sayının karesini al, yeni listeye koy
new_nums=[]
for i in nums:
    new_nums.append(i*i)
print(new_nums)
"""



"""
nums = [3, 4, 3, 2, 4, 4]
hashmap={}
for num in nums:
    if num in hashmap:
        hashmap[num] += 1
    else:
        hashmap[num] = 1
print(hashmap)
bir_kez_geçen=[sayı for sayı in hashmap if hashmap[sayı] ==1]
print("1 kez geçen",bir_kez_geçen)
en_çok=max(hashmap)
print(f"En Çok Geçen {en_çok}")
"""




"""
listem = [2, 7, 11, 15]
hedef=9

for index,sayı in enumerate(listem):
    tamamlayıcı=hedef-sayı
    if tamamlayıcı in listem:
        print(f"{tamamlayıcı}'nın index numarası : {index}")
    else:
        print(f"{sayı} istenen hedefe uygun değil")
"""



"""
listem = [2, 7, 11, 15]
hedef=9
hashmap = {}
for index, sayı in enumerate(listem):
    tamamlayıcı = hedef - sayı
    if tamamlayıcı in hashmap:
        print(f"Bulundu: {tamamlayıcı} + {sayı} = {hedef}")
        print(f"İndeksler: {hashmap[tamamlayıcı]} ve {index}")
    else:
        hashmap[sayı] = index
"""



"""
nums = [1, 2, 2, 3, 3, 4, 5]
seen=set(nums)
print(seen)
"""



"""
def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False
print(contains_duplicate([1, 2, 3, 4]))    # False
print(contains_duplicate([1, 2, 3, 2]))    # True
print(contains_duplicate([5, 5, 5]))       # True
print(contains_duplicate([]))             # False
"""





"""
def is_anagram(s,t):
    if len(s) != len(t):
        return False
    frekans1={}
    frekans2={}
    for harf in frekans1:
        if harf in frekans1:
            frekans1 += 1
        else:
            frekans1 = 1
    for harf2 in frekans2:
        if harf2 in frekans2:
            frekans2 += 1
        else:
            frekans2 = 1
    return frekans1==frekans2
print(is_anagram("car","rat"))
"""




"""
nums = [2, 4, 2, 5, 4, 2, 7]
hashmap={}
for num in nums:
    if num in hashmap:
        hashmap[num] += 1
    else:
        hashmap[num]=1
print(hashmap)
"""


"""
def kontrol():
    seen = set()
    nums = [1, 2, 3, 4, 5]
    for sayı in nums:
        if sayı in seen:
            return True
        seen.add(sayı)
    return False

print(kontrol())
"""



"""
names = ["Ali", "Zeynep", "Mehmet"]
for index,isim in enumerate(names):
    print(f"{index}.indeksindeki isim {isim}")
"""


"""
def is_anagram(s,t):
    if len(s)!=len(t):
        return False
    f1={}
    f2={}
    for harf in s:
        if harf in f1:
            f1[harf]+=1
        else:
            f1[harf]=1
    for harf2 in t:
        if harf2 in f2:
            f2[harf2]+=1
        else:
            f2[harf2]=1
    return len(s)==len(t)
s="evil"
t="vile"
print(is_anagram(s,t))
"""





"""
def liste(sayı_listesi):
    extra=3
    listem=[]
    for i in sayı_listesi:
        sonuç=i + extra
        listem.append(sonuç)
    #print(listem)
    en_küçük=min(listem)
    sonuç_listesi = []
    for x in listem:
        if x==en_küçük:
            #print(f"En Küçük Sayı : {en_küçük}")
            sonuç_listesi.append("False")
        else:
            #print(f"{x} Sayısı En Küçük Değildir")
            sonuç_listesi.append("True")
    #print(sonuç_listesi)
    bool_list = [item == 'True' for item in sonuç_listesi]
    print(bool_list)
    #print(en_küçük)
sayı_listesi=[12,1,12]
liste(sayı_listesi)
"""


"""
nums = [1, 2, 3, 4, 5, 7,6]
hedef = 9
left=0
nums.sort()
right=len(nums)-1
while left<right:
    toplam=nums[left] + nums[right]
    if toplam == hedef:
        print(f"{left} + {right} = {toplam}")
    elif toplam<hedef:
        left+=1
    else:
        right -=1
"""



"""
nums = [2,7,11,15]
hedef = 9
left = 0
right = len(nums) - 1
while left < right:
    toplam = nums[left] + nums[right]
    listem=[]
    if toplam == hedef:
        print(f"{nums[left]} + {nums[right]} = {hedef}")
        listem.append(left)
        listem.append(right)
        left +=1
        right-=1
        print(listem)
    elif toplam < hedef:
        left += 1
    else:
        right -= 1
"""







"""
class Solution(object):
    def moveZeroes(self, nums):
        ben_yazdım = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[ben_yazdım], nums[i] = nums[i], nums[ben_yazdım]
                ben_yazdım += 1
"""


"""
class Solution(object): ###1.Problem
    def moveNegatives(self, nums):
        position=0
        for i in range(len(nums)):
            if nums[i] < 0:
                nums[position],nums[i]=nums[i],nums[position]
                position += 1

class Solution(object): ###2.Problem
    def moveEvens(self, nums):
        position=0
        for i in range(len(nums)):
            if nums[i] % 2==0:
                nums[position], nums[i] = nums[i], nums[position]
                position += 1

class Solution(object):  ###3.Problem
    def movevalue(self, nums):
        position=0
        for i in range(len(nums)):
            if nums[i]!=2:
                nums[position], nums[i] = nums[i], nums[position]
                position += 1


  ###4.Problem zor geldi
"""





"""
def string_al(s,t):
    liste1=list(s)
    liste2=list(t)
    print(liste1,liste2)
    listem=[]
    for i in liste1:
        if i in liste2:
            print(f"{i} harfi liste 2'de tanımlı")
            listem.append("True")
        else:
            print(f"{i} harfi liste 2'de tanımlı değil")
            listem.append("False")
    bool_list = [item == 'True' or "False" for item in listem]
    print(bool_list)
    if "False" in bool_list:
        return False
    else:
        return True
s="axc"
t="ahbgdc"
print(string_al(s,t))
"""




"""
def karakter_birleştir(s,t):
    maximum=max(len(s),len(t))
    result=[]
    for i in range(maximum):
        if i<len(s):
            result.append(s[i])
        if i<len(t):
            result.append(t[i])
    print(result)
    return ''.join(result)
karakter_birleştir("abcd","df")
"""



"""
import math

def ortak_string(s,t):
    if s+t==t+s:
        w=math.gcd(len(s),len(t))
        q=s[:w]
        print(q)
        return True
    else:
        return False
print(ortak_string("ABC","ABCABC"))
"""

"""
nums = [2, 4, 2, 5, 4, 2, 7]
hashmap={}
for num in nums:
    if num in hashmap:
        hashmap[num] += 1
    else:
        hashmap[num]=1
print(hashmap)
"""






"""
def string_al(s):
    küçük_ünlüler=['a', 'e', 'i', 'o', 'u']
    büyük_ünlüler=['A', 'E', 'I', 'O', 'U' ]
    q=list(s)
    listem = []
    for i in q:
        if i in küçük_ünlüler:
            listem.append(i)
        elif i in büyük_ünlüler:
            listem.append(i)
    listem.reverse()
    print(listem)
    yeni_string=[]
    for x in q:
        if x in küçük_ünlüler:
            yeni_string[x]=listem[i]
        if x in büyük_ünlüler:
            yeni_string[x]=listem[i]
        else:
            yeni_string.append(x)
    ''.join(yeni_string)


string_al("Emreioa")
"""








"""
def string_al(s):
    q=s.split()
    q.reverse()
    return ' '.join(q)
print(string_al("emre iyi  adam"))
"""








"""
def çarpma_işlemi(s):
    q=list(s)
    prefix=1
    suffix=1
    output=[]
    for i in range(len(q)):
        output.append(prefix)
        prefix*=q[i]
    for x in range(len(q)-1, -1, -1):
        output[x] *= suffix
        suffix *= q[x]
    return output
print(çarpma_işlemi([1,2,3,4]))
"""









































































