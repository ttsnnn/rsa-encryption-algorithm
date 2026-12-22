from crypto.primality import is_probable_prime
import secrets
import math

def generate_prime(bits: int) -> int:
    while True:
        p = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(p):
            return p

def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1

def modinv(a, m):
    g, x, _ = egcd(a, m)
    if g != 1:
        raise Exception("Inverse does not exist")
    return x % m

def generate_rsa_keys(bits: int = 1024):
    e = 65537
    half = bits // 2

    p = generate_prime(half)
    q = generate_prime(half)
    while q == p:
        q = generate_prime(half)

    n = p * q
    phi = (p - 1) * (q - 1)

    if math.gcd(e, phi) != 1:
        return generate_rsa_keys(bits)

    d = modinv(e, phi)

    return {'n': n, 'e': e, 'd': d, 'p': p, 'q': q}
