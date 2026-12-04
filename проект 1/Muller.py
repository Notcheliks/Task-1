from decimal import Decimal, getcontext
getcontext().prec = 100
def subsec_mul(n):
    cash = [""]*(n+1)
    cash[0] = Decimal(4)
    cash[1] = Decimal(4.25) 
    if n == 0:
        return 4
    elif n == 1:
        return 4,5
    else:
        for i in range (2, n+1):
            cash[i] = Decimal(108) - ( (Decimal(815) - Decimal(1500)/cash[i-2] ) / (cash[i-1]) )
    return cash[n]

n = 0
while n == 0:
    n = int(input('введите номер элемента последовательности Мюллера (нумерация с нуля)'))
    a = subsec_mul(n)
    print (str(a))