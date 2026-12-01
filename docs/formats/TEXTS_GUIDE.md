# Text source, IR, and export

Python compilation updates the canonical `ir0/scripts.json` and `ir0/texts.json`.
Export is a separate operation that reads IR and writes `scripts.txt`,
`strings.txt`, and `quick_strings.txt`.
Standalone trigger tables are also exported when their IR documents are present;
see [Triggers Guide](TRIGGERS_GUIDE.md).

## Declarations

```python
# src/texts/strings_ui.py
from interlay.text import String

string_welcome = String(id=0, localization="welcome", value="Welcome to the server!")
```

```python
# src/texts/quick_strings_items.py
from interlay.text import QuickString

quick_string_fist = QuickString(id=0, localization="fist", value="fist")
```

Both classes accept the same fields:

| Field | Meaning |
| --- | --- |
| `id` | Optional numeric position within its own text table |
| `localization` | Optional textual key, without `str_` or `qstr_` |
| `value` | Required display text |

Omit `id`, pass `None`, or use `-1` to allocate a vacant position. Strings and
quick strings have independent numeric spaces starting at zero. Both use the
same `allocate_slots` helper as scripts. Requested positions are preserved;
unassigned entries fill remaining positions in alphabetical localization order.
Positions must be unique and below the number of entries in that table. Sparse
reservations beyond the table size are not implemented.

The compiler adds `str_` or `qstr_` during TXT export. Explicit localization keys
are preserved, including imported punctuation and keys longer than twenty
characters. Conflicting explicit declarations fail compilation. Identical
declarations can share one entry; different explicit keys remain distinct even
when their text is identical.

Imported tables may repeat a localization key, as stock Native does. Entries
with explicit, distinct numeric IDs remain separate even when their keys or
values match. Reference their declaration objects or numeric slots; a bare named
reference to a repeated key is ambiguous and fails compilation. Decompilation
keeps ambiguous operation references numeric. Unique keys still use named imports.
Repeated keys without explicit numeric IDs remain invalid.

Imported quick-string tables can contain a bare `qstr_` key. Preserve it as
`localization=""` with an explicit numeric ID; an empty regular-string key or
an unpinned empty quick-string key remains invalid. Repeated empty keys follow
the same numeric-reference rules as other repeated keys.

Module TXT I/O preserves legacy non-UTF-8 bytes using UTF-8 surrogate escaping.
Those bytes appear as escaped literals in Python/JSON and are restored during
TXT export. Valid UTF-8 text is unchanged; no legacy codec is guessed.

## Automatic text

Both declaration types can omit localization and numeric IDs:

```python
notice = String(value="The server is restarting soon.")
hint = QuickString(value="Press E to interact")
```

Generated localization follows PK's quick-string algorithm. Convert spaces,
apostrophes, backticks, parentheses, hyphens, and tabs to underscores; remove
commas and pipes. Line breaks use `^`. Start with the first twenty characters,
excluding the TXT prefix. Reuse a matching candidate with identical game text
and compatible numeric ID. On collision, extend one character at a time. Once
the full candidate is exhausted, append `1`, `2`, and so on.

Twenty is an initial cutoff, not a hard maximum. Quick-string generation retains
case and punctuation. Automatically named regular strings additionally normalize
to lowercase ASCII letters, digits, and underscores. Empty generated keys use
`text`. Explicit keys bypass generation and truncation.

Plain string operation arguments automatically register quick strings:

```python
# Inside a Script.run():
display_message("Welcome to the server!")
```

Existing inline conventions also work:

- `"{=welcome}Welcome"` registers a regular named string.
- `"{=!}Welcome"`, `"{=!ignored}Welcome"`, and `"Welcome"` register temporary
  quick text without using the marker as a localization key.
- Inline named-string collisions retain the existing `_1`, `_2` suffix and
  warning behavior. Explicit declaration conflicts are errors.

Python `for` and `if` remain compile-time macros. They can generate declarations
or operations containing inline text. Runtime game conditions and loops use
Interlay operation/block helpers.

## References and grouping

```python
from texts.strings_ui import string_welcome
from texts.quick_strings_items import quick_string_fist

# Inside a Script.run():
display_message(string_welcome)
display_message(quick_string_fist)
```

Decompilation generates alphabetically grouped files such as
`src/texts/strings_a_b.py` and `quick_strings_d_w.py`, sorting by localization
key separately for each table. Groups use a soft target of 200 declarations,
keeping initial-letter groups together where practical and splitting oversized
letter groups into balanced chunks. Explicit numeric IDs preserve original
table order. Generated operation imports point directly to grouped files.
No compatibility `strings.py` or `quick_strings.py` re-export files are generated.
The grouping/publication helper is shared with troops and scene props and tracks
generated files so edited stale files are not silently removed.

Python symbols are sanitized independently of original localization keys. Users can
group declarations into files such as `texts/interface.py` or packages such as
`texts/administration/messages.py`, updating imports accordingly. Filenames do
not establish text identity.

Compilation scans all text files and registers declarations even when scripts
do not import them. Lists, tuples, and dictionaries of declarations are also
collected. References and imported aliases do not create duplicate entries.
Without `src/texts/`, compilation retains existing text IR and adds script-emitted
texts. With that package, its declarations and script-emitted texts establish
the current collection.

## IR

```json
{"kind": "quick_string", "id": 0, "localization": "fist", "value": "fist"}
```

Compilation resolves omitted fields before saving. Operation parameters retain
the symbolic reference shape `{"type": "string", "id": "welcome"}` for regular
strings and `{"type": "string", "id": "!fist"}` for quick strings. A parameter's
`id` is a symbolic reference key; an entry's `id` is its numeric table position.
The internal `!` reference marker is not part of the localization field.

Old text IR with textual entry IDs loads with its original numeric positions.
New source and IR values contain spaces/newlines. TXT export encodes them as
underscores and `^`; decompilation reverses that encoding. Existing quick-string
header variants and their versions are retained.

## Commands

```powershell
# Decompile TXT to project IR
python -m src.decompiler.module <module_folder> <project>/ir0

# Generate script classes and text declarations
python -m src.transpiler.scripts <project>/ir0/scripts.json <project>/src

# Compile source into canonical scripts and texts IR; writes no TXT
python -m src.compiler.scripts_py <project>/src/scripts <project>/ir0/scripts.json

# Export supported IR documents into all three TXT files
python -m src.compiler.module <project>/ir0 <project>/output

# Export only text tables
python -m src.compiler.texts <project>/ir0/texts.json <project>/output
```

Validation runs before publishing canonical IR. Source, reference, localization,
and allocation errors leave the previous project IR unchanged. GUI Compile and
Build actions use these same compilation/export paths. Language-specific
translation-file generation is not implemented.
