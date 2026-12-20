table = str.maketrans("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba")

def encode(plain_text):
    res = "".join(char.lower() for char in plain_text if char.isalnum()).translate(table)
    return " ".join(res[i:i + 5] for i in range(0, len(res), 5))


def decode(ciphered_text):
    return ciphered_text.lower().replace(" ", "").translate(table)
