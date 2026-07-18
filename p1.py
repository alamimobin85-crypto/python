

s = str(input("رشته خود را وارد کنید:"))
d = 0
o = 0
A = [False] * len(s)

for i in range(len(s)):
    p = 0

    if  A[i]==False:
        for j in range(len(s)):
            if s[i] == s[j]:
                p += 1
                A[j] = True

        if p >= 2:
            o += 1
        if p==1:
            d += 1

print(d)
print(o)


