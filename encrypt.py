# Sinh viên: LeNguyenTraMy
# STT (k): 13

import sys

def rot_k(s, k):
    out=[]
    for ch in s:
        if 'A' <= ch <= 'Z':
            out.append(chr((ord(ch)-65 + k) % 26 + 65))
        elif 'a' <= ch <= 'z':
            out.append(chr((ord(ch)-97 + k) % 26 + 97))
        else:
            out.append(ch)
    return ''.join(out)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python encrypt.py <plaintext> <k>")
        sys.exit(1)
    plaintext = sys.argv[1]
    try:
        k = int(sys.argv[2])
    except:
        print("k must be an integer")
        sys.exit(1)
    print(rot_k(plaintext, k))
