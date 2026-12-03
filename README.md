# rats Theme para Visual Studio Code

**rats Original** é o tema escuro do ecossistema rats para VS Code. A interface usa fundo marrom carvão, texto creme, ações em oliva e foco em mostarda. O mapeamento de sintaxe Rust Gold segue a especificação v0.2 do tema.

## Instalação e atualização

No VS Code, execute **Extensions: Install from VSIX...** na paleta de comandos e selecione o arquivo da versão desejada. No terminal, o procedimento equivalente é:

```sh
code --install-extension dist/rats-vscode-theme-0.1.0.vsix
```

Abra **Preferences: Color Theme** e selecione **rats Original**. Para atualizar, instale o pacote da nova versão e, se solicitado, recarregue a janela. Em caso de conflito com o pacote experimental anterior, desative-o e selecione o tema desta extensão pelo identificador `rats-original`.

## Fonte

Baixe **Monaspace** no projeto [Nerd Fonts](https://www.nerdfonts.com/font-downloads), extraia o pacote e instale no sistema a variante **Monaspice Xe Nerd Font Mono**. Reinicie o VS Code após instalar a fonte. A fonte é opcional para usar o tema.

Estas preferências são sugestões e podem ser adicionadas manualmente às configurações do usuário:

```json
{
  "editor.fontFamily": "'Monaspice Xe Nerd Font Mono', monospace",
  "editor.fontLigatures": true,
  "editor.fontSize": 14,
  "editor.lineHeight": 22,
  "terminal.integrated.fontFamily": "Monaspice Xe Nerd Font Mono",
  "terminal.integrated.fontSize": 14,
  "terminal.integrated.lineHeight": 1.2
}
```

## Paleta oficial

| Cor | HEX |
| --- | --- |
| `charcoal` | `#28211C` |
| `cream` | `#EBDBB2` |
| `olive` | `#98971A` |
| `mustard` | `#D79921` |
| `rust` | `#CC4D22` |
| `surface` | `#342B25` |
| `overlay` | `#40342C` |
| `selection` | `#524338` |
| `border` | `#766354` |
| `muted` | `#A79A89` |
| `coral` | `#F08B82` |
| `sage` | `#B8C96A` |
| `honey` | `#F6D58A` |
| `sky` | `#8CB8E8` |
| `orchid` | `#D6A1DC` |
| `mint` | `#86C9C2` |
| `rose` | `#F4B4CC` |
| `peach` | `#F4AD85` |
| `lavender` | `#C4B5EC` |
| `ivory` | `#FFF2D6` |
| `bright_coral` | `#FFAAA0` |
| `bright_sage` | `#D8E89A` |
| `bright_honey` | `#FFE6A6` |
| `bright_sky` | `#B4D5FA` |
| `bright_orchid` | `#EBC0F0` |
| `bright_mint` | `#B3E8DF` |

## Destaque Rust Gold

| Elemento | Cor | HEX |
| --- | --- | --- |
| Fundo | `charcoal` | `#28211C` |
| Texto padrão | `cream` | `#EBDBB2` |
| Variáveis | `cream` | `#EBDBB2` |
| Parâmetros | `cream` | `#EBDBB2` |
| Operadores | `cream` | `#EBDBB2` |
| Pontuação | `cream` | `#EBDBB2` |
| Palavras reservadas | `coral` | `#F08B82` |
| Strings | `sage` | `#B8C96A` |
| Números | `peach` | `#F4AD85` |
| Tipos e estruturas | `honey` | `#F6D58A` |
| Funções e métodos | `bright_honey` | `#FFE6A6` |
| Macros | `mustard` | `#D79921` |
| Módulos e namespaces | `peach` | `#F4AD85` |
| Comentários | `muted` | `#A79A89` |

## Terminal integrado

| ANSI | Normal | Brilhante |
| --- | --- | --- |
| Preto | `charcoal` · `#28211C` | `muted` · `#A79A89` |
| Vermelho | `coral` · `#F08B82` | `bright_coral` · `#FFAAA0` |
| Verde | `sage` · `#B8C96A` | `bright_sage` · `#D8E89A` |
| Amarelo | `honey` · `#F6D58A` | `bright_honey` · `#FFE6A6` |
| Azul | `sky` · `#8CB8E8` | `bright_sky` · `#B4D5FA` |
| Magenta | `orchid` · `#D6A1DC` | `bright_orchid` · `#EBC0F0` |
| Ciano | `mint` · `#86C9C2` | `bright_mint` · `#B3E8DF` |
| Branco | `cream` · `#EBDBB2` | `ivory` · `#FFF2D6` |

O mapeamento ANSI é uma escolha desta implementação para VS Code.

## Geração, validação e empacotamento

Use Python 3.11 ou posterior, Node.js 20 e npm. A extensão funciona sem dependências em tempo de execução.

```sh
npm install
npm run generate
npm run validate
mkdir -p dist
npm run package
```

O comando de empacotamento usa `@vscode/vsce`. A especificação compartilhada fica em `software/bibliotecas/rats-theme/rats-original.toml`. A cópia em [palettes/rats-original.toml](palettes/rats-original.toml) permite gerar o tema em um clone independente. Dentro do ecossistema rats, use `python3 scripts/theme.py --sync` para alinhar a cópia à biblioteca.

Veja os [exemplos de sintaxe](examples/) e o [guia de contribuição](CONTRIBUTING.md) para verificar as cores no editor.

## Licenças

A licença de distribuição do projeto está pendente de definição. A fonte é distribuída separadamente e segue a licença indicada pelo projeto Nerd Fonts. A inclusão do ícone oficial depende da identificação do arquivo aprovado e da verificação da licença correspondente.
