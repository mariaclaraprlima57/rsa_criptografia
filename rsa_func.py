import os
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding

PRIVATE_KEY_FILE = "private_key.pem"
PUBLIC_KEY_FILE = "public_key.pem"
ENCRYPTED_FILE = "mensagem_encriptada.bin"



def gerar_chaves():
    """Gera e salva um novo par de chaves RSA"""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()

    with open(PRIVATE_KEY_FILE, "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption()
        ))

    with open(PUBLIC_KEY_FILE, "wb") as f:
        f.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ))

    print("\nNovas chaves RSA geradas e salvas!\n")


def carregar_chave(arquivo, privada=False):
    """Carrega chave RSA a partir de arquivo PEM"""
    with open(arquivo, "rb") as f:
        if privada:
            return serialization.load_pem_private_key(f.read(), password=None)
        return serialization.load_pem_public_key(f.read())


def encriptar(mensagem: str) -> bytes:
    public_key = carregar_chave(PUBLIC_KEY_FILE)
    return public_key.encrypt(
        mensagem.encode("utf-8"),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )


def decriptar(ciphertext: bytes) -> str:
    private_key = carregar_chave(PRIVATE_KEY_FILE, privada=True)
    return private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    ).decode("utf-8")
