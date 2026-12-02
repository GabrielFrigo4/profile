#!/usr/bin/env python3
# ----------------------------------------------------------------
# Utility: Editor Settings Generator (VS Code, VSCodium, Antigravity)
# ----------------------------------------------------------------

import os
import sys

ANTIGRAVITY_BLOCK = """\t// ==========================================
\t// ANTIGRAVITY (OPEN VSX MARKETPLACE)
\t// ==========================================
\t"antigravity.marketplaceGalleryItemURL": "https://open-vsx.org/extension",
\t"antigravity.marketplaceExtensionGalleryServiceURL": "https://open-vsx.org/vscode/gallery"
"""


def render_targets(base_text: str) -> dict[str, str]:
    vscode_text = base_text.replace(
        '"python.languageServer": "None"',
        '"python.languageServer": "Pylance"',
        1,
    )
    vscodium_text = base_text
    idx = base_text.rfind("}")
    if idx == -1:
        raise ValueError("Invalid JSONC template: missing closing brace")
    head = base_text[:idx].rstrip()
    if not head.endswith(","):
        head += ","
    antigravity_text = f"{head}\n\n{ANTIGRAVITY_BLOCK}}}\n"
    return {
        "vscode": vscode_text,
        "vscodium": vscodium_text,
        "antigravity": antigravity_text,
    }


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    editors_dir = os.path.dirname(os.path.abspath(__file__))
    common_path = os.path.join(editors_dir, "common", "settings.json")
    with open(common_path, "r", encoding="utf-8") as fh:
        base_text = fh.read()

    targets = render_targets(base_text)
    drifted = []
    for editor_name, rendered in targets.items():
        dst_path = os.path.join(editors_dir, editor_name, "settings.json")
        current = ""
        if os.path.exists(dst_path):
            with open(dst_path, "r", encoding="utf-8") as fh:
                current = fh.read()
        if current != rendered:
            if check_only:
                drifted.append(dst_path)
            else:
                with open(dst_path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(rendered)
                os.chmod(dst_path, 0o644)

    if drifted:
        for path in drifted:
            print(f"DRIFT: {path}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
