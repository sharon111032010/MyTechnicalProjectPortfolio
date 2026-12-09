for a in range(1,1000):
    for b in range(1,1000):
        c=1000-b-a
        if c**2==b*b+a*a and a>b:
            print(a*b*c)
        

