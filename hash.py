import hashlib
import hmac
import os
import time

def generate_hash(file_path: str, algorithm: str = "sha256") -> str:
    """ Gera o hash de um arquivo usando o algoritmo escolhido ("SHA256").
    """
    hash_function = getattr (hashlib,algorithm)
    with open (file_path,"rb") as f:
        file_data = f.read()
        file_hash = hash_function (file_data).hexdigest()
        return file_hash
    
def verify_integrity(download_path: str expected_hash: str, algorithm: str = "sha256") -> bool
"""
Verifica a integridade de uum arquivo comparando seu hash com o esperado.
"""
file_hash = generate_hash(dowload_path, algorithm)
print(file_hash)
print(expected_hash)
return file_hash == expected_hash

original_file =""
hash_original_file = generate_hash(original_file)
print (hash_original_file)

copia_file = ""
if (verify_integrity(copia_file, hash_original_file)):
    print("O arquivo baixado está integro!")
else:
    print("ALERTA! : O arquivo baixado foi alterado!")