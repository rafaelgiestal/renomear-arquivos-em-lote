# Renomear Arquivos em Lote (Python)

Renomeia centenas de arquivos de uma vez: fotos, notas fiscais, documentos escaneados. Antes de mexer em qualquer coisa, mostra a prévia. E se der arrependimento, desfaz.

## Instalação

Precisa do [Python 3.9 ou mais novo](https://www.python.org/downloads/). Na pasta do projeto:

```bash
# não precisa instalar nada, só Python
```

## Exemplos

```bash
# prévia: fotos numeradas com prefixo
python renomear.py "C:/Fotos/Viagem" --extensao jpg --prefixo viagem_ --numerar --so-numero

# troca um texto, tira acentos, espaços viram _ e tudo minúsculo
python renomear.py ./documentos --trocar "NF-" "nota_" --sem-acentos --espacos _ --minusculas

# quando a prévia estiver certa, aplica
python renomear.py ./documentos --sem-acentos --espacos _ --aplicar

# voltou atrás? desfaz
python renomear.py ./documentos --desfazer
```

Saída da prévia:

```
foto 2.jpg  ->  viagem_001.jpg
Foto Viagem Ção.JPG  ->  viagem_002.jpg

Prévia de 2 arquivo(s). Rode de novo com --aplicar para renomear.
```

## Opções

| Opção | O que faz |
|---|---|
| `--extensao jpg,png` | só esses tipos de arquivo |
| `--prefixo` / `--sufixo` | texto no começo ou no fim do nome |
| `--trocar DE PARA` | troca um trecho do nome |
| `--regex PADRAO TROCA` | troca usando expressão regular |
| `--sem-acentos` | remove acentos e cedilha |
| `--espacos _` | troca espaços pelo caractere escolhido |
| `--minusculas` | nome e extensão em minúsculas |
| `--numerar` | acrescenta 001, 002... (`--inicio` e `--digitos` ajustam) |
| `--so-numero` | o nome vira só o número |
| `--aplicar` | renomeia de verdade |
| `--desfazer` | volta os nomes originais |

## Segurança

- Nada é alterado sem `--aplicar`.
- Se dois arquivos fossem ficar com o mesmo nome, ou se o nome novo já existir na pasta, ele para e avisa.
- Grava `desfazer_renomeacao.csv` com o nome antigo e o novo de cada arquivo.

## Licença

MIT. Pode usar, copiar e adaptar à vontade, inclusive em trabalho comercial.

---

Feito por **Rafael Maciel**, analista de dados. Se isso te ajudou, deixa uma ⭐ no repositório. Precisa de uma versão sob medida? Me chama no [LinkedIn](https://www.linkedin.com/in/rafaelmaciel-dados/).
