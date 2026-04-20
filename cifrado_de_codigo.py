from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad 
import base64

def encode(key, text):
    cipher = AES.new(key, AES.MODE_CBC)
    text_bytes = cipher.encrypt(pad(text.encode(), AES.block_size))
    VI = base64.b64encode(cipher.iv).decode('utf-8')
    texto_encrypt = base64.b64encode(text_bytes).decode('utf-8')
    return VI, texto_encrypt

Key = get_random_bytes(32)  # 16 bytes for AES-128
print("Ingresa el texto a cifrar:")
texto = input()

iv, texto_encoded = encode(Key, texto)

print("Texto cifrado:", texto_encoded)
print("IV:", iv)