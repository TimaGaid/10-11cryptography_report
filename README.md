# Лабораторна 7 — DES і ГОСТ 28147-89

Два блокові шифри у режимі ECB для одного 64-бітного блока. Вводьте/отримуйте дані у hex.

## Файли
- `des_cipher.py` — реалізація стандартного DES (64-бітний блок, 64-бітний ключ із паритетом). CLI: `encrypt`/`decrypt`, параметри `--block` і `--key` у hex.
- `gost_cipher.py` — реалізація ГОСТ 28147-89 (64-бітний блок, 256-бітний ключ, 32 раунди) з тестовим набором S-блоків (CryptoPro test). CLI: `encrypt`/`decrypt`, параметри `--block` і `--key` у hex.

## Приклади

DES тест із методички:
```bash
python des_cipher.py encrypt --block 0123456789ABCDEF --key 133457799BBCDFF1
# 85E813540F0AB405
python des_cipher.py decrypt --block 85E813540F0AB405 --key 133457799BBCDFF1
# 0123456789ABCDEF
```

ГОСТ (перевірка шифрування/дешифрування):
```bash
KEY=000102030405060708090A0B0C0D0E0F101112131415161718191A1B1C1D1E1F
python gost_cipher.py encrypt --block 0000000000000000 --key $KEY
# 7D4D1051CFAE1871
python gost_cipher.py decrypt --block 7D4D1051CFAE1871 --key $KEY
# 0000000000000000
```

## Вимоги
- Python 3.10+
- Без зовнішніх залежностей.
