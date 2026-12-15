"""Load, sanitize and validate the authoritative formal-report source."""
import json
import re
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

STATUSES = ("Draft", "Under Review", "Approved", "Final", "Archived")
ID = re.compile(r"^[a-z][a-z0-9-]{0,62}$")
LINK = re.compile(r"\[([^\]\n]+)\]\(#([a-z][a-z0-9-]*)\)")
SENSITIVE = re.compile(
    r"(?is)-----BEGIN [^-]*PRIVATE KEY-----.*?-----END [^-]*PRIVATE KEY-----"
    r"|(?i:bearer)[ \t]+[A-Za-z0-9._~+/=-]{8,}"
    r"|(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16})"
    r"""|(?im:\b(password|passwd|secret|(?:api|access|private)[_-]?key|(?:access_|auth_|refresh_)?token)\s*[:=]\s*(?:"[^"\n]*"|'[^'\n]*'|[^\s,;]+))"""
    r"|\b[A-Za-z][A-Za-z0-9+.-]*://[^/\s:@]+:[^/\s@]+@"
)
ROLES = ("project", "organization", "author", "reviewer", "approver")
TYPES = ("verified", "assumption", "recommendation", "unverified")


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def clean(value, counts):
    if isinstance(value, str):
        result, count = SENSITIVE.subn("[REDACTED]", value)
        counts[0] += count
        return result
    if isinstance(value, list):
        return [clean(item, counts) for item in value]
    if isinstance(value, dict):
        return {key: clean(item, counts) for key, item in value.items()}
    return value


def iter_strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from iter_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from iter_strings(item)


def nonempty(value, label):
    if not isinstance(value, str) or not value.strip() or "\n" in value:
        raise ValueError(f"{label} requires a nonempty, single-line string")
    return value


