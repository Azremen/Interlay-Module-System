"""Optional global-name metadata and source declarations."""

def register_declarations(modules, table):
    from interlay.vars import GlobalVariable
    seen = set()

    def collect(value):
        if id(value) in seen:
            return
        seen.add(id(value))
        if isinstance(value, GlobalVariable):
            table.declare(id=value.id, name=value.name, alias=value.alias)
        elif isinstance(value, (list, tuple, dict)):
            for item in (value.values() if isinstance(value, dict) else value):
                collect(item)

    for module in modules:
        for name, value in vars(module).items():
            if not name.startswith('_'):
                collect(value)

def export_names(table):
    return table.export_names()
