#1=============================================
# M[00 01]   N[00 01]
#  [10 01]    [10 01]
# M x N = [(00x00 + 01x10) (00x01 + 01x11)]
#         [(10x00 + 11x10) (10x01 + 11x11)]
#1=============================================
def product(M,N):
    c = [[0,0],[0,0]]    
    for i in range(2):
        for j in range(2):
            for k in range(2):
                a = M[i][k] * N[k][j]                
                c[i][j] = c[i][j] + a
    return c
            

#2=============================================
def minus(M,N):
    c = [[0,0],[0,0]]
    for i in range(2):
        for j in range(2):
            c[i][j] = M[i][j] - N[i][j]
    return c


def add(M,N):
    c = [[0,0],[0,0]]
    for i in range(2):
        for j in range(2):
            c[i][j] = M[i][j] + N[i][j]
    return c


def scalar(M,k):
    c = [[0,0],[0,0]]
    for i in range(2):
        for j in range(2):
            c[i][j] = k * M[i][j]
    return c


def compute(n):
    A = [[1, 3], [2, -1]]
    B = [[2, 1], [1, 4]]

    # X1 = A - B√7 ⇒ A1 = A, B1 = -B
    A_n = A
    B_n = scalar(B, -1)

    if n == 1:
        return A_n, B_n

    for _ in range(2, n+1):
        A_old = A_n
        B_old = B_n

        # A_new = A_old*A + 7*B_old*B
        t1 = product(A_old, A)
        t2 = product(B_old, B)
        t2 = scalar(t2, 7)
        A_n = add(t1, t2)

        # B_new = B_old*A - A_old*B
        t3 = product(B_old, A)
        t4 = product(A_old, B)
        B_n = minus(t3, t4)

    return A_n, B_n


# test
A3, B3 = compute(3)
print(A3)
print(B3)