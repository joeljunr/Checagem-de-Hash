# Sistema de Verificação de Hash

Este projeto implementa um sistema para gerar e verificar hashes de arquivos, permitindo verificar a integridade dos dados.

## Funcionalidades

- **Geração de Hash**: Gera hash de arquivos usando algoritmos como SHA-256
- **Verificação de Integridade**: Compara hash de arquivo com um valor esperado
- **Múltiplos Algoritmos**: Suporte para diferentes algoritmos de hash (MD5, SHA-1, SHA-256, etc.)

## Como Usar

### 1. Teste Automático
Execute o script sem parâmetros para testar automaticamente:
```bash
python hash.py
```

### 2. Gerar Hash de um Arquivo Específico
```bash
python hash.py caminho/do/arquivo.txt
```

### 3. Usar Algoritmo Específico
```bash
python hash.py caminho/do/arquivo.txt md5
```

## Exemplo de Uso no Código

```python
from hash import generate_hash, verify_integrity

# Gerar hash de um arquivo
hash_value = generate_hash("meu_arquivo.txt", "sha256")

# Verificar integridade
is_valid = verify_integrity("meu_arquivo.txt", hash_value, "sha256")
```

## Algoritmos Suportados

- MD5
- SHA-1
- SHA-256 (padrão)
- SHA-512
- E outros algoritmos disponíveis no módulo `hashlib`

## Arquivo de Teste

O arquivo `teste.txt` foi criado para demonstrar a funcionalidade. Execute o script para ver o teste em ação!
