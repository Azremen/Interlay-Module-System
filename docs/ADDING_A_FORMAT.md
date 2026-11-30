# Adding a format

Start with [design intent](../DESIGN_INTENT.md), the
[pipeline](architecture/PIPELINE.md), and [coverage](FORMAT_COVERAGE.md).
Use existing stage modules as examples; do not add a combined format dispatcher.

## Entity-format contract

Use a semantic module name consistently across the three stages. The catalog
maps the actual TXT filename explicitly, as `items` maps `item_kinds1.txt`.

| Module | Entry points |
| --- | --- |
| Compiler | `compile_source(definitions, recorder, texts, maps, previous=None, modules=())` returns a `ModuleDocument` |
| Compiler | `validate_record(record)` validates the format's fields |
| Compiler | Optional `validate_document(document)` checks cross-record constraints before canonical publication |
| Compiler | `metadata_references(document)` yields `(typed_reference, reference_type)` pairs |
| Compiler | `operation_blocks(document)` yields `(context_name, operations)` pairs |
| Compiler | A TXT compiler constructed with `(operation_encoder, maps=None)`, exposing `compile(document)` |
| Decompiler | `scan_ids(content)` returns names in table order without resolving operations |
| Decompiler | A class constructed with `lookup`, exposing `parse(content, script_ids)` and `decompile_file(input, output, script_ids)` |
| Transpiler | A class constructed with the source output directory, exposing `transpile_document(ir_path)` |

Writers with operation bodies consume the common renderer and receive
`script_map`, `text_map`, and `global_map` from project orchestration. A writer
without operation blocks need not inherit the operation renderer.

1. Add the runtime source class and SDK constants/helpers as needed. Keep runtime
   imports independent of the toolchain and of project constants.
2. Implement the three stage modules. Reuse `ModuleDocument`, shared operations,
   typed references, and allocation; keep field packing and parsing local.
3. Add one `Format` entry to `ENTITY_FORMATS` with explicit compiler, parser, and writer
   references. `PROJECT_FILES` includes it automatically. The catalog drives
   project loading, source discovery, symbol maps, GUI imports, and export routing.
4. Choose a source layout using existing helpers. Default ordinary tables to
   alphabetical groups near 200 entries, retaining numeric IDs independently.
5. Add nonempty generic fixtures and a format guide; update the coverage inventory.

No unrelated format implementation should need editing. Reference types already
represented by runtime managers and IR tags become linkable when their catalog
entry is implemented. Do not duplicate numeric tag mappings.

## Shared tables and sidecars

Strings/quick strings and the standalone trigger tables demonstrate separate
entry points sharing a document or source package. Their small coordinators
merge results and publish once. Optional sidecars have their own stage files and
update their owning document. A new non-entity format may need its own document
coordinator; do not force geometry or configuration through entity classes.
World-map geometry uses `DOCUMENT_FORMATS` and its own declaration discovery.
`ALL_FORMATS` routes both categories through decompile, source generation, and
TXT export. Document compilers receive loaded modules and discover their own
declarations; they contribute no engine entity IDs.

## Acceptance checks

- TXT to IR to source to fresh IR to TXT preserves every token and table position.
- Source builds without imported IR and supports multiple classes per file.
- IDs, named/numeric references, optional metadata, and shared/repeated operation
  attachments behave as applicable.
- Invalid data fails before canonical publication; absent packages preserve IR
  and empty packages clear it. Test failures, not copies of the implementation.
- Empty real-module tables are backed by nonempty synthetic fixtures.
- Run `python -m unittest discover -s tests -q`, existing example builds, and
  reconstruction checks. Report data fidelity separately from runtime testing.
