"""
def main(str1,str2):
    değer=max(len(str1),len(str2))
    result=[]                                                                        07.09.2025 LEETCODE STUDY PLAN 1.QUESTİON
    for i in range(değer):
        if i<len(str1):
            result+=str1[i]
        if i<len(str2):
            result+=str2[i]
    return "".join(result)
"""




"""
def main():
    listem=[12,1,12]
    number=10
    en_büyük=listem[0]
    new_list=[]
    for i in listem:
        if i>en_büyük:
            en_büyük=i
        else:
            continue
    for x in listem:
        sonuç=x+number
        if sonuç<en_büyük:
            new_list.append(False)
        else:
            new_list.append(True)
    print(new_list)
    return new_list
main()
"""









"""
def main():
    listem=[1,2,3,4,0]
    new_list=[]
    carpım=1
    for i in listem:
        if i==0:
            listem.remove(0)
            for g in listem:
                carpım*=g
        if i!=0:
            carpım*=i
    print(carpım)
    for x in listem:
        if x!=0:
            sonuc=carpım/x
            new_list.append(sonuc)
        else:
            sonuc2=carpım/1
            new_list.append(sonuc2)
    print(new_list)

main()
"""




"""
def main():
    listem=[-1,1,0,3,-3]
    new_list=[]
    carpım=1
    for i in listem:
        if i==0:
            listem.remove(0)
            for g in listem:
                carpım*=g
                sonuc=carpım/g
                new_list.append(sonuc)
        if i!=0:
            carpım*=i
            sonuc2=carpım/i
            new_list.append(sonuc2)
    print(new_list)


main()
"""



"""
def main():
    listem=[-1,-3,0,1,3]
    new_list=[]
    carpım=1
    for i in listem:
        if i==0:
            listem.remove(0)
            for g in listem:
                carpım*=g
                carpımg
                new_list.append(carpım)
                #new_list.reverse()
        else:
            continue
    new_list.reverse()
    print(new_list)
main()
"""





#08.09.2025


"""
def main():            ### TWO SUM PROBLEM
    listem=[10,35,75,95,25]
    listem.sort()
    target=130
    left,right=0,len(listem)-1
    while left<right:
        result=listem[left]+listem[right]
        if result==target:
            return True
        elif result<target:
            left+=1
        else:
            right-=1
    return False
main()
"""

"""
def main():
    listem=[-1,0,1,2,-1,-4]
    listem.sort()
    new_list=[]
    for i in listem:
        ilk_sayi=listem[0]
        left, right = i+1, len(listem) - 1
        while left<right:
            result = ilk_sayi + listem[left] + listem[right]
            if result == 0:
                new_list.extend([ilk_sayi, listem[left], listem[right]])
            else:
                left += 1
                right -= 1
                continue
    print(new_list)
main()
"""



"""
def main():
    listem=[1,2,3,4,6]
    new_list=[]
    target=6
    left,right=0,len(listem)-1
    while left<right:
        result=listem[left]+listem[right]
        if result==target:
            new_list.append([listem[left],listem[right]])
            break
        elif result<target:
            left+=1
        else:
            right-=1
    print(new_list)
main()
"""




"""
def main():
    listem=[1,2,3,4,5]
    left,right=0,len(listem)-1
    target=6
    new_list=[]
    while left<right:
        result=listem[left]+listem[right]
        if result==target:
            new_list.append([listem[left],listem[right]])
            left+=1
            right-=1
        elif result<target:
            left+=1
        else:
            right-=1
    print(new_list)
main()
"""







"""
def main():
    listem=[2,7,11,15]
    target=9
    new_list=[]
    for index,num in enumerate(listem):
        tamamlayıcı=target-num
        if tamamlayıcı in listem:
            new_list.append(index)
    print(new_list)
main()
"""





### ADD TWO NUMBERS
"""
def main():
    list1=[2,4,3]
    list2=[5,6,4]
    uzunluk1=len(list1)
    uzunluk2=len(list2)
    list1.reverse()
    list2.reverse()
    sonuc1=0
    sonuc2=0
    print(pow(10,uzunluk1))
    for sayı in list1:
        sonuc1 =sonuc1 *pow(10,uzunluk1) + sayı
    for sayo in list2:
        sonuc2=sonuc2*pow(10,uzunluk2)+sayo
    new_num=sonuc1+sonuc2
    new_num2=str(new_num)
    new_list=[]
    for i in new_num2:
        new_list.append(i)
    new_list.reverse()
    print(new_list)
main()
"""








"""
def main():
    list1 = ["Shogun", "Tapioca Express", "Burger King", "KFC"]
    list2 = ["KFC", "Shogun", "Burger King"]
    hashmap={}
    for i in list1:
        if i in list2:

main()
"""






###10.09.2025
# IS SUBSEQUENCE PROBLEM

