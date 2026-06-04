n=str(input())
print(n[0], end='')
for i in range(len(n)):
    if n[i]=="-":
        print(n[i+1], end='')
