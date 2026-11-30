"""Shared operation-block parsing for scripts and embedded owners."""

from typing import Iterator, List
from collections import Counter

from src.ir0 import Operation, decode_opcode, decode_params
from src.decompiler.symbols import ModuleLookup


class OperationDecompiler:
    def __init__(self, lookup: ModuleLookup):
        self.lookup = lookup
        self._string_ids = lookup.string_ids()
        self._quick_string_ids = lookup.quick_string_ids()
        self._string_counts = Counter(self._string_ids)
        self._quick_string_counts = Counter(self._quick_string_ids)
        self._additional_ids = lookup.operation_entity_ids()
        self._global_ids = {r['id']: r['name'] for r in lookup.global_variables().records if r['name'] is not None}

    @staticmethod
    def _raw_param_tag(raw: int) -> int:
        if raw < 0:
            raw = raw & 0xFFFFFFFFFFFFFFFF
        return raw >> 56

    def parse_operations(self, tokens: Iterator[str], script_ids: List[str]) -> List[Operation]:
        operations = []

        total_commands = int(next(tokens))
        if total_commands < 0:
            raise ValueError("Negative operation count")

        for _ in range(total_commands):
            raw_opcode = int(next(tokens))
            param_count = int(next(tokens))
            if param_count < 0:
                raise ValueError("Negative operation parameter count")
            raw_params = [int(next(tokens)) for _ in range(param_count)]
            typed_params = decode_params(raw_params)

            normalized_params = []
            for raw_param, typed_param in zip(raw_params, typed_params):
                if typed_param.type in self._additional_ids and isinstance(typed_param.index, int):
                    names = self._additional_ids[typed_param.type]
                    if 0 <= typed_param.index < len(names):
                        normalized_params.append({'type': typed_param.type, 'id': names[typed_param.index]})
                        continue
                if typed_param.type == 'global' and typed_param.index in self._global_ids:
                    normalized_params.append({'type': 'global', 'id': self._global_ids[typed_param.index]})
                    continue
                if typed_param.type == "script" and isinstance(typed_param.index, int):
                    if 0 <= typed_param.index < len(script_ids):
                        normalized_params.append({"type": "script", "id": script_ids[typed_param.index]})
                        continue
                if typed_param.type in ("string", "qstr") and isinstance(typed_param.index, int):
                    tag = self._raw_param_tag(raw_param)
                    if (tag == 3 and 0 <= typed_param.index < len(self._string_ids)
                            and self._string_counts[self._string_ids[typed_param.index]] == 1):
                        normalized_params.append({"type": "string", "id": self._string_ids[typed_param.index]})
                        continue
                    if (tag == 22 and 0 <= typed_param.index < len(self._quick_string_ids)
                            and self._quick_string_counts[self._quick_string_ids[typed_param.index]] == 1):
                        normalized_params.append({"type": "string", "id": f"!{self._quick_string_ids[typed_param.index]}"})
                        continue

                normalized_params.append(typed_param)

            base_opcode, flags = decode_opcode(raw_opcode)

            operations.append(
                Operation(
                    opcode=base_opcode,
                    flags=flags,
                    params=normalized_params,
                )
            )

        return operations

