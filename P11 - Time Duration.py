n = int(input())

for i in range(n):
    sh, sm, eh, em = map(int, input().split())

    end_total = eh * 60 + em
    start_total = sh * 60 + sm
    diff = end_total - start_total

    hh = diff // 60
    mm = diff % 60

    print(hh, mm)
