"""quick_strings.txt encoding from the shared text IR document."""
from src.ir0 import encode_text_value


def export_txt(document):
    if document.quick_strings_header not in (None, 'qstrsfile', 'quick_stringsfile'):
        raise ValueError('Unknown quick-string table header')
    header = ([f'{document.quick_strings_header} version {document.quick_strings_version}']
              if document.quick_strings_header else [])
    entries = [e for e in document.entries if e.kind == 'quick_string']
    return '\n'.join([*header, str(len(entries)),
                      *(f'qstr_{e.localization} {encode_text_value(e.value)}' for e in entries)]) + '\n'
