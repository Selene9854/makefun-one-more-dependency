from pathlib import Path
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text("I added one tiny dependency and now my node_modules has its own postal code.\n", encoding="utf-8")



