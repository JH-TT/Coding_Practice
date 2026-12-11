def isPal(s, n):

    start = 0
    end = len(s) - 1

    while start < end and s[start] == s[end]:
        start += 1
        end -= 1

    if end <= start:
        if len(s) == n:
            return 0
        else:
            return 1
    else:
        if len(s) == n:
            a = isPal(s[start+1:end+1], n)
            b = isPal(s[start:end], n)

            if a == 1 or b == 1:
                return 1
            else:
                return 2
        else:
            return 2

T = int(input())

for _ in range(T):
    s = input()
    print(isPal(s, len(s)))