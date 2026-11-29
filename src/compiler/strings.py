"""strings.txt encoding from the shared text IR document."""
from src.ir0 import encode_text_value


def export_txt(document):
    entries = [e for e in document.entries if e.kind == 'string']
    return '\n'.join([f'stringsfile version {document.strings_version}', str(len(entries)),
                      *(f'str_{e.localization} {encode_text_value(e.value)}' for e in entries)]) + '\n'