"""
def main():
    s="abc"
    t="ahbgdc"
    pozisyon_s,pozisyon_t=0,0
    while pozisyon_s<len(s) and pozisyon_t<len(t):
        if s[pozisyon_s]==t[pozisyon_t]:
            pozisyon_s+=1
        pozisyon_t+=1
    return len(s)==pozisyon_s

print(main())
"""


#MOVE ZEROES
"""
def main():
    pozisyon=0
    nums = [0, 1, 0, 3, 12]
    for i in (range(len(nums))):
        if nums[i]!=0:
            nums[pozisyon],nums[i]=nums[i],nums[pozisyon]
            pozisyon+=1
    return nums
print(main())
"""





# Maximum Average Subarray I Problem
"""
def main():
    listem=[1,12,-5,-6,50,3]
    k=4
    toplam=sum(listem[:k])
    max_top=toplam
    for i in range(k,len(listem)):
        toplam=(toplam + listem[i] - listem[i-k])
        max_top=max(max_top,toplam)
    return max_top/k
print(main())
"""




# Average Salary Excluding the Minimum and Maximum Salary Problem
"""
def main():
     salary =[8000, 9000, 2000, 3000, 6000, 1000]
     salary.sort()
     print(salary)
     salary.remove(salary[0])
     uzunluk=len(salary)-1
     salary.remove(salary[uzunluk])
     print(salary)
     toplam=sum(salary[:uzunluk])
     print(toplam/len(salary))
main()
"""




#Minimum Average of Smallest and Largest Elements Problem
"""
def main():
    nums = [1,2,3,7,8,9]
    nums.sort()
    newlist=[]
    left,right=0,len(nums)-1
    while left<right:
        toplam=(nums[left]+nums[right])/2
        if toplam>0:
            newlist.append(toplam)
            left+=1
            right-=1
    newlist.sort()
    print(newlist[0])
main()
"""





"""
#14.09.2025            Maximum Average Subarray I Problem
def main():
    listem = [1, 12, -5, -6, 50, 3]
    k=4
    uzunluk=len(listem)
    toplam=sum(listem[:k])
    max_top=toplam
    for i in range(k,uzunluk):
        toplam+=listem[i]-listem[i-k]
        max_top=max(toplam,max_top)
    print(max_top)

main()
"""




"""
###Find Most Frequent Vowel and Consonant Problem
def main():
    sesli_harfler=["a","e","i","o","u"]
    seslim=[]
    sessiz_harfler=[]
    s="successes"
    hashmap1={}
    hashmap2={}
    for i in s:
        if i in sesli_harfler:
            seslim.append(i)
        else:
            sessiz_harfler.append(i)
    for x in seslim:
        if x in hashmap1:
            hashmap1[x]+=1
        else:
            hashmap1[x]=1
    for y in sessiz_harfler:
        if y in hashmap2:
            hashmap2[y]+=1
        else:
            hashmap2[y]=1
    en_yüksek1=max(hashmap1.values())
    en_yüksek2=max(hashmap2.values())
    print(en_yüksek1+en_yüksek2)
main()
"""


"""
###Convert the Temperature Problem
def main():
    selsius=36.50
    sıcaklık=[]
    kelvin=selsius+273.15
    fahrenheit=selsius*1.80+32
    sıcaklık.append([kelvin,fahrenheit])
    print(sıcaklık)
main()
"""


"""
###Partition Array According to Given Pivot Problem
def main():
    nums=[9, 12, 5, 10, 14, 3, 10]
    pivot=10
    left=0
    sağ_listem=[]
    sol_listem=[]
    eşit_liste=[]
    for i in range(len(nums)):
        if nums[i]>10:
            sağ_listem.append(nums[i])
        elif nums[i]==pivot:
            eşit_liste.append(nums[i])

        else:
            sol_listem.append(nums[i])
    yeni_liste=[]
    yeni_liste+=sol_listem
    yeni_liste+=eşit_liste
    yeni_liste+=sağ_listem
    print(yeni_liste)
main()
"""




"""
###Richest Customer Wealth
def main():
    accounts = [[2,8,7],[7,1,3],[1,9,5]]
    toplam=[]
    for i in accounts:
        sonuc=sum(i)
        toplam.append(sonuc)
    max_değer=max(toplam)
    print(max_değer)

main()
"""

"""
###The Two Sneaky Numbers of Digitville Problem
def main():
    nums = [7,1,5,4,3,4,6,0,9,5,8,2]
    hashtable={}
    for i in nums:
        if i in hashtable:
            hashtable[i]+=1
        else:
            hashtable[i]=1
    print(hashtable)
    listem=[]
    for key,value in hashtable.items():
        if value==2:
            listem.append(key)


    print(listem)
main()
"""

"""
def main():
    n=10
    m=3
    listem=[]
    üçe_bölünenler=[]
    for i in range(n+1):
        if i%m==0:
            üçe_bölünenler.append(i)
        else:
            listem.append(i)
    toplam1=sum(listem)
    toplam2=sum(üçe_bölünenler)
    print(toplam2)
    print(toplam1)
main()
"""
































