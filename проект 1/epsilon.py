def mach_eps():
    eps = 1.0
    while 1.0 + eps != 1.0:
        eps = eps/2
    return eps
a = mach_eps
print(a)