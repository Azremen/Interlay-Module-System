"""
Full module decompile orchestrator.

Produces a consistent IR output set from a module txt folder:
- scripts.json
- texts.json
- simple_triggers.json / triggers.json when those source files exist
- registered entity-record documents when their source files exist
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path

from src.decompiler.scripts import ScriptsDecompiler
from src.decompiler.symbols import ModuleLookup
from src.decompiler.texts import TextResourcesDecompiler
from src.catalog import TRIGGER_FORMATS
from src.catalog import ENTITY_FORMATS, load_handler
from src.ir0 import ScriptsDocument


@dataclass
class ModuleDecompileResult:
    scripts_path: Path
    texts_path: Path
    scripts_count: int
    texts_count: int
    trigger_counts: dict[str, int] = field(default_factory=dict)
    mission_templates_count: int = 0
    presentations_count: int = 0
    global_variables_count: int = 0
    scene_props_count: int = 0
    troops_count: int = 0
    record_counts: dict[str, int] = field(default_factory=dict)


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
        variables = self.lookup.global_variables()
        (out_dir / 'variables.json').write_text(variables.to_json(), encoding='utf-8')

        # 1) Texts first (scripts decompile needs symbol tables to resolve ids)
        text_doc = TextResourcesDecompiler(lookup=self.lookup).decompile_module_folder(
            merge_quick_strings=merge_quick_strings,
        )
        text_doc.save(str(texts_path))

        # 2) Scripts with symbolized references
        scripts_txt = self.module_root / "scripts.txt"
        scripts_doc = ScriptsDecompiler(lookup=self.lookup)
        scripts_doc.decompile_file(str(scripts_txt), str(scripts_path))
        script_ids = [script.id for script in scripts_doc.scripts_file.scripts]
        trigger_counts = {}
        for kind in TRIGGER_FORMATS:
            source = self.module_root / f'{kind}.txt'
            if source.exists():
                document = load_handler(TRIGGER_FORMATS[kind].decompiler)(self.lookup).decompile_file(
                    source, out_dir / f'{kind}.json', script_ids,
                )
                trigger_counts[kind] = len(document.records)
        record_counts = {}
        for kind, spec in ENTITY_FORMATS.items():
            source = self.module_root / spec.filename
            if source.exists():
                document = load_handler(spec.decompiler)(self.lookup).decompile_file(source, out_dir / spec.ir_file, script_ids)
                record_counts[kind] = len(document.records)

        return ModuleDecompileResult(
            scripts_path=scripts_path,
            texts_path=texts_path,
            scripts_count=len(ScriptsDocument.load(str(scripts_path)).scripts),
            texts_count=len(text_doc.entries),
            trigger_counts=trigger_counts,
            mission_templates_count=record_counts.get('mission_templates', 0),
            presentations_count=record_counts.get('presentations', 0),
            global_variables_count=len(variables.records),
            scene_props_count=record_counts.get('scene_props', 0),
            troops_count=record_counts.get('troops', 0),
            record_counts=record_counts,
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
    for kind, count in result.trigger_counts.items():
        print(f'{kind} IR: {Path(args.output_ir0_dir) / (kind + ".json")} ({count} triggers)')
    print(f'Mission templates: {result.mission_templates_count}')
    print(f'Presentations: {result.presentations_count}')
    print(f'Global names: {result.global_variables_count} (variables.txt is optional)')
    print(f'Scene props: {result.scene_props_count}')
    print(f'Troops: {result.troops_count}')
    for kind, count in result.record_counts.items():
        if kind not in ('mission_templates', 'presentations', 'scene_props', 'troops'):
            print(f'{kind}: {count}')


if __name__ == "__main__":
    main()
