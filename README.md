# SPED Cleaner

Script em Python que corrige arquivos SPED (ECD/ECF) corrompidos por problemas de
codificação de caracteres, preparando-os para validação no PVA sem exigir
retrabalho manual.

> ⚠️ Todos os dados, nomes de empresas e trechos de arquivo usados nos exemplos
> abaixo são **fictícios**, criados apenas para fins de demonstração.

## 📖 Sobre o projeto

Uma forma simples de explicar o "porquê" deste script é usando o método **STAR**:

**Situação**
Um arquivo SPED ECD, gerado por um sistema contábil de terceiros, apresentava
falha na hora de validar no PVA. O arquivo misturava quebras de linha soltas
(`\r` sem `\n`), caracteres acentuados gravados em UTF-8 dentro de um arquivo
que o programa validador esperava em ISO-8859-1/Windows-1252, e espaços
sobrando antes do delimitador final de cada registro (`||`). O resultado eram
milhares de erros de leitura, tornando inviável a correção linha por linha.

**Tarefa**
Era preciso higienizar o arquivo inteiro — sem alterar sua estrutura de
registros — corrigindo os bytes corrompidos, removendo lixo de formatação e
mantendo a contagem de linhas o mais próxima possível do arquivo original,
para não perder nenhum registro contábil.

**Ação**
Desenvolvi o `limpar_ecd.py`, um script que processa o arquivo em modo binário
(evitando decodificar erroneamente antes da hora), aplica uma tabela de
substituição para as sequências de bytes corrompidas mais comuns, remove
caracteres não-ASCII residuais, colapsa espaços duplicados e "apara" espaços
soltos antes do `||` final de cada linha — tudo isso registrando quantas
linhas foram lidas e corrigidas, para conferência.

**Resultado**
O arquivo gerado (`_corrigido`) passou na validação do PVA sem erros de
formatação, processando arquivos de dezenas de milhares de linhas em poucos
segundos, sem qualquer edição manual.

## ✨ Funcionalidades

- 🔧 Remove quebras de linha soltas (`\r` sem `\n` associado)
- 🔤 Corrige sequências de bytes corrompidos (mojibake) mais comuns em arquivos
  SPED gerados/reabertos com encoding incorreto
- 🧹 Remove caracteres não-ASCII remanescentes (substituídos por espaço)
- ␣ Colapsa múltiplos espaços em um único espaço
- ✂️ Remove espaços soltos antes do delimitador final `||` de cada linha
- 📊 Mostra estatísticas de linhas lidas/corrigidas e tempo de execução
- 💾 Nunca sobrescreve o arquivo original — sempre gera um novo `*_corrigido`

### Tabela de correções conhecidas

| Bytes corrompidos | Origem provável | Corrigido para |
|---|---|---|
| `\xc7\xc3` | sequência corrompida (ex.: "ÇÃO") | `CA` |
| `\xc3\xa7` | `ç` gravado em UTF-8 | `c` |
| `\xc3\x83` | `Ã` gravado em UTF-8 | `A` |
| `\xc3\xa3` | `ã` gravado em UTF-8 | `a` |
| `\xc3\xa9` | `é` gravado em UTF-8 | `e` |
| `\xc3\xb5` | `õ` gravado em UTF-8 | `o` |
| demais bytes 128–255 | qualquer outro caractere não-ASCII | espaço `" "` |

## 🧪 Exemplo (dados fictícios)

**Antes** (linha de um registro `0000` corrompida):

```
|0000|LECD|LECD|01012024|31122024|COM�RCIO FIC�ICIO DE PRODUTOS LTDA        ||
```

**Depois** de rodar o `limpar_ecd.py`:

```
|0000|LECD|LECD|01012024|31122024|COMERCIO FICTICIO DE PRODUTOS LTDA||
```

Saída no terminal:

```
Lendo: ecd_comercio_ficticio.txt
Linhas originais : 48,213
Linhas corrigidas: 48,213
Tempo             : 1.84s
INFO: Nenhuma quebra de linha detectada.

Arquivo salvo: ecd_comercio_ficticio_corrigido.txt
```

## 🚀 Como usar

### Pré-requisitos

- Python 3.6 ou superior (não há dependências externas)

### Via linha de comando

```bash
python limpar_ecd.py caminho/para/arquivo.txt
```

O arquivo corrigido será salvo ao lado do original, com o sufixo
`_corrigido` (ex.: `arquivo.txt` → `arquivo_corrigido.txt`).

### Via arrastar e soltar (Windows)

1. Baixe `limpar_ecd.py` e `limpar_ecd.bat` para a mesma pasta.
2. Arraste o arquivo `.txt` do SPED sobre o `limpar_ecd.bat`.
3. O arquivo corrigido será gerado na mesma pasta do original.

## 📁 Estrutura do projeto

```
SPED-Cleaner/
├── limpar_ecd.py     # script principal de limpeza
├── limpar_ecd.bat     # atalho para uso via arrastar e soltar (Windows)
└── README.md
```

## ⚠️ Limitações

- Corrige apenas os padrões de corrupção mapeados na tabela acima; encodings
  muito diferentes do observado podem exigir novos padrões de substituição.
- Qualquer caractere não-ASCII que não esteja na tabela de correções é
  substituído por espaço — o script prioriza compatibilidade com o PVA em vez
  de tentar "adivinhar" o caractere original.
- Não substitui o processo de validação oficial: sempre rode o arquivo
  corrigido no PVA (ou no validador do seu sistema) antes de transmitir.

## 🤝 Contribuindo

Encontrou um novo padrão de corrupção de bytes em algum arquivo SPED? Abra uma
issue ou envie um pull request com o padrão encontrado e o trecho (fictício)
que reproduz o problema.

## 📄 Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE) para mais detalhes.
