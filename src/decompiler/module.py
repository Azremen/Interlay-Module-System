"""
Full module decompile orchestrator.

Produces a consistent IR output set from a module txt folder:
- scripts.json
- texts.json
- module_bundle.json
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from src.decompiler.scripts import ScriptsDecompiler
from src.decompiler.symbols import ModuleLookup
from src.decompiler.texts import TextResourcesDecompiler
from src.ir0 import ModuleBundle, ScriptsDocument, TextResourcesDocument


@dataclass
class ModuleDecompileResult:
    scripts_path: Path
    texts_path: Path
    bundle_path: Path
    scripts_count: int
    texts_count: int


class ModuleDecompiler:
    """Run all currently supported decompilers for a module folder."""

    def __init__(self, module_root: str):
        self.module_root = Path(module_root)
        self.lookup = ModuleLookup(str(self.module_root))

    def _validate_inputs(self) -> None:
        self.lookup.require_files(["scripts.txt", "strings.txt", "quick_strings.txt"])

    def decompile(
        self,
        output_ir0_dir: str,
        merge_quick_strings: bool = True,
    ) -> ModuleDecompileResult:
        self._validate_inputs()

        out_dir = Path(output_ir0_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        scripts_path = out_dir / "scripts.json"
        texts_path = out_dir / "texts.json"
        bundle_path = out_dir / "module_bundle.json"

        # 1) Texts first (scripts decompile needs symbol tables to resolve ids)
        text_doc = TextResourcesDecompiler(lookup=self.lookup).decompile_module_folder(
            merge_quick_strings=merge_quick_strings,
        )
        text_doc.save(str(texts_path))

        # 2) Scripts with symbolized references
        scripts_txt = self.module_root / "scripts.txt"
        scripts_doc = ScriptsDecompiler(lookup=self.lookup)
        scripts_doc.decompile_file(str(scripts_txt), str(scripts_path))

        # 3) Bundle snapshot
        bundle = ModuleBundle()
        bundle.upsert(ScriptsDocument.load(str(scripts_path)).to_module_document())
        bundle.upsert(TextResourcesDocument.load(str(texts_path)).to_module_document())
        bundle.save(str(bundle_path))

        return ModuleDecompileResult(
            scripts_path=scripts_path,
            texts_path=texts_path,
            bundle_path=bundle_path,
            scripts_count=len(ScriptsDocument.load(str(scripts_path)).scripts),
            texts_count=len(text_doc.entries),
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Decompile a module txt folder into IR files."
    )
    parser.add_argument("module_root", help="Folder containing scripts.txt, strings.txt, quick_strings.txt")
    parser.add_argument("output_ir0_dir", help="Output IR directory")
    parser.add_argument(
        "--keep-quick-strings",
        action="store_true",
        help="Keep quick strings split instead of merged representation",
    )
    args = parser.parse_args()

    result = ModuleDecompiler(args.module_root).decompile(
        args.output_ir0_dir,
        merge_quick_strings=not args.keep_quick_strings,
    )

    print(f"Scripts IR: {result.scripts_path} ({result.scripts_count} scripts)")
    print(f"Texts IR:   {result.texts_path} ({result.texts_count} entries)")
    print(f"Bundle IR:  {result.bundle_path}")


if __name__ == "__main__":
    main()
