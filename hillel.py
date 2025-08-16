num = int(input("Enter a 5-symb number: "))
i1 = num // 10000
i2 = (num // 1000) % 10
i3 = (num // 100) % 10
i4 = (num // 10) % 10
i5 = num % 10
reverse = i5 * 10000 + i4 * 1000 + i3 * 100 + i2 * 10 + i1
print(reverse)
# 10000*1,1000*2, 100*3, 10*4, 1*5 = 12345

