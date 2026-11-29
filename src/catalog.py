"""Format inventory and explicit handler references; no format rules live here."""

from dataclasses import dataclass
from importlib import import_module


def load_handler(reference):
    module, name = reference.split(':')
    return getattr(import_module(module), name)


@dataclass(frozen=True)
class EntityFormat:
    kind: str
    filename: str
    version: int
    class_name: str
    reference_type: str | None
    compiler: str
    decompiler: str
    transpiler: str

    @property
    def compiler_module(self):
        return import_module(self.compiler.split(':')[0])

    @property
    def ir_file(self):
        return self.kind + '.json'

    @property
    def source_package(self):
        return self.kind

    def scan_ids(self, content):
        module = import_module(self.decompiler.split(':')[0])
        return module.scan_ids(content)


ENTITY_FORMATS = {spec.kind: spec for spec in (
    EntityFormat('mission_templates', 'mission_templates.txt', 1, 'MissionTemplate', 'mission_tpl',
                 'src.compiler.mission_templates:MissionTemplatesCompiler', 'src.decompiler.mission_templates:MissionTemplatesDecompiler', 'src.transpiler.mission_templates:MissionTemplatesTranspiler'),
    EntityFormat('presentations', 'presentations.txt', 1, 'Presentation', 'presentation',
                 'src.compiler.presentations:PresentationsCompiler', 'src.decompiler.presentations:PresentationsDecompiler', 'src.transpiler.presentations:PresentationsTranspiler'),
    EntityFormat('scene_props', 'scene_props.txt', 1, 'SceneProp', 'scene_prop',
                 'src.compiler.scene_props:ScenePropsCompiler', 'src.decompiler.scene_props:ScenePropsDecompiler', 'src.transpiler.scene_props:ScenePropsTranspiler'),
    EntityFormat('troops', 'troops.txt', 2, 'Troop', 'troop',
                 'src.compiler.troops:TroopsCompiler', 'src.decompiler.troops:TroopsDecompiler', 'src.transpiler.troops:TroopsTranspiler'),
    EntityFormat('items', 'item_kinds1.txt', 3, 'Item', 'item',
                 'src.compiler.items:ItemsCompiler', 'src.decompiler.items:ItemsDecompiler', 'src.transpiler.items:ItemsTranspiler'),
    EntityFormat('map_icons', 'map_icons.txt', 1, 'MapIcon', 'map_icon',
                 'src.compiler.map_icons:MapIconsCompiler', 'src.decompiler.map_icons:MapIconsDecompiler', 'src.transpiler.map_icons:MapIconsTranspiler'),
    EntityFormat('tableau_materials', 'tableau_materials.txt', 1, 'Tableau', 'tableau',
                 'src.compiler.tableau_materials:TableauMaterialsCompiler', 'src.decompiler.tableau_materials:TableauMaterialsDecompiler', 'src.transpiler.tableau_materials:TableauMaterialsTranspiler'),
    EntityFormat('menus', 'menus.txt', 1, 'Menu', 'menu',
                 'src.compiler.menus:MenusCompiler', 'src.decompiler.menus:MenusDecompiler', 'src.transpiler.menus:MenusTranspiler'),
    EntityFormat('dialogues', 'conversation.txt', 2, 'Dialogue', None,
                 'src.compiler.dialogues:DialoguesCompiler', 'src.decompiler.dialogues:DialoguesDecompiler', 'src.transpiler.dialogues:DialoguesTranspiler'),
    EntityFormat('sounds', 'sounds.txt', 3, 'Sound', 'sound',
                 'src.compiler.sounds:SoundsCompiler', 'src.decompiler.sounds:SoundsDecompiler', 'src.transpiler.sounds:SoundsTranspiler'),
    EntityFormat('animations', 'actions.txt', 1, 'Action', 'animation',
                 'src.compiler.animations:AnimationsCompiler', 'src.decompiler.animations:AnimationsDecompiler', 'src.transpiler.animations:AnimationsTranspiler'),
)}


@dataclass(frozen=True)
class ProjectFile:
    filename: str
    ir_file: str
    source_package: str
    optional_metadata: bool = False


PROJECT_FILES = (
    ProjectFile('scripts.txt', 'scripts.json', 'scripts'),
    ProjectFile('strings.txt', 'texts.json', 'texts'),
    ProjectFile('quick_strings.txt', 'texts.json', 'texts'),
    ProjectFile('simple_triggers.txt', 'simple_triggers.json', 'triggers'),
    ProjectFile('triggers.txt', 'triggers.json', 'triggers'),
    *(ProjectFile(spec.filename, spec.ir_file, spec.source_package) for spec in ENTITY_FORMATS.values()),
    ProjectFile('variables.txt', 'variables.json', 'variables', True),
    ProjectFile('dialog_states.txt', 'dialogues.json', 'dialogues', True),
)
IR_FILES = tuple(dict.fromkeys(spec.ir_file for spec in PROJECT_FILES))
SOURCE_PACKAGES = tuple(dict.fromkeys(spec.source_package for spec in PROJECT_FILES if spec.source_package != 'variables'))

BACKLOG = {
    'Simple tables': ('factions.txt', 'quests.txt', 'skills.txt', 'info_pages.txt', 'meshes.txt', 'music.txt'),
    'Linked tables': ('party_templates.txt', 'parties.txt', 'scenes.txt'),
    'Larger structures': ('particle_systems.txt', 'skins.txt', 'postfx.txt'),
    'Separate formats': ('map.txt',),
}

OUT_OF_SCOPE = ('game_variables.txt',)


@dataclass(frozen=True)
class TriggerFormat:
    kind: str
    shape: str
    header: str
    compiler: str
    decompiler: str
    renderer: str
    source_compiler: str


TRIGGER_FORMATS = {spec.kind: spec for spec in (
    TriggerFormat('simple_triggers', 'simple', 'simple_triggers_file',
                  'src.compiler.simple_triggers:SimpleTriggersCompiler', 'src.decompiler.simple_triggers:SimpleTriggersDecompiler',
                  'src.transpiler.simple_triggers:render_document', 'src.compiler.simple_triggers:compile_source'),
    TriggerFormat('triggers', 'full', 'triggersfile',
                  'src.compiler.triggers:TriggersCompiler', 'src.decompiler.triggers:TriggersDecompiler',
                  'src.transpiler.triggers:render_document', 'src.compiler.triggers:compile_source'),
)}
