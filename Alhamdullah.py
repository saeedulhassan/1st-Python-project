def add(N1,N2):
    return N1+N2
def sub(N1,N2):
    return N1-N2
def multiply(N1,N2):
    return N1*N2
def divide(N1,N2):
    return N1/N2
select=int(input('enter from numbers:1 to add,2 to sub,3 to multiply,4 to divide: '))
N1=int(input('enter first number: '))
N2=int(input('enter second number: '))
if select==1:
    print('ADDITION=',add(N1,N2))
elif select==2:
    print('sub=',sub(N1,N2))
elif select==3:
    print('multi=',multiply(N1,N2))
elif select==4:
    print('divide=',divide(N1,N2))
else:
    print('invalid operation')