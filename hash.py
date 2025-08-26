import hashlib
import os

def generate_hash(file_path: str, algorithm: str = "sha256") -> str:
    """Gera o hash de um arquivo usando o algoritmo escolhido (ex: 'sha256')."""
    try:
        hash_function = getattr(hashlib, algorithm)
        with open(file_path, "rb") as f:
            file_data = f.read()
            file_hash = hash_function(file_data).hexdigest()
            return file_hash
    except FileNotFoundError:
        print(f"Erro: Arquivo '{file_path}' não encontrado!")
        return None
    except Exception as e:
        print(f"Erro ao gerar hash: {e}")
        return None

def verify_integrity(download_path: str, expected_hash: str, algorithm: str = "sha256") -> bool:
    """
    Verifica a integridade de um arquivo comparando seu hash com o esperado.
    """
    file_hash = generate_hash(download_path, algorithm)
    if file_hash is None:
        return False
    
    print(f"Hash do arquivo: {file_hash}")
    print(f"Hash esperado:  {expected_hash}")
    return file_hash == expected_hash

def main():
    """Função principal para demonstrar o uso"""
    print("=== DEMONSTRAÇÃO DE VERIFICAÇÃO DE HASH ===\n")
    
    # Caminhos corrigidos usando barras normais
    original_file = "teste.txt"
    
    # Verificar se o arquivo original existe
    if not os.path.exists(original_file):
        print(f"❌ Arquivo '{original_file}' não encontrado!")
        print("   Certifique-se de que o arquivo existe no diretório atual.")
        return
    
    print(f"1. Gerando hash do arquivo original '{original_file}':")
    hash_original_file = generate_hash(original_file)
    
    if hash_original_file is None:
        print("   ❌ Falha ao gerar hash do arquivo original!")
        return
    
    print(f"   Hash SHA-256: {hash_original_file}\n")
    
    # Criar uma cópia do arquivo para teste
    copia_file = "copia.txt"
    try:
        with open(original_file, 'r', encoding='utf-8') as source:
            with open(copia_file, 'w', encoding='utf-8') as target:
                target.write(source.read())
        print(f"2. Arquivo '{copia_file}' criado como cópia de '{original_file}'")
    except Exception as e:
        print(f"   ❌ Erro ao criar cópia: {e}")
        return
    
    # Verificar integridade da cópia
    print(f"\n3. Verificando integridade da cópia '{copia_file}':")
    if verify_integrity(copia_file, hash_original_file):
        print("   ✅ O arquivo está íntegro!")
    else:
        print("   ❌ ALERTA! O arquivo foi alterado!")
    
    # Demonstrar alteração do arquivo
    print(f"\n4. Alterando o arquivo '{copia_file}' para demonstrar detecção de mudanças:")
    try:
        with open(copia_file, 'w', encoding='utf-8') as f:
            f.write("Conteúdo alterado para demonstrar detecção de mudanças!")
        print("   Arquivo alterado com sucesso!")
        
        # Verificar novamente (deve falhar)
        print(f"\n5. Verificando integridade após alteração:")
        if verify_integrity(copia_file, hash_original_file):
            print("   ✅ O arquivo ainda está íntegro!")
        else:
            print("   ❌ ALERTA! Mudança detectada - arquivo não está mais íntegro!")
    except Exception as e:
        print(f"   ❌ Erro ao alterar arquivo: {e}")
    
if __name__ == "__main__":
    main()
