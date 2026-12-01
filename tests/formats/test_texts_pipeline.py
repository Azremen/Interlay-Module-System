"""Text naming, allocation, source compilation, and TXT round-trip checks."""

import contextlib
import io
import json
import ast
from itertools import product
from pathlib import Path
import tempfile
import unittest

from src.compiler.module import export_module
from src.compiler.source import ProjectCompiler
from src.decompiler.module import ModuleDecompiler
from src.ir0 import Param, TextResourcesDocument
from src.transpiler.module import transpile_module


REPO = Path(__file__).resolve().parents[2]


def compile_project(source, output):
    compiler = ProjectCompiler(str(REPO / 'src/data/opcodes.json'))
    with contextlib.redirect_stdout(io.StringIO()):
        compiler.compile_directory(Path(str(source)).parent, Path(str(output)).parent, scripts_filename=Path(str(output)).name)


class TextPipelineTests(unittest.TestCase):
    def test_imported_empty_quick_string_keys_roundtrip_with_references(self):
        for repeated, merged in product((False, True), repeat=2):
            with self.subTest(repeated=repeated, merged=merged), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                module = root / 'input'
                module.mkdir()
                count = 2 if repeated else 1
                originals = {
                    'strings.txt': 'stringsfile version 1\n0\n',
                    'quick_strings.txt': f'{count}\n' + 'qstr_ |\n' * count,
                    'scripts.txt': 'scriptsfile version 1\n1\nshow -1\n'
                        + str(count) + ' '
                        + ' '.join(f'1106 1 {(22 << 56) | i}' for i in range(count)) + '\n',
                }
                for name, content in originals.items():
                    (module / name).write_text(content)
                with contextlib.redirect_stdout(io.StringIO()):
                    ModuleDecompiler(str(module)).decompile(str(root / 'ir0'), merge_quick_strings=merged)
                    transpile_module(root / 'ir0', root / 'src')
                    ProjectCompiler().compile_directory(root / 'src', root / 'fresh')
                    export_module(str(root / 'fresh'), str(root / 'output'))
                for name, expected in originals.items():
                    self.assertEqual((root / 'output' / name).read_text().split(), expected.split(), name)
                entries = TextResourcesDocument.load(str(root / 'fresh/texts.json')).entries
                self.assertEqual([(entry.id, entry.localization) for entry in entries],
                                 [(i, '') for i in range(count)])

    def test_empty_localization_requires_a_pinned_quick_string(self):
        document = TextResourcesDocument()
        for kind, identifier in (('string', 0), ('quick_string', None), ('quick_string', -1)):
            with self.subTest(kind=kind, identifier=identifier), self.assertRaises(ValueError):
                document.register_text(kind, '|', '', identifier)

    def test_alphabetical_files_preserve_text_ids_with_direct_imports(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module = root / 'input'
            module.mkdir()
            keys = ['z_boundary'] + [f'b_{i:03d}' for i in reversed(range(260))] + [f'a_{i:03d}' for i in range(40)]
            strings = f'stringsfile version 1\n{len(keys)}\n' + ''.join(f'str_{key} Value_{i}\n' for i, key in enumerate(keys))
            original = {'strings.txt': strings, 'quick_strings.txt': '2\nqstr_Z_last Last\nqstr_A_first First\n',
                        'scripts.txt': f'scriptsfile version 1\n1\nshow -1\n2 1106 1 {3 << 56} 1106 1 {22 << 56}\n'}
            for name, content in original.items():
                (module / name).write_text(content)
            with contextlib.redirect_stdout(io.StringIO()):
                ModuleDecompiler(str(module)).decompile(str(root / 'ir0'))
                transpile_module(Path(str(root / 'ir0/scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(root / 'ir0/scripts.json')).name)
            files = sorted((root / 'src/texts').glob('strings_*.py'))
            self.assertEqual([p.name for p in files], ['strings_a.py', 'strings_b_01.py', 'strings_b_02.py', 'strings_z.py'])
            for path in files:
                keys_in_file = []
                for node in ast.parse(path.read_text()).body:
                    if not isinstance(node, ast.Assign):
                        continue
                    assert isinstance(node.value, ast.Call), 'Expected a text declaration call'
                    key = next(kw.value for kw in node.value.keywords if kw.arg == 'localization')
                    assert isinstance(key, ast.Constant) and isinstance(key.value, str), 'Expected a string localization'
                    keys_in_file.append(key.value)
                self.assertEqual(keys_in_file, sorted(keys_in_file, key=str.casefold))
            self.assertFalse((root / 'src/texts/strings.py').exists())
            self.assertFalse((root / 'src/texts/quick_strings.py').exists())
            self.assertIn('from texts.strings_z import', (root / 'src/scripts/show.py').read_text())
            self.assertEqual((root / 'src/scripts/__init__.py').read_text(), '')
            compile_project(root / 'src/scripts', root / 'ir0/scripts.json')
            with contextlib.redirect_stdout(io.StringIO()):
                export_module(str(root / 'ir0'), str(root / 'output'))
            for name, expected in original.items():
                self.assertEqual((root / 'output' / name).read_text().split(), expected.split(), name)

    def test_generated_keys_follow_pk_cutoff_extension_and_suffix_rules(self):
        document = TextResourcesDocument()
        first = document.register_text('quick_string', 'Welcome to the server, player!')
        second = document.register_text('quick_string', 'Welcome to the server, friend!')
        self.assertEqual(first.localization, 'Welcome_to_the_serve')
        assert first.localization is not None
        self.assertEqual(len(first.localization), 20)
        self.assertEqual(second.localization, 'Welcome_to_the_server')
        self.assertIs(document.register_text('quick_string', first.value), first)
        a = document.register_text('quick_string', 'a b')
        b = document.register_text('quick_string', 'a-b')
        c = document.register_text('quick_string', 'a`b')
        self.assertEqual((a.localization, b.localization, c.localization), ('a_b', 'a_b1', 'a_b2'))
        regular = document.register_text('string', 'Welcome to the server, player!')
        self.assertEqual(regular.localization, 'welcome_to_the_serve')
        imported = document.register_text('quick_string', 'Hello', 'Original_Explicit_Key_Over_20_Characters')
        self.assertEqual(imported.localization, 'Original_Explicit_Key_Over_20_Characters')

    def test_numeric_ids_fill_vacancies_independently_in_each_table(self):
        document = TextResourcesDocument()
        document.register_text('string', 'Pinned', 'pinned', 1)
        document.register_text('string', 'Automatic', 'automatic')
        document.register_text('quick_string', 'Pinned', 'pinned', 1)
        document.register_text('quick_string', 'Automatic', 'automatic', -1)
        document.allocate_ids()
        self.assertEqual([(e.kind, e.localization, e.id) for e in document.entries], [
            ('string', 'automatic', 0), ('string', 'pinned', 1),
            ('quick_string', 'automatic', 0), ('quick_string', 'pinned', 1),
        ])

    def test_decompile_source_ir_export_preserves_ids_values_and_unused_text(self):
        for header in ('', 'qstrsfile version 2\n'):
            with self.subTest(header=header), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                module = root / 'input'
                module.mkdir()
                originals = {
                    'strings.txt': 'stringsfile version 1\n2\nstr_one Hello_there\nstr_two Hello_there\n',
                    'quick_strings.txt': header + '3\nqstr_A-B Same_text\nqstr_A_B Same_text\nqstr_unused unused\n',
                    'scripts.txt': 'scriptsfile version 1\n1\nshow -1\n4 ' + ' '.join(
                        f'1106 1 {encoded}' for encoded in ((3 << 56), (3 << 56) | 1, (22 << 56), (22 << 56) | 1)
                    ) + '\n',
                }
                for filename, content in originals.items():
                    (module / filename).write_text(content)
                ir = root / 'ir0'
                with contextlib.redirect_stdout(io.StringIO()):
                    ModuleDecompiler(str(module)).decompile(str(ir))
                    transpile_module(Path(str(ir / 'scripts.json')).parent, str(root / 'src'), scripts_filename=Path(str(ir / 'scripts.json')).name)
                quick_source = '\n'.join(p.read_text() for p in sorted((root / 'src/texts').glob('quick_strings_*.py')))
                self.assertIn("localization='A-B'", quick_source)
                self.assertIn('quick_string_A_B_2 = QuickString(', quick_source)
                compile_project(root / 'src/scripts', ir / 'scripts.json')
                document = TextResourcesDocument.load(str(ir / 'texts.json'))
                self.assertEqual(len(document.entries), 5)
                self.assertEqual([e.id for e in document.entries], [0, 1, 0, 1, 2])
                self.assertTrue(all(type(e.id) is int for e in document.entries))
                with contextlib.redirect_stdout(io.StringIO()):
                    export_module(str(ir), str(root / 'output'))
                for filename, expected in originals.items():
                    self.assertEqual((root / 'output' / filename).read_text().split(), expected.split())

    def test_grouped_declarations_inline_text_and_macros_compile_to_ir_only(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / 'src'
            scripts = source / 'scripts'
            scripts.mkdir(parents=True)
            strings = source / 'texts/strings'
            strings.mkdir(parents=True)
            (strings / 'ui.py').write_text(
                'from interlay.text import String, QuickString\n'
                'welcome = String(id=1, localization="welcome", value="Welcome!")\n'
                'unused = String(value="An unused text")\n'
                'fist = QuickString(id=0, localization="fist", value="fist")\n'
                'generated = QuickString(value="Generated quick text")\n'
            )
            (scripts / 'show.py').write_text(
                'from interlay.script import Script\n'
                'from interlay.ops import display_message\n'
                'from texts.strings.ui import welcome, fist\n'
                'class script_show(Script):\n'
                '    def run(self):\n'
                '        display_message(welcome)\n'
                '        display_message(fist)\n'
                '        for text in ["Infantry", "Archers"]:\n'
                '            display_message(text)\n'
                '        display_message("Infantry")\n'
                '        display_message("{=named}Named inline text")\n'
                '        display_message("{=!ignored}Temporary text")\n'
            )
            output = root / 'ir0/scripts.json'
            compile_project(scripts, output)
            texts = TextResourcesDocument.load(str(output.parent / 'texts.json'))
            self.assertEqual(len(texts.entries), 8)
            welcome, fist = texts._find_entry('welcome'), texts._find_entry('!fist')
            assert welcome is not None and fist is not None
            self.assertEqual(welcome.id, 1)
            self.assertEqual(fist.id, 0)
            self.assertIsNotNone(texts._find_entry('an_unused_text'))
            self.assertIsNotNone(texts._find_entry('!Generated_quick_text'))
            self.assertIsNone(texts._find_entry('!ignored'))
            operations = json.loads(output.read_text())['scripts'][0]['operations']
            self.assertEqual(len(operations), 7)
            self.assertEqual(operations[2]['params'], operations[4]['params'])
            self.assertFalse(list(root.rglob('*.txt')))
            # Import caches must not leak a previous project's declarations.
            (strings / 'extra.py').write_text('from interlay.text import String\nextra = String("Extra")\n')
            compile_project(scripts, output)
            self.assertEqual(len(TextResourcesDocument.load(str(output.parent / 'texts.json')).entries), 9)

    def test_legacy_ir_helpers_and_quick_reference_manager_remain_supported(self):
        legacy = {'entries': [{'id': 'hello', 'value': 'Hello_world'}, {'id': '!fist', 'value': 'fist'}]}
        document = TextResourcesDocument.from_dict(legacy)
        self.assertEqual([(e.id, e.localization, e.value, e.kind) for e in document.entries], [
            (0, 'hello', 'Hello world', 'string'), (0, 'fist', 'fist', 'quick_string'),
        ])
        self.assertEqual(TextResourcesDocument.from_module_document(document.to_module_document()).to_dict(), document.to_dict())
        self.assertEqual(document.register_string_id('hello', 'Different'), 'hello_1')
        self.assertEqual(document.resolve_localized_text('{=!ignored}Temporary'), {'kind': 'literal', 'value': 'Temporary'})
        self.assertEqual(document.define_text_variable('greeting', 'Hello'), '!qvar_greeting')
        self.assertEqual(document.to_module_text_token('!fist'), '{=!}fist')
        document.merge_quick_strings = False
        self.assertEqual(document.to_module_text_token('!fist'), 'qstr_fist')
        self.assertEqual(Param.from_dict({'type': 'qstr', 'id': 'fist'}).to_dict(), {'type': 'string', 'id': '!fist'})
        self.assertEqual(Param.from_dict({'type': 'qstr', 'index': 0}).type, 'qstr')

    def test_text_errors_leave_both_project_ir_documents_unchanged(self):
        cases = [
            'a = String("A", localization="same")\nb = String("B", localization="same")\n',
            'a = String("A", id=0)\nb = String("B", id=0)\n',
            'a = String("A", id=5)\n',
            'a = String("A", localization="bad key")\n',
        ]
        for declarations in cases:
            with self.subTest(declarations=declarations), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                scripts = root / 'src/scripts'
                scripts.mkdir(parents=True)
                texts = root / 'src/texts'
                texts.mkdir()
                (texts / 'strings.py').write_text('from interlay.text import String\n' + declarations)
                (scripts / 'empty.py').write_text(
                    'from interlay.script import Script\nclass script_empty(Script):\n    def run(self):\n        pass\n'
                )
                output = root / 'ir0/scripts.json'
                output.parent.mkdir()
                originals = {'scripts.json': '{"version": 1, "scripts": []}', 'texts.json': '{"entries": []}'}
                for name, content in originals.items():
                    (output.parent / name).write_text(content)
                with self.assertRaises(ValueError):
                    compile_project(scripts, output)
                for name, content in originals.items():
                    self.assertEqual((output.parent / name).read_text(), content)


if __name__ == '__main__':
    unittest.main()
