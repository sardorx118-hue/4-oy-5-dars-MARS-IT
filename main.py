def my_name(num1:int, num2:int, num3:int)->float:
    print((num1+num2+num3)/3)
my_name(1, 2, 3)
2.
list1=["matnlar","sardor","qalesanlar"]
def reverse_list1(text:str):
    list1=list(text)
    list1.reverse()
    print(list1)

reverse_list1('salom')
3.
royxat=[1,2,3,4,5,6,7,8,9,10]
def katta_son(royxat):
    print(max(royxat))
katta_son(royxat)
4.
def ism_yosh():
    ism=input("Ismingizni kiriting")
    yosh=int(input("Yoshingizni kiriting"))
    print(ism)
    print(yosh)
ism_yosh()
5.
def is_even(n:int)->bool:
    n=int(input("n-sonni kiriting"))
    if n%2==0:
        print("Juft son")
    elif n%2==1:
        print("Toq son")
is_even(1)