import argparse
from typing import List

# Test parameter S-box (CryptoPro default test set)
SBOX = [
    [4, 10, 9, 2, 13, 8, 0, 14, 6, 11, 1, 12, 7, 15, 5, 3],
    [14, 11, 4, 12, 6, 13, 15, 10, 2, 3, 8, 1, 0, 7, 5, 9],
    [5, 8, 1, 13, 10, 3, 4, 2, 14, 15, 12, 7, 6, 0, 9, 11],
    [7, 13, 10, 1, 0, 8, 9, 15, 14, 4, 6, 12, 11, 2, 5, 3],
    [6, 12, 7, 1, 5, 15, 13, 8, 4, 10, 9, 14, 0, 3, 11, 2],
    [4, 11, 10, 0, 7, 2, 1, 13, 3, 6, 8, 5, 9, 12, 15, 14],
    [13, 11, 4, 1, 3, 15, 5, 9, 0, 10, 14, 7, 6, 8, 2, 12],
    [1, 15, 13, 0, 5, 7, 10, 4, 9, 2, 3, 14, 6, 11, 8, 12],
]


def add32(a: int, b: int) -> int:
    return (a + b) & 0xFFFFFFFF


def f_round(x: int, k: int) -> int:
    s_input = add32(x, k)
    y = 0
    for i in range(8):
        nibble = (s_input >> (4 * i)) & 0xF
        y |= SBOX[i][nibble] << (4 * i)
    return ((y << 11) | (y >> (32 - 11))) & 0xFFFFFFFF


def encrypt_block(block: int, key_parts: List[int]) -> int:
    n1 = (block >> 32) & 0xFFFFFFFF
    n2 = block & 0xFFFFFFFF
    for i in range(24):
        n1, n2 = n2, n1 ^ f_round(n2, key_parts[i % 8])
    for i in range(8):
        n1, n2 = n2, n1 ^ f_round(n2, key_parts[7 - i])
    return (n2 << 32) | n1  # no final swap


def decrypt_block(block: int, key_parts: List[int]) -> int:
    n1 = (block >> 32) & 0xFFFFFFFF
    n2 = block & 0xFFFFFFFF
    for i in range(8):
        n1, n2 = n2, n1 ^ f_round(n2, key_parts[i])
    for i in range(24):
        n1, n2 = n2, n1 ^ f_round(n2, key_parts[7 - (i % 8)])
    return (n2 << 32) | n1


def parse_key256(hex_key: str) -> List[int]:
    key_int = int(hex_key, 16)
    if key_int.bit_length() > 256:
        raise ValueError("Ключ довший за 256 біт")
    key_bytes = key_int.to_bytes(32, byteorder="big")
    parts = []
    for i in range(0, 32, 4):
        parts.append(int.from_bytes(key_bytes[i:i+4], "big"))
    return parts


def parse_block(hex_block: str) -> int:
    val = int(hex_block, 16)
    if val.bit_length() > 64:
        raise ValueError("Блок довший за 64 біти")
    return val


def main() -> None:
    ap = argparse.ArgumentParser(description="GOST 28147-89 (ECB, один блок)")
    ap.add_argument("mode", choices=["encrypt", "decrypt"])
    ap.add_argument("--block", required=True, help="64-бітний блок у hex")
    ap.add_argument("--key", required=True, help="256-бітний ключ у hex")
    args = ap.parse_args()
    try:
        key_parts = parse_key256(args.key)
        block = parse_block(args.block)
        if args.mode == "encrypt":
            out = encrypt_block(block, key_parts)
        else:
            out = decrypt_block(block, key_parts)
    except ValueError as exc:
        raise SystemExit(str(exc))
    print(f"{out:016X}")


if __name__ == "__main__":
    main()
