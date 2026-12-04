from decimal import Decimal, getcontext, ROUND_HALF_UP
getcontext().prec = 28
getcontext().rounding = ROUND_HALF_UP

def srok(n,n1):
    n = Decimal(n)
    n1 = Decimal(n1)
    n = 12*n + n1
    return n
def rub (value):
    return value.quantize(Decimal('0.01'), rounding = ROUND_HALF_UP)


def f_plata (s, n, p): #нахождение месячной платы. s - выданный кредит, n - через скольок лет кредит должен быть погашен, p - годовой процент
    s = Decimal(s)
    n = Decimal(n)
    p = Decimal(p)
    
    k = 1 + (p/1200)
    k_n_m = k ** n
    q = ( k_n_m * (k - 1) ) / ( k_n_m - 1 )
    plata = s * q
    plata = rub(plata)
    return plata
 
def f_pereplata (s,n, plata): #нахождение переплаты за все время. s - сумма кредита, plat - месячная плата
    s = Decimal(s)
    n = int(n)
    plata = Decimal(plata)
    poter = ( plata * n  ) - s
    poter = rub(poter)
    return poter

def full(s,n,p):
    plata = f_plata (s, n, p)
    pereplata = f_pereplata (s,n, plata)
    return plata, pereplata



import matplotlib.pyplot as plt
def grafs (s, n, p, plata):
    s = Decimal(s)
    n = int(n)
    p = Decimal(p)
    plata = Decimal(plata)
    ost_telo = []
    m_plata = []
    pog_perc = []
    pog_telo = []
    telo = s
    k = 1 + (p/1200)
    for i in range(1, n + 1):
        ost_telo.append(float(telo))
        telo = telo * k
        perc = telo - (telo/k)
        pog_perc.append(float(perc))
        telo = telo - plata
        if i == n:
            plata = plata + telo
        na_tel = plata - perc
        pog_telo.append(float(na_tel))
        m_plata.append(float(plata))
    months = list(range(1, n + 1))

    z = months
    x = ost_telo
    c = m_plata
    v = pog_perc
    b = pog_telo

    print(f"{' | Месяц | ':<10} {' | Остаток по кредиту | ':>25} {' | Выплата | ':>28} {' | На погашение поцентов | ':>27} {' | На погашение основонго кредита | ':>28}")
    print("-" * 100)
    for z, x, c, v, b, in zip (z, x, c, v, b):
        z1=Decimal(str(z)).quantize(Decimal('0.01'), rounding = ROUND_HALF_UP)
        x1=Decimal(str(x)).quantize(Decimal('0.01'), rounding = ROUND_HALF_UP)
        c1=Decimal(str(c)).quantize(Decimal('0.01'), rounding = ROUND_HALF_UP)
        v1=Decimal(str(v)).quantize(Decimal('0.01'), rounding = ROUND_HALF_UP)
        b1=Decimal(str(b)).quantize(Decimal('0.01'), rounding = ROUND_HALF_UP)
        print(f"{z1:<10} {x1:>25} {c1:>28} {v1:>27} {b1:>28}")


    plt.figure(figsize=(10,5))
    plt.plot(months,ost_telo,color="crimson",linewidth=2,label="остаток долга")
    plt.fill_between(months,ost_telo,color="crimson",alpha=0.15)
    plt.xlabel('месяц')
    plt.ylabel('остаток')  
    plt.grid(True, linestyle="--",alpha=0.6)
    plt.legend('')
    plt.tight_layout()
    plt.show()


   

    plt.figure(figsize=(10,5))
    plt.plot(months,pog_perc,color="crimson",linewidth=2,label="Погашение процентов")
    plt.plot(months,pog_telo,color="green",linewidth=2,label="Погашение основного кредита")
    plt.fill_between(months,pog_perc,color="crimson",alpha=0.15)
    plt.fill_between(months,pog_telo,color="green",alpha=0.15)
    plt.xlabel('месяц')
    plt.ylabel('рубли')  
    plt.grid(True, linestyle="--",alpha=0.6)
    plt.legend('')
    plt.tight_layout()
    plt.show()



s = "тело"
n = "лет"
while s == "тело" and n == "лет":
    print("Составляем услвия кредита")
    s = input("Введите сумму кредита (укажите копейки через точку)")
    n = input("Введите на сколько лет взят кредит")
    n1 = input("Введите на сколько месяцев взят кредит")
    p = input("Введите процентную ставку")
    n = srok(n, n1)
    a, b = full(s,n,p)
    print(a,"- плата", b,"- переплата")
    grafs(s,n,p,a)
