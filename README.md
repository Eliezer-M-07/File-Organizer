🇧🇷 Português | [🇺🇸 English](README.en.md)

---
![Image](https://github.com/user-attachments/assets/c930bf31-01d2-4b46-b383-edbbfd4d3012)

### Um script simples em Python para organizar automaticamente arquivos em pastas categorizadas com base na extensão.

---

## Funcionalidades

- Organiza arquivos por tipo (PDFs, imagens, vídeos, etc.)
- Cria automaticamente a estrutura de pastas
- Evita sobrescrita de arquivos (renomeia cópias automaticamente)
- Ignora diretórios e arquivos ocultos
- Permite escolher qualquer pasta como alvo
- Tratamento de erros (permissões e exceções)

---

## Estrutura criada

Ao executar o script, será criada a seguinte estrutura dentro da pasta escolhida:

```
My Archives/
├── Pdfs/
├── Docs/
├── Presentations/
├── Spreadsheets/
├── Texts/
├── Images/
├── Videos/
├── Songs/
├── Zips/
└── Others/
```

---

## Como funciona

O script:

1. Percorre todos os arquivos da pasta selecionada
2. Identifica a extensão de cada arquivo
3. Move o arquivo para a categoria correspondente
4. Caso já exista um arquivo com o mesmo nome:
   - Cria uma cópia com sufixo `_copy1`, `_copy2`, etc.
5. Arquivos não reconhecidos vão para a pasta `Others`

---

## Tecnologias utilizadas

- Python 3
- Bibliotecas padrão:
  - `shutil`
  - `argparse`
  - `pathlib`

---

## Como usar

### 1. Clone o repositório

```bash
git clone https://github.com/Eliezer-M-07/file-organizer.git
cd file-organizer
```

### 2. Execute o script

Organizar a pasta atual:

```bash
python file_organizer.py
```

Criar pasta com nome personalizado:

```bash
python file_organizer.py --name "Nome da minha pasta"
```

Organizar uma pasta específica:

```bash
python file_organizer.py --path /caminho/da/pasta
```

Criar pasta com nome personalizado e organizar uma pasta específica:

```bash
python file_organizer.py --name "Nome da minha pasta" --path /caminho/da/pasta
```

---

## Argumentos

| Argumento | Descrição |
|-----------|-----------|
| `--name` | Criar pasta com nome personalizado (opcional) |
| `--path` | Caminho da pasta a ser organizada (opcional) |

> Se nenhum nome de pasta for fornecido, o script usará "My Archives".  
> Se nenhum caminho for informado, o script usa a pasta atual.

---

## Categorias suportadas

| Categoria | Extensões |
|-----------|-----------|
| Pdfs | `.pdf` |
| Docs | `.docx`, `.doc`, `.odt` |
| Presentations | `.pptx`, `.ppt`, `.odp` |
| Spreadsheets | `.xlsx`, `.xls`, `.ods` |
| Texts | `.txt` |
| Images | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`, `.tiff`, `.ico`, `.jfif` |
| Videos | `.mp4`, `.avi`, `.mkv`, `.mov`, `.flv`, `.webm` |
| Songs | `.mp3`, `.wav`, `.aac`, `.flac`, `.ogg`, `.m4a` |
| Zips | `.zip`, `.rar`, `.7z`, `.tar`, `.gz` |

---

## Observações

- Arquivos ocultos não são movidos
- Pastas não são afetadas
- Certifique-se de ter permissão para mover os arquivos
- Arquivos abertos podem causar erro de permissão

---

## Possíveis melhorias futuras

- Interface gráfica (GUI)
- Suporte a mais tipos de arquivos
- Configuração personalizada de categorias

---

## Contribuição

Sinta-se à vontade para abrir issues ou enviar pull requests!

---

## Licença

Este projeto está sob a licença [MIT](LICENSE).
