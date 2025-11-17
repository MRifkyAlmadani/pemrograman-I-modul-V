def reverse(n):
    return int(str(n)[::-1])

A, B = map(int, input().split())
C = reverse(A) + reverse(B)
print(reverse(C))