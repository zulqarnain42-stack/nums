nums=[1,2,3,4,5,67,90,689]
def square(n):
    return n*n
a = list(map(square,nums))
print(a)

names=['Manha','Mirha','Zoha','Azeen']
roll_num =[1,5,6,7]
a=list(zip(names,roll_num))
print(a)


for i in range(10):
    if i == 9:
        exit()


    print(i)    
print('manha')