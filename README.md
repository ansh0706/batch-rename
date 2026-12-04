# batch-rename

Ferramenta de linha de comando em Python para renomear arquivos em lote usando padrões numerados, com suporte a ordenação, limite de arquivos e backup automático.

Funciona em Linux, macOS e Windows.

## Instalação

Não requer dependências externas — utiliza apenas bibliotecas nativas do Python (`os`, `re`, `shutil`, `sys`).

## Recursos

- Renomeação sequencial baseada em padrão com prefixo e zeros à esquerda (ex: `Foto0001.jpg` ou `arquivo01`)
- Preservação automática da extensão original quando nenhuma extensão fixa é informada no padrão
- Ordenação dos arquivos por nome, data de criação ou tamanho (`-s` / `--sort`)
- Limite máximo de arquivos a serem renomeados (`-n` / `--limit`)
- Criação automática de cópia de segurança na subpasta `_backup` antes de renomear (`-b` / `--backup`)

## Uso

Renomear todos os arquivos de uma pasta mantendo suas extensões originais:

```bash
python3 batch_rename.py ./documentos doc001

```

Renomear as 10 fotos mais antigas com extensão fixa e backup:

```bash
python3 batch_rename.py ./fotos Foto0001.jpg -s date -n 10 -b

```

### Opções

* `dir` — Diretório contendo os arquivos a serem renomeados
* `fmt` — Formato de saída (ex: `File0001.jpg` para extensão fixa ou `myfiles001` para manter a original)
* `-s, --sort` — Critério de ordenação: `name`, `date` ou `size` (padrão: `name`)
* `-n, --limit` — Quantidade máxima de arquivos a renomear
* `-b, --backup` — Salva cópias originais em `_backup` antes de renomear
