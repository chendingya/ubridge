from __future__ import annotations

from pathlib import Path


def _schema_base_name(schema_file: Path) -> str:
    stem = schema_file.stem  # e.g. "button.schema"
    return stem[:-7] if stem.endswith(".schema") else stem


def _reference_path_for(schema_file: Path, refs_root: Path) -> Path:
    base = _schema_base_name(schema_file)
    return refs_root / base / "index.md"


def _props_path_for(schema_file: Path, props_root: Path) -> Path:
    base = _schema_base_name(schema_file)
    return props_root / f"{base}.props.ts"


def summarize_schema_refs_and_props(project_root: Path | None = None) -> dict:
    """Summarize coverage of reference docs and props files for each schema.

    Returns a dict with keys:
      - total: total schemas
      - refs_found: number of schemas with matching old_references/<name>/index.md
      - props_found: number of schemas with matching props/<name>.props.ts
      - both_found: number of schemas that have both
      - missing_refs: list of schema relative paths missing reference
      - missing_props: list of schema relative paths missing props
      - missing_both: list of schema relative paths missing both
    """
    if project_root is None:
        project_root = Path(__file__).resolve().parents[1]

    schemas_root = project_root / "schemas"
    refs_root = project_root / "old_references"
    props_root = project_root / "props"

    if not schemas_root.is_dir():
        return {
            "total": 0,
            "refs_found": 0,
            "props_found": 0,
            "both_found": 0,
            "missing_refs": [],
            "missing_props": [],
            "missing_both": [],
            "note": f"schemas directory not found at {schemas_root}",
        }

    schema_files = sorted(schemas_root.glob("*.schema.json"))

    missing_refs: list[str] = []
    missing_props: list[str] = []
    refs_found = 0
    props_found = 0
    both_found = 0

    for schema in schema_files:
        ref_path = _reference_path_for(schema, refs_root)
        props_path = _props_path_for(schema, props_root)

        has_ref = ref_path.exists()
        has_props = props_path.exists()

        if has_ref:
            refs_found += 1
        else:
            missing_refs.append(str(schema.relative_to(project_root)))

        if has_props:
            props_found += 1
        else:
            missing_props.append(str(schema.relative_to(project_root)))

        if has_ref and has_props:
            both_found += 1

    missing_both = sorted(set(missing_refs).intersection(set(missing_props)))

    return {
        "total": len(schema_files),
        "refs_found": refs_found,
        "props_found": props_found,
        "both_found": both_found,
        "missing_refs": missing_refs,
        "missing_props": missing_props,
        "missing_both": missing_both,
    }


def test_schema_references_and_props_summary():
    """Non-failing test that prints a summary for human review.

    It won't fail the suite; it's meant to report coverage of reference docs and props files.
    """
    summary = summarize_schema_refs_and_props()
    # Print summary for visibility when running under pytest or as a script
    print("Schema refs & props summary:")
    for k in ("total", "refs_found", "props_found", "both_found"):
        print(f"  {k}: {summary.get(k)}")
    if summary.get("missing_refs"):
        print("  missing_refs:")
        for m in summary["missing_refs"][:20]:
            print(f"    - {m}")
        if len(summary["missing_refs"]) > 20:
            print(f"    ... and {len(summary['missing_refs']) - 20} more")
    if summary.get("missing_props"):
        print("  missing_props:")
        for m in summary["missing_props"][:20]:
            print(f"    - {m}")
        if len(summary["missing_props"]) > 20:
            print(f"    ... and {len(summary['missing_props']) - 20} more")
    if summary.get("missing_both"):
        print("  missing_both:")
        for m in summary["missing_both"][:20]:
            print(f"    - {m}")
        if len(summary["missing_both"]) > 20:
            print(f"    ... and {len(summary['missing_both']) - 20} more")
    assert True


if __name__ == "__main__":
    s = summarize_schema_refs_and_props()
    print("Schema refs & props summary (standalone):")
    for k in ("total", "refs_found", "props_found", "both_found"):
        print(f"  {k}: {s.get(k)}")
    if s.get("missing_refs"):
        print("  missing_refs:")
        for m in s["missing_refs"][:20]:
            print(f"    - {m}")
        if len(s["missing_refs"]) > 20:
            print(f"    ... and {len(s['missing_refs']) - 20} more")
    if s.get("missing_props"):
        print("  missing_props:")
        for m in s["missing_props"][:20]:
            print(f"    - {m}")
        if len(s["missing_props"]) > 20:
            print(f"    ... and {len(s['missing_props']) - 20} more")
    if s.get("missing_both"):
        print("  missing_both:")
        for m in s["missing_both"][:20]:
            print(f"    - {m}")
        if len(s["missing_both"]) > 20:
            print(f"    ... and {len(s['missing_both']) - 20} more")
