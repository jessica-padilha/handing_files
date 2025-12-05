# handing_files
Pequeno programa em Python para gerenciar um arquivo de vocabulário (`vocabulary.txt`).

Ele permite **ler**, **adicionar** e **limpar** palavras do arquivo, com mensagens exibidas no estilo de máquina de escrever através da função `efeito_digi`.
---

## Funcionalidades

- **Ler o arquivo:** Exibe todo o conteúdo do arquivo `vocabulary.txt`.
- **Adicionar palavras:** Permite inserir novas palavras ou expressões ao arquivo, confirmando cada adição com um efeito de digitação.
- **Limpar o arquivo:** Apaga todo o conteúdo do arquivo.
- **Interface interativa:** Menu simples no terminal para escolher a ação desejada.

---
O programa possui quatro funções principais:

    1. efeito_digi(texto): Exibe o texto com efeito de máquina de escrever.

    2. read_file(): Lê o conteúdo de vocabulary.txt e o exibe com efeito de digitação.
    
    3. write_on_file(): Permite adicionar palavras ao arquivo com confirmação de sucesso.
    
    4. clear_file(): Limpa completamente o conteúdo do arquivo.

---
Observações:
    • O arquivo vocabulary.txt será criado automaticamente na primeira execução do programa, se não existir.
    • Todas as palavras adicionadas são armazenadas em linhas separadas.
    • O efeito de digitação pode ser ajustado alterando o tempo de time.sleep() na função efeito_digi.

