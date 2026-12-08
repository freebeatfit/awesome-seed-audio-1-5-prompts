import json
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).parent
prompts = json.loads((root / "data/prompts.json").read_text())
readme = (root / "README.md").read_text()
seen = set()

assert prompts, "Add an audio prompt."
for entry in prompts:
    identifier = entry["id"]
    assert identifier not in seen, identifier
    seen.add(identifier)
    assert entry["creator"] and entry["rendered_with"], identifier
    for field in ("prompt_file", "preview_file"):
        relative_path = entry[field]
        file = (root / relative_path).resolve()
        assert file.is_relative_to(root.resolve()) and file.stat().st_size > 0, relative_path
        assert f"]({relative_path})" in readme, relative_path
    url = urlsplit(entry["try_url"])
    assert url.scheme == "https" and url.netloc == "freebeat.ai", identifier
    assert url.fragment == identifier and entry["try_url"] in readme, identifier

print(f"Verified {len(prompts)} prompt entries and previews.")
