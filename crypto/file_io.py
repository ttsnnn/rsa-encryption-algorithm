def save_cipherfile(cipher_blocks: list, filename: str):
    with open(filename, 'w') as f:
        for c in cipher_blocks:
            f.write(hex(c)[2:] + "\n")

def load_cipherfile(filename: str) -> list:
    blocks = []
    with open(filename, 'r') as f:
        for line in f:
            s = line.strip()
            if s:
                blocks.append(int(s, 16))
    return blocks

def save_privkey(privkey: dict, filename: str):
    with open(filename, 'w') as f:
        f.write(str(privkey['d']) + "\n")
        f.write(str(privkey['n']) + "\n")

def load_privkey(filename: str) -> dict:
    with open(filename, 'r') as f:
        lines = [x.strip() for x in f if x.strip()]
    if len(lines) < 2:
        raise Exception("Невірний файл приватного ключа")
    return {'d': int(lines[0]), 'n': int(lines[1])}
