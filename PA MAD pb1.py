"cau 1"
def next_str(s):
    s = list(s)
    i = len(s) - 1
    
    while i >= 0:
        if  s[i] == 'a':
            s[i] = 'b'
            return ''.join(s)
        elif s[i] == 'b':
            s[i] = 'c'
            return ''.join(s)
        else:
            s[i] = 'a'
            i -= 1      
    return 'a' + ''.join(s)

"cau 2"
def previous_str(s):
    s = list(s)
    i = len(s) - 1
    
    if s == 'a': return None          
    if all(c == 'a' for c in s):
        return 'c' * (len(s) - 1)     
    while i >= 0:
        if   s[i] == 'c':
            s[i] = 'b'
            return ''.join(s)
        elif s[i] == 'b':
            s[i] = 'a'
            return ''.join(s)
        else:
            s[i] = 'c'; i -= 1      
    return ''.join(s)

#Output cau 1 va cau 2
print(next_str("aaa")) #aab
print(next_str("bbb")) #bbc
print(next_str("bab")) #bac

print(previous_str("aab"))    #aaa
print(previous_str("caaa"))   #bccc
print(previous_str("aaaa"))   #ccc
print(previous_str("a"))      #None

"======================================================================="

"cau 3"
def rank(s):
    val = {'a': 0, 'b': 1, 'c': 2}
    r = 0
    for i, c in enumerate(s):
        r += val[c] * (3 ** (len(s) - 1 - i))
    return r

def count_after(s):
    return 3**len(s) - 1 - rank(s)

print(f"count_after('a') = {count_after('a')}")    # 2
print(f"count_after('b') = {count_after('b')}")    # 1
print(f"count_after('c') = {count_after('c')}")    # 0
print(f"count_after('aa') = {count_after('aa')}")   # 8
print(f"count_after('abc') = {count_after('abc')}")  # 21
print(f"count_after('ccc') = {count_after('ccc')}")  # 0