def load(path):
    counts = [0]
    data = clean(json.loads(path.read_text(encoding="utf-8")), counts)
    meta = data["metadata"]
    for key in ("title", "id", "version", "classification"):
        nonempty(meta[key], key)
    for key in ROLES:
        meta[key] = nonempty(meta.get(key) or "Not provided", key)
    if meta["status"] not in STATUSES:
        raise ValueError("Unsupported document status")
    for key in ("created", "updated"):
        date.fromisoformat(meta[key])
    if meta["updated"] < meta["created"]:
        raise ValueError("Updated date predates creation")
    if meta["status"] == "Approved" and meta["approver"] == "Not provided":
        raise ValueError("Approved status requires a supplied approver")
    meta.setdefault("timezone", "Asia/Kuala_Lumpur")
    ZoneInfo(meta["timezone"])
    if type(data["sample"]) is not bool or type(data.get("page_total", False)) is not bool:
        raise ValueError("Sample and page_total flags must be boolean")

    targets = {}
    evidence = {}
    numbers = []
    headings = []
    captions = {"figure": [], "table": []}
    appendices = []
    warnings = []
    seen = set()

    def anchor(key, label):
        if not isinstance(key, str) or not ID.fullmatch(key) or key in targets:
            raise ValueError(f"Invalid or duplicate anchor: {key!r}")
        targets[key] = label

    for key, label in (
        ("cover", meta["title"]), ("contents", "Contents"),
        ("control", "Document control"), ("figures", "List of figures"),
        ("tables", "List of tables"), ("appendices", "Appendix index"),
        ("references", "References"), ("abbreviations", "Abbreviations"),
        ("glossary", "Glossary"), ("subject-index", "Subject index"),
    ):
        anchor(key, label)
    for i, item in enumerate(data.get("evidence", []), 1):
        key = item["id"]
        item["_number"] = i
        anchor(key, f"[{i}]")
        for field in ("title", "source", "locator"):
            nonempty(item[field], f"{key}.{field}")
        if datetime.fromisoformat(item["timestamp"]).utcoffset() is None:
            raise ValueError(f"{key} timestamp requires a timezone offset")
        evidence[key] = item
    for approval in data.get("approvals", []):
        for key in ("role", "name", "decision", "record"):
            nonempty(approval[key], f"Approval {key}")
        date.fromisoformat(approval["date"])
    for row in data.get("revisions", []):
        if len(row) != 3 or any(not isinstance(cell, str) or not cell.strip() for cell in row):
            raise ValueError("Revision rows require version, date and summary")
        date.fromisoformat(row[1])
    if not data.get("revisions"):
        warnings.append("Revision history is missing")
    for term_list in ("glossary", "abbreviations"):
        terms = set()
        for row in data.get(term_list, []):
            term, meaning = row
            key = nonempty(term, term_list).casefold()
            nonempty(meaning, term_list)
            if key in terms:
                raise ValueError(f"Duplicate term in {term_list}")
            terms.add(key)
    if not data["sections"]:
        raise ValueError("Provide at least one report section")
    in_appendix = False
    for section in data["sections"]:
        depth = section.get("level", 1)
        if type(depth) is not int or not 1 <= depth <= min(4, len(numbers) + 1):
            raise ValueError(f"Invalid heading depth for {section['id']}")
        title = nonempty(section["title"], "Section title")
        if section.get("appendix"):
            if depth != 1:
                raise ValueError("Appendices must start at level 1")
            in_appendix = True
            prefix = f"Appendix {len(appendices) + 1}"
        elif depth == 1:
            in_appendix = False
        if len(numbers) < depth:
            numbers.append(1)
        else:
            numbers = numbers[:depth]
            numbers[-1] += 1
        if in_appendix and depth > 1:
            prefix = f"Appendix {len(appendices)}." + ".".join(map(str, numbers[1:]))
        elif not in_appendix:
            prefix = ".".join(map(str, numbers))
        label = f"{prefix}  {title}"
        anchor(section["id"], label)
        headings.append((depth, section["id"], label))
        if section.get("appendix"):
            appendices.append((section["id"], label))
        for block in section["blocks"]:
            kind = block["type"]
            if kind in ("paragraph", "finding"):
                body = nonempty(block["text"], kind)
                if body in seen:
                    warnings.append(f"Repeated content in {section['id']}")
                seen.add(body)
                if kind == "finding":
                    state = block["state"]
                    refs = block.get("evidence", [])
                    if state not in TYPES or not isinstance(refs, list) or set(refs) - evidence.keys():
                        raise ValueError(f"Invalid finding state or evidence in {section['id']}")
                    if state == "verified" and not refs:
                        raise ValueError(f"Verified finding requires evidence in {section['id']}")
                    if state == "unverified":
                        warnings.append(f"Unverified finding in {section['id']}")
            elif kind in captions:
                entries = captions[kind]
                caption = nonempty(block["caption"], "Caption")
                block["_number"] = len(entries) + 1
                label = f"{kind.title()} {block['_number']}. {caption}"
                anchor(block["id"], label)
                entries.append((block["id"], label))
                if kind == "table":
                    cols = block["columns"]
                    if not cols or not block["rows"] or any(len(row) != len(cols) for row in block["rows"]):
                        raise ValueError(f"Invalid table shape for {block['id']}")
                    for cell in iter_strings([cols, block["rows"]]):
                        nonempty(cell, "Table cell")
                    if any(not isinstance(cell, str) for row in [cols, *block["rows"]] for cell in row):
                        raise ValueError("Table cells must be strings")
                else:
                    nonempty(block["alt"], "Figure alternative text")
                    asset = Path(block["file"])
                    if asset.is_absolute() or ".." in asset.parts or asset.suffix.lower() not in (".png", ".jpg", ".jpeg"):
                        raise ValueError(f"Figure must be a local PNG or JPEG: {block['id']}")
                    resolved = (path.parent / asset).resolve()
                    if not resolved.is_relative_to(path.parent.resolve()) or not resolved.is_file():
                        raise ValueError(f"Missing or out-of-scope figure asset: {block['id']}")
                    block["_resolved"] = resolved
            else:
                raise ValueError(f"Unsupported block type: {kind}")

    lists = {"figures": captions["figure"], "tables": captions["table"], "appendices": appendices}
    for key, entries in lists.items():
        if not entries:
            del targets[key]
    for key in ("abbreviations", "glossary", "subject-index"):
        source_key = "index" if key == "subject-index" else key
        if not data.get(source_key):
            del targets[key]
    if not evidence:
        del targets["references"]
    terms = set()
    for row in data.get("index", []):
        term = nonempty(row["term"], "Index term").casefold()
        if term in terms or not row["targets"] or len(set(row["targets"])) != len(row["targets"]):
            raise ValueError("Index terms must be unique and have distinct targets")
        terms.add(term)
        missing = set(row["targets"]) - {key for _, key, _ in headings} - {
            key for entries in captions.values() for key, _ in entries
        }
        if missing:
            raise ValueError(f"Unknown index target: {sorted(missing)}")
    for value in iter_strings(data):
        for _, target in LINK.findall(value):
            if target not in targets:
                raise ValueError(f"Unknown cross-reference: {target}")
    data["_targets"] = targets
    data["_headings"] = headings
    data["_lists"] = lists
    data["_warnings"] = warnings
    data["_redactions"] = counts[0]
    return data


def finding_text(data, block):
    # Use compact identifiers as link labels to keep inline Markdown unambiguous.
    refs = " ".join(f"[{data['_targets'][key][1:-1]}](#{key})" for key in block.get("evidence", []))
    return f"{block['state'].title()}. {block['text']}" + (f" Evidence {refs}." if refs else "")


def identity(meta, sample):
    return f"{meta['id']}  |  Rev {meta['version']}  |  {meta['classification']}" + (
        "  |  SYNTHETIC SAMPLE" if sample else ""
    )


def control_rows(meta):
    return [(key.replace("_", " ").title(), meta[key]) for key in (
        "id", "project", "organization", "author", "reviewer", "approver",
        "version", "status", "classification", "created", "updated", "timezone",
    )]


def reference_text(item):
    return f"[{item['_number']}] {item['title']} • {item['source']} • {item['locator']} • {item['timestamp']}"


def sorted_index(data):
    return sorted(data.get("index", []), key=lambda entry: entry["term"].casefold())
