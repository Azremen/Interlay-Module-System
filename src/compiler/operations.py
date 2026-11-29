"""Record operation blocks for scripts, triggers, and future owning records."""

import json
from pathlib import Path
import sys

SRC_PATH = str(Path(__file__).resolve().parents[1])
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

from interlay.context import CompilerContext, get_current_context, set_current_context
from interlay.vars import l
from src.ir0 import Operation, Param


class OperationRecorder:
    def __init__(self, opcodes_json_path):
        with open(opcodes_json_path, encoding='utf-8') as file:
            database = json.load(file)
        self.name_to_id = {
            info['name']: int(opcode_id)
            for opcode_id, info in database.items() if info.get('name')
        }

    def record(self, body, name, texts=None):
        """Execute one macro body; ignore Python return values, preserve emitted ops."""
        if not callable(body):
            raise ValueError(f'Operation block {name} is not callable')
        previous = get_current_context()
        context = CompilerContext(name, texts=texts)
        # The original module system allocates locals independently per block.
        set_current_context(context)
        try:
            with l.scope():
                body()
            context.flush()
            operations = []
            for recorded in context.operations:
                opcode_name = recorded['opcode_name']
                if opcode_name not in self.name_to_id:
                    raise ValueError(f'Unknown opcode name {opcode_name!r}')
                operations.append(Operation(
                    opcode=self.name_to_id[opcode_name],
                    flags=[flag for flag in ('neg', 'this_or_next') if flag in recorded['flags']],
                    params=[Param.from_dict(param) for param in recorded['params']],
                ))
            return operations
        except Exception as exc:
            raise ValueError(f'Error compiling {name}: {exc}') from exc
        finally:
            set_current_context(previous)
