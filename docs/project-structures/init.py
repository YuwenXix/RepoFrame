"""Create a standalone web/API example in a new directory. Python 3.9+."""
import argparse
from pathlib import Path
from shutil import copyfile

STACKS = {
    "vue-fastapi": ("vue", "fastapi"),
    "react-nest": ("react", "nest"),
    "vue-spring": ("vue", "spring"),
    "react-go": ("react", "go"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stack", choices=STACKS)
    parser.add_argument("output", type=Path, help="New directory, must not exist")
    args = parser.parse_args()
    source = Path(__file__).resolve().parent / "templates"
    target = args.output.resolve()
    if target == source or source in target.parents:
        parser.error("Choose a directory outside templates")
    web, api = STACKS[args.stack]
    files = {}
    for group, dest in [("shared", target), (web, target / "frontend"), (api, target / "backend")]:
        folder = source / group
        if not folder.is_dir():
            parser.error(f"Missing template directory: {folder}")
        for path in folder.rglob("*.tpl"):
            output = dest / path.relative_to(folder).with_suffix("")
            if output in files:
                parser.error(f"Duplicate template: {output}")
            files[output] = path
    try:
        target.mkdir(parents=True)
    except FileExistsError:
        parser.error(f"Refusing to overwrite: {target}")
    for output, path in files.items():
        output.parent.mkdir(parents=True, exist_ok=True)
        copyfile(path, output)
    print(f'Created {target}\ncd "{target}"\ndocker compose up --build --wait')


if __name__ == "__main__":
    main()
