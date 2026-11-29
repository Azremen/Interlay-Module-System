"""conversation.txt parsing and lightweight symbol scanning."""
from src.compiler.dialogues import validate_record
from src.decompiler.dialog_states import read_metadata
from src.decompiler.operations import OperationDecompiler
from src.decompiler.tokens import parse_table, skip_operations, DocumentWriter
from src.ir0 import decode_text_value

def read_record(r, logical, tokens, count, block, parse_operations):
    r.update(localization=logical, speaker=int(next(tokens)), input_state=int(next(tokens)), conditions=block())
    text_value = next(tokens)
    r['text'] = '' if text_value == 'NO_TEXT' else decode_text_value(text_value)
    r['output_state'] = int(next(tokens))
    r['consequences'] = block()
    voice = next(tokens)
    r['voice'] = '' if voice == 'NO_VOICEOVER' else voice

def parse_document(content, parse_operations, metadata=None):
    return parse_table(content, kind='dialogues', filename='conversation.txt', header='dialogsfile', prefix='dlga_', version=2, read_record=read_record, validate=validate_record, parse_operations=parse_operations, metadata=metadata, repeated_names=True)

def scan_ids(content):
    return [r["name"] for r in parse_document(content, skip_operations).records]

class DialoguesDecompiler(DocumentWriter, OperationDecompiler):
    def parse(self, content, script_ids=()):
        metadata = read_metadata(self.lookup)
        return parse_document(content, lambda tokens: self.parse_operations(tokens, script_ids), metadata)
