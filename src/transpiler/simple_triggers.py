"""simple_triggers.txt source generation within the shared triggers package."""
def render_document(document, renderer):
    from src.transpiler.trigger_tables import render_table
    return render_table(document, renderer, 'simple_triggers', 'simple')
