"""Canonical IR0 models and encoding primitives; JSON schemas are unchanged."""
from .operations import (Param, Operation, FLAG_THIS_OR_NEXT, FLAG_NEG, OPCODE_MASK, OP_NUM_VALUE_BITS, PARAM_INDEX_MASK, PARAM_TAGS, TAG_FROM_NAME, decode_opcode, encode_opcode, decode_param, encode_param, decode_params, encode_params)
from .allocation import allocate_slots
from .texts import TextEntry, TextResourcesDocument, encode_text_value, decode_text_value
from .documents import TriggerDefinition, ScriptDefinition, ModuleDocument, ScriptsDocument, ModuleBundle

Script = ScriptDefinition
ScriptsFile = ScriptsDocument
