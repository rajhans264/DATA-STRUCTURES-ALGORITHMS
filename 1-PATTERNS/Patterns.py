# python Patterns.py
# Pattern 1:
def pattern_one(n):
    for i in range(n):
        for j in range(n):
            print('*', end=' ')
        print()
# pattern_one(5)

# Pattern 2:
def pattern_two(n):
    for i in range(n):
        for j in range(i+1):
            print('*', end=' ')
        print()
# pattern_two(5)

# Pattern 3:
def pattern_three(n):
    for i in range(n):
        for j in range(i):
            print(j+1,end=' ')
        print()
# pattern_three(5)

# Pattern 4:
def pattern_four(n):
    for i in range(n):
        for j in range(i):
            print(i,end=' ')
        print()
# pattern_four(5)

# Pattern 5:
def pattern_five(n):
    for i in range(n):
        for j in range(n-i): #range(n,i,-1) can be used
            print('*', end=' ')
        print()
# pattern_five(5)

# Pattern 6:
def pattern_six(n):
    for i in range(n):
        for j in range(n-i):
            print(j+1,end=' ')
        print()
# pattern_six(5)

# Pattern 7:
def pattern_seven(n):
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for j in range(2*i+1):
            print('*',end=' ')
        for j in range(n-i-1):
            print(' ',end=' ')
        print()
# pattern_seven(5)

# Pattern 8:
def pattern_eight(n):
    for i in range(n):
        for j in range(i):
            print(' ',end=' ')
        for j in range(2*n-(2*i+1)):
            print('*',end=' ')
        for j in range(i):
            print(' ',end=' ')
        print()
# pattern_eight(5)

# Pattern 8: optimised code only for python
def pattern_eight_1(n):
    for i in range(n):
        spaces = '  ' * i
        stars = '* ' * (2*n - (2*i + 1))
        print(spaces + stars)

# Pattern 9:
def pattern_nine(n):
    pattern_seven(n)
    pattern_eight(n)
# pattern_nine(5)

# Pattern 10:
def pattern_ten(n):
    # Top half: 1 to n
    for i in range(1, n + 1):
        print('* ' * i)
    # Middle repeat: n again
    print('* ' * n)
    # Bottom half: n down to 1
    for i in range(n, 0, -1):
        print('* ' * i)
# pattern_ten(5)

# Pattern 10: optimised code only for python
def pattern_ten_1(n):
    for i in range(2*n -1):
        if i<n:
            spaces = '  ' * (n - i - 1)
            stars = '* ' * (2*i + 1)
        else:
            spaces = '  ' * (i - n + 1)
            stars = '* ' * (2*(2*n - i - 1) + 1)
        print(spaces + stars)

# Pattern 10: another approach
def pattern_10(n):
    for i in range(2*n-1):
        stars = i+1 if i<n else 2*n-i-1
        for j in range(stars):
            print('*', end=' ')
        print()
# pattern_10(5)

