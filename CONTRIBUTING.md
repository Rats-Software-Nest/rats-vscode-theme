# Como contribuir

A paleta e o mapeamento de sintaxe vêm de `rats-theme`. Edite `palettes/workbench.json` para ajustar a interface e `scripts/theme.py` para ajustar os escopos e seletores. Após uma mudança aprovada na especificação compartilhada, rode `python3 scripts/theme.py --sync` a partir deste projeto.

Execute `npm run generate` e `npm run validate`. Abra os arquivos em [examples](examples/) com o tema ativo e use **Developer: Inspect Editor Tokens and Scopes** para conferir a cor aplicada. Para Rust, confira o exemplo com rust-analyzer ativo e também com o destaque semântico desativado para testar a gramática TextMate. Verifique o terminal, as abas e um diff antes de empacotar.
