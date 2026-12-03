"""Build and validate the declarative VS Code theme using the rats-theme snapshot."""

import argparse
import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "themes/rats-original-color-theme.json"
SNAPSHOT = ROOT / "palettes/rats-original.toml"
SHARED = ROOT.parent.parent / "bibliotecas/rats-theme/rats-original.toml"

# Palette and syntax checked against the approved rats Original v0.2 specification.
OFFICIAL_COLORS = dict(line.split() for line in """
charcoal #28211C
cream #EBDBB2
olive #98971A
mustard #D79921
rust #CC4D22
surface #342B25
overlay #40342C
selection #524338
border #766354
muted #A79A89
coral #F08B82
sage #B8C96A
honey #F6D58A
sky #8CB8E8
orchid #D6A1DC
mint #86C9C2
rose #F4B4CC
peach #F4AD85
lavender #C4B5EC
ivory #FFF2D6
bright_coral #FFAAA0
bright_sage #D8E89A
bright_honey #FFE6A6
bright_sky #B4D5FA
bright_orchid #EBC0F0
bright_mint #B3E8DF
""".strip().splitlines())

RUST_GOLD = {
    "variable": "cream",
    "parameter": "cream",
    "operator": "cream",
    "punctuation": "cream",
    "keyword": "coral",
    "string": "sage",
    "number": "peach",
    "type": "honey",
    "function": "bright_honey",
    "macro": "mustard",
    "module": "peach",
    "comment": "muted",
}

TEXTMATE = {
    "variable": """
        variable entity.name.variable variable.other constant.other.caps.rust meta.interpolation.rust
        entity.other.attribute-name support.variable
    """,
    "parameter": "variable.parameter",
    "operator": "keyword.operator",
    "punctuation": "punctuation meta.brace punctuation.definition.interpolation.rust",
    "keyword": """
        keyword storage.modifier storage.type constant.language
        keyword.control.import keyword.control.from markup.heading entity.name.tag
    """,
    "string": """
        string string.regexp constant.character.escape markup.inline.raw
        markup.raw markup.underline.link
    """,
    "number": "constant.numeric punctuation.separator.dot.decimal.rust",
    "type": """
        entity.name.type entity.name.struct entity.name.enum entity.name.trait
        support.type support.class storage.type.primitive.rust storage.type.numeric.rust
        entity.name.type.option.rust entity.name.type.result.rust
    """,
    "function": """
        entity.name.function support.function variable.function
    """,
    "macro": """
        entity.name.function.macro entity.name.function.macro.rules.rust
        entity.name.type.macro.rust support.function.macro
    """,
    "module": "entity.name.namespace entity.name.module support.module meta.use.rust",
    "comment": "comment punctuation.definition.comment",
}

# Parent-child selectors use spaces inside each individual selector.
TEXTMATE_SELECTORS = {
    "function": ["meta.function.call entity.name.function"],
    "string": ["string punctuation.definition.string", "string punctuation.definition.char"],
    "module": ["meta.import.rust variable.other.rust", "meta.use.rust variable.other.rust"],
}

SEMANTIC = {
    "variable": """
        variable property enumMember event constParameter:rust const:rust static:rust label:rust
    """,
    "parameter": "parameter selfKeyword:rust",
    "operator": "operator arithmetic:rust bitwise:rust comparison:rust logical:rust",
    "punctuation": """
        punctuation:rust angle:rust attributeBracket:rust brace:rust bracket:rust colon:rust
        comma:rust dot:rust parenthesis:rust semicolon:rust
    """,
    "keyword": "keyword modifier boolean:rust selfTypeKeyword:rust",
    "string": "string regexp character:rust escapeSequence:rust formatSpecifier:rust",
    "number": "number",
    "type": """
        type class enum interface struct typeParameter builtinType:rust
        typeAlias:rust union:rust
    """,
    "function": "function method",
    "macro": "macro macroBang:rust procMacro:rust",
    "module": "namespace",
    "comment": "comment",
}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Chave duplicada: {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def build_theme(specification, workbench):
    palette = specification["palette"]
    syntax = specification["syntax"]
    if palette != OFFICIAL_COLORS:
        raise ValueError("A paleta deve preservar os 26 valores HEX oficiais.")
    if syntax != RUST_GOLD:
        raise ValueError("O mapeamento de sintaxe diverge do Rust Gold aprovado.")

    colors = {}
    for key, reference in workbench.items():
        role, separator, opacity = reference.partition(":")
        if separator and not re.fullmatch(r"[0-9A-F]{2}", opacity):
            raise ValueError(f"Opacidade inválida em {key}: {reference}")
        colors[key] = palette[role] + opacity

    scopes = set()
    token_colors = []
    for role, selectors in TEXTMATE.items():
        selectors = selectors.split() + TEXTMATE_SELECTORS.get(role, [])
        if len(set(selectors)) != len(selectors) or scopes.intersection(selectors):
            raise ValueError(f"Escopos TextMate duplicados em {role}.")
        scopes.update(selectors)
        token_colors.append({
            "name": role,
            "scope": selectors,
            "settings": {"foreground": palette[syntax[role]]},
        })

    semantic_colors = unique_keys(
        (selector, palette[syntax[role]])
        for role, selectors in SEMANTIC.items()
        for selector in selectors.split()
    )
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": specification["theme"]["name"],
        "type": "dark",
        "semanticHighlighting": True,
        "colors": colors,
        "tokenColors": token_colors,
        "semanticTokenColors": semantic_colors,
    }


def validate_manifest(manifest, specification):
    contribution = {
        "id": specification["theme"]["id"],
        "label": specification["theme"]["name"],
        "uiTheme": "vs-dark",
        "path": "./" + OUTPUT.relative_to(ROOT).as_posix(),
    }
    if manifest["contributes"] != {"themes": [contribution]}:
        raise ValueError("O manifesto deve declarar apenas a contribuição do tema oficial.")
    if (
        manifest.get("name") != "rats-vscode-theme"
        or manifest.get("displayName") != "rats Theme"
        or manifest.get("categories") != ["Themes"]
        or any(key in manifest for key in ("main", "browser", "activationEvents"))
        or not re.fullmatch(r"\^\d+\.\d+\.\d+", manifest["engines"]["vscode"])
        or not re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"])
        or not re.fullmatch(r"[a-z0-9][a-z0-9-]+", manifest["publisher"])
    ):
        raise ValueError("O manifesto não descreve uma extensão de tema declarativa válida.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Confere os arquivos sem modificá-los.")
    mode.add_argument("--sync", action="store_true", help="Atualiza a cópia local a partir de rats-theme.")
    args = parser.parse_args()

    source = SHARED.read_bytes() if args.sync else SNAPSHOT.read_bytes()
    specification = tomllib.loads(source.decode("utf-8"))
    theme = build_theme(specification, read_json(ROOT / "palettes/workbench.json"))
    validate_manifest(read_json(ROOT / "package.json"), specification)
    if args.check:
        if SHARED.is_file() and source != SHARED.read_bytes():
            raise ValueError("A cópia local diverge de rats-theme. Execute novamente com --sync.")
        if read_json(OUTPUT) != theme:
            raise ValueError("O tema gerado está desatualizado. Execute npm run generate.")
        print(f"Paleta, Rust Gold, manifesto e {len(theme['colors'])} cores de interface validados.")
        return
    if args.sync:
        SNAPSHOT.write_bytes(source)
    OUTPUT.write_text(json.dumps(theme, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
