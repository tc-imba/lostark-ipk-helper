ENCRYPT_TABLE = {
    "Q": ["QP", "QD", "QW", "Q4"],
    "-": ["QL", "QB", "QO", "Q5"],
    "_": ["QC", "QN", "QT", "Q9"],
    "X": ["XU", "XN", "XH", "X3"],
    "!": ["XW", "XS", "XZ", "X0"],
}

def lostark_escape(plaintext):
    plaintext = plaintext.upper()
    ciphertext = ""
    for i, char in enumerate(plaintext):
        if char in ENCRYPT_TABLE:
            data = ENCRYPT_TABLE[char]
            ciphertext += data[len(ciphertext) % len(data)]
        else:
            ciphertext += char
    return ciphertext

def lostark_unescape(ciphertext):

    pass


def lostark_encrypt(plaintext):
    print(plaintext)
    unpadded_length = len(plaintext)
    if unpadded_length < 20:
        plaintext += "!"
        for i in range(20 - unpadded_length - 1):
            plaintext += "."
    print(plaintext)
    plaintext = lostark_escape(plaintext)
    plaintext = list(plaintext)
    print(plaintext)
    ciphertext = ""
    for i, char in enumerate(plaintext):
        char_ascii = ord(char)
        if ord('0') <= char_ascii <= ord('9'):
            char_ascii += 43
        new_char_ascii = (len(plaintext) + 7 * (char_ascii - 65)) % 36 + 65
        if new_char_ascii >= 91:
            new_char_ascii -= 43
        ciphertext += chr(new_char_ascii)
        if i + unpadded_length < len(plaintext) and plaintext[i + unpadded_length] == ".":
            plaintext[i + unpadded_length] = chr(new_char_ascii)
    return ciphertext



print(lostark_encrypt("SPLASH0"))


