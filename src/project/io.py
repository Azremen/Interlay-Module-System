"""Stage and publish validated project IR as a single rollback-capable operation."""
from pathlib import Path
import tempfile

def publish_documents(documents):
    """Stage project documents before replacing their canonical files."""
    staged = []
    replaced = []
    previous = {}
    try:
        for path, document in documents:
            path.parent.mkdir(parents=True, exist_ok=True)
            previous[path] = path.read_bytes() if path.exists() else None
            with tempfile.NamedTemporaryFile(dir=path.parent, suffix='.tmp', delete=False) as file:
                temporary = Path(file.name)
                staged.append((temporary, path))
                file.write(document.to_json().encode('utf-8'))
        for temporary, path in staged:
            temporary.replace(path)
            replaced.append(path)
    except Exception:
        for path in reversed(replaced):
            if previous[path] is None:
                path.unlink(missing_ok=True)
            else:
                path.write_bytes(previous[path])
        raise
    finally:
        for temporary, _ in staged:
            temporary.unlink(missing_ok=True)
