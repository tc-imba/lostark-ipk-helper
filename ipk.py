import hashlib
import math
from pathlib import Path
from renamer import lostark_encrypt

def pad_bytes(data: bytearray, length):
    pad_times = math.ceil(length / len(data))
    data = data * pad_times
    return data[:length]

def xor_bytes(data1, data2):
    assert len(data1) == len(data2)
    return bytearray(a ^ b for a, b in zip(data1, data2))

def ipk_encrypt(file_path: Path, ext_path: str):
    data = bytearray(file_path.read_bytes())
    length = len(data)

    filename = file_path.name.upper()
    if filename.endswith("PNG"):
        filename = filename[:-4]
    else:
        assert 0
    print(filename)

    encrypted_filename = lostark_encrypt(filename).upper() + ".IPK"

    md5_data = (ext_path + encrypted_filename).encode("ascii")
    print(md5_data)

    md5 = bytearray(hashlib.md5(md5_data).digest())
    key = bytearray([215, 72, 177, 34, 17, 68])

    expanded_md5 = pad_bytes(md5, length)
    expanded_key = pad_bytes(key, length)
    xor_key = xor_bytes(expanded_key, expanded_md5)
    encrypted_data = xor_bytes(data, xor_key)

    output_path = file_path.parent / encrypted_filename
    output_path.write_bytes(encrypted_data)


if __name__ == '__main__':
    ipk_encrypt(Path("SPLASH0.png"), "EXT://EXTRES\\SPLASH\\")









