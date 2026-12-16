"""Validate and package the AI Genie knowledge base. Python 3.10+, standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
ENVS = {"server", "yot", "panel"}
FOLDERS = ("core", "knowledge", "environments", "examples")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        check(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def strings(value, label):
    check(isinstance(value, list) and all(isinstance(s, str) and s.strip()
                                         for s in value), f"Invalid {label}")
    check(len(value) == len(set(value)), f"Duplicate in {label}")
    return value


def resolve(index, requested, env):
    """Dependency-first, stable ordering. Each target has its own resolution."""
    check(env in ENVS, f"Unknown environment: {env}")
    ordered, active = [], set()

    def visit(key):
        check(key in index, f"Unknown topic: {key}")
        check(key not in active, f"Dependency cycle at {key}")
        check(env in index[key]["environments"], f"{key} unavailable in {env}")
        if key in ordered:
            return
        active.add(key)
        for dependency in index[key]["requires"]:
            visit(dependency)
        active.remove(key)
        ordered.append(key)

    for key in requested:
        visit(key)
    return ordered


def validate(data, root=ROOT):
    check(data["name"] == "ai-genie" and type(data["schemaVersion"]) is int
          and data["schemaVersion"] == 1, "Unsupported manifest")
    check(re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", data["version"]),
          "Expected a numeric release version")
    core = strings(data["core"], "core")
    check(core == ["core.identity", "core.behavior"], "Unexpected core order")
    index, files = {}, set()
    for item in data["topics"]:
        key, path = item["id"], item["path"]
        check(re.fullmatch(r"[a-z][a-z0-9-]*(?:\.[a-z][a-z0-9-]*)+", key)
              and key not in index, f"Invalid or duplicate ID: {key}")
        check(re.fullmatch(r"(?:[a-z0-9-]+/)+[a-z0-9-]+\.md", path)
              and path.split("/")[0] in FOLDERS and path not in files,
              f"Invalid or duplicate path: {path}")
        for field in ("title", "summary"):
            check(isinstance(item[field], str) and item[field].strip(), f"{key}: {field}")
        check(set(strings(item["environments"], key)) <= ENVS and item["environments"],
              f"{key}: environments")
        strings(item["requires"], key)
        file = root / path
        check(file.resolve().is_relative_to(root.resolve()) and file.is_file()
              and not file.is_symlink(), f"Missing or unsafe file: {path}")
        text = file.read_text(encoding="utf-8")
        check(text.startswith("# " + item["title"] + "\n") and text.partition("\n")[2].strip(),
              f"Missing body or wrong heading: {path}")
        check(len(re.findall(r"^~~~|^\x60{3}", text, re.M)) % 2 == 0, f"Open fence: {path}")
        index[key] = item
        files.add(path)

    disk = {p.relative_to(root).as_posix() for folder in FOLDERS
            for p in (root / folder).rglob("*.md")}
    check(files == disk, f"Unlisted files: {disk - files}")
    for env in ENVS:
        resolve(index, core, env)
    for key, item in index.items():
        for env in item["environments"]:
            resolve(index, [key], env)
    for name in sorted(files | {"README.md", "ROADMAP.md", "SOURCES.md"}):
        file = root / name
        for link in re.findall(r"\]\(([^)\s]+)\)", file.read_text(encoding="utf-8")):
            if link.startswith(("https://", "http://", "#")):
                continue
            target = (file.parent / link.split("#")[0]).resolve()
            check(target.is_relative_to(root.resolve()) and target.is_file(),
                  f"Broken link in {name}: {link}")
            if name in files:
                check(target.relative_to(root.resolve()).as_posix() in files,
                      f"Unpackaged reference: {link}")
    return index


def package(root, data, output, tag=None):
    if tag is not None:
        check(tag == data["version"], "Release tag must equal the manifest version")
    index = validate(data, root)
    output.mkdir(parents=True, exist_ok=True)
    archive = output / ("ai-genie-" + data["version"] + ".zip")
    names = ["manifest.json", *sorted(t["path"] for t in index.values())]
    with ZipFile(archive, "w") as bundle:
        for name in names:
            entry = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, (root / name).read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(archive) as bundle:
        check(bundle.namelist() == names and bundle.testzip() is None, "Invalid archive")
        for name in names:
            check(bundle.read(name) == (root / name).read_bytes(), f"Content mismatch: {name}")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    Path(str(archive) + ".sha256").write_bytes(f"{digest}  {archive.name}\n".encode())
    return archive


def check_bundles(archive, server=None, panel=None):
    """Compare the release with the copies shipped by the selected hosts."""
    if server:
        path = server / "assets/build/all/data/ai" / archive.name
        check(path.read_bytes() == archive.read_bytes(), f"Server bundle differs: {path}")
    if panel:
        path = panel / "homegenie-plus/src/main/assets/ai-genie" / archive.name
        check(path.read_bytes() == archive.read_bytes(), f"Panel bundle differs: {path}")
        checksum = Path(str(path) + ".sha256")
        expected = Path(str(archive) + ".sha256")
        check(checksum.read_text().strip() == expected.read_text().strip(),
              f"Panel checksum differs: {checksum}")


def load():
    return json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"),
                      object_pairs_hook=unique_keys)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", action="store_true")
    parser.add_argument("--tag", help="exact release tag, without a v prefix")
    parser.add_argument("--check-server", type=Path, help="Compare the built ZIP with a Server checkout")
    parser.add_argument("--check-panel", type=Path, help="Compare the built ZIP and checksum with a Panel checkout")
    args = parser.parse_args()
    if (args.check_server or args.check_panel) and not args.pack:
        parser.error("Host bundle checks require --pack")
    if args.tag is not None and not args.pack:
        parser.error("--tag requires --pack")
    catalog = load()
    if args.pack:
        archive = package(ROOT, catalog, ROOT / "dist", args.tag)
        check_bundles(archive, args.check_server, args.check_panel)
        print(archive)
    else:
        print(f"Validated {len(validate(catalog))} topics")
