import re
import sys
import os
import time

def limpar_ecd(input_path):
    base, ext = os.path.splitext(input_path)
    output_path = base + "_corrigido" + (ext if ext else ".txt")

    print(f"Lendo: {input_path}")
    with open(input_path, "rb") as f:
        content = f.read()

    linhas_original = len(content.splitlines())
    print(f"Linhas originais : {linhas_original:,}")

    start = time.time()

    # remove \r soltos (Chr(13) sem \n seguinte)
    content = re.sub(b'\r(?!\n)', b'', content)

    # substitui sequencias de bytes corrompidos conhecidas
    content = content.replace(b'\xc7\xc3', b'CA')   # CAO
    content = content.replace(b'\xc3\xa7', b'c')    # ç UTF-8
    content = content.replace(b'\xc3\x83', b'A')    # Ã UTF-8
    content = content.replace(b'\xc3\xa3', b'a')    # ã UTF-8
    content = content.replace(b'\xc3\xa9', b'e')    # é UTF-8
    content = content.replace(b'\xc3\xb5', b'o')    # õ UTF-8

    # substitui bytes nao-ASCII restantes (128-255) por espaco
    tabela = bytes(range(128)) + b' ' * 128
    content = content.translate(tabela)

    # colapsa multiplos espacos consecutivos em um unico espaco
    linhas = content.split(b'\n')
    linhas = [re.sub(b' {2,}', b' ', l) for l in linhas]
    content = b'\n'.join(linhas)

    # remove espacos antes do || final de cada linha
    linhas = content.split(b'\n')
    linhas_limpas = []
    for linha in linhas:
        linha = linha.rstrip(b'\r')
        if linha.endswith(b'||'):
            linha = linha[:linha.rfind(b'||')].rstrip() + b'||'
        linhas_limpas.append(linha)
    content = b'\n'.join(linhas_limpas)

    linhas_corrigido = len(content.splitlines())
    elapsed = time.time() - start

    print(f"Linhas corrigidas: {linhas_corrigido:,}")
    print(f"Tempo             : {elapsed:.2f}s")

    if linhas_original != linhas_corrigido:
        diff = linhas_original - linhas_corrigido
        print(f"INFO: {diff:,} quebras de linha removidas (esperado).")
    else:
        print("INFO: Nenhuma quebra de linha detectada.")

    with open(output_path, "wb") as f:
        f.write(content)

    print(f"\nArquivo salvo: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: arraste o arquivo TXT sobre o limpar_ecd.bat")
        print("     ou: python limpar_ecd.py <arquivo.txt>")
        sys.exit(1)

    input_path = sys.argv[1]

    if not os.path.exists(input_path):
        print(f"Arquivo nao encontrado: {input_path}")
        sys.exit(1)

    limpar_ecd(input_path)
    input("\nPressione Enter para fechar...")
