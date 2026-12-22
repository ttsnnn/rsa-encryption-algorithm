def int_from_bytes(b: bytes) -> int:
    return int.from_bytes(b, 'big')

def int_to_bytes(x: int) -> bytes:
    length = (x.bit_length() + 7) // 8
    return x.to_bytes(length if length > 0 else 1, 'big')

def rsa_encrypt_bytes(data: bytes, pubkey: dict) -> list:
    n = pubkey['n']
    max_bytes = (n.bit_length() - 1) // 8

    blocks = [data[i:i + max_bytes] for i in range(0, len(data), max_bytes)]
    cipher_blocks = []

    for b in blocks:
        m = int_from_bytes(b)
        if m >= n:
            raise Exception("Блок більший за модуль n")
        c = pow(m, pubkey['e'], n)
        cipher_blocks.append(c)

    return cipher_blocks

def rsa_decrypt_blocks(blocks: list, privkey: dict) -> bytes:
    out = b''
    n = privkey['n']
    d = privkey['d']

    for c in blocks:
        m = pow(c, d, n)
        out += int_to_bytes(m)

    return out
