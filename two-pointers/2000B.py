import sys
input = sys.stdin.readline

#Seats:   1  2  3  4  5
#Start:   _  _  _  _  _
#Pick 5:  _  _  _  _  X   <- OK 
#Pick 4:  _  _  _  X  X   <- OK 
#Pick 2:  _  X  _  X  X   <- RULE BROKEN! (neighbors 1 and 3 are both empty)


t = int(input())
for _ in range(t):
    n = int(input())
    #a = [int(text) for text in input().split()] it'll work same ig
    a = list(map(int, input().split()))

    occupied = {a[0]}
    valid = True

    for seat in a[1:]:
        if (seat - 1) not in occupied and (seat + 1) not in occupied:
            valid = False
            break
        occupied.add(seat)

# I forgot the capitalization at first glance, so keep these small things in mind ... just don't
    print("YES" if valid else "NO")