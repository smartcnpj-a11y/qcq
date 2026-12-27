import json
import re
import sys
from pathlib import Path


def parse_amount(raw: str) -> float:
    return float(raw.replace(".", "").replace(",", "."))


def parse_markdown(md_text: str) -> list[dict]:
    lines = md_text.splitlines()
    area_num = 0
    area_name = ""
    items: list[dict] = []
    current: dict | None = None
    in_code = False

    for line in lines:
        area_match = re.match(r"^##\s+(\d+)\.\s+(.+)$", line)
        if area_match:
            area_num = int(area_match.group(1))
            area_name = f"{area_match.group(1)}. {area_match.group(2).strip()}"
            continue

        op_match = re.match(r"^####\s+(\d+\.\d+)\s+(.+)$", line)
        if op_match:
            if current and current["entries"]:
                items.append(current)
            current = {
                "areaNum": area_num,
                "area": area_name or "Geral",
                "code": op_match.group(1),
                "title": op_match.group(2).strip(),
                "note": "",
                "basis": "",
                "entries": [],
            }
            in_code = False
            continue

        if current is None:
            continue

        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue

        if in_code:
            entry_match = re.match(r"^([DC])\s+(.+?)\s+([\d.]+,\d{2})$", stripped)
            if entry_match:
                current["entries"].append(
                    {
                        "side": entry_match.group(1),
                        "account": entry_match.group(2).strip(),
                        "amount": parse_amount(entry_match.group(3)),
                    }
                )
        elif stripped.startswith(">"):
            note_txt = re.sub(r"^>\s*", "", stripped)
            current["note"] = f"{current['note']} {note_txt}".strip()
        elif "Base:" in stripped:
            current["basis"] = stripped.strip("*")

    if current and current["entries"]:
        items.append(current)

    return items


def main() -> None:
    md_path = Path(sys.argv[1] if len(sys.argv) > 1 else "Lancamentos_Contabeis_Completo.md")
    out_path = Path(sys.argv[2] if len(sys.argv) > 2 else "lancamentos.json")

    if not md_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {md_path}")

    items = parse_markdown(md_path.read_text(encoding="utf-8"))
    out_path.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

    # Conferência D = C por operação
    imbalanced = []
    for it in items:
        d_sum = round(sum(e["amount"] for e in it["entries"] if e["side"] == "D"), 2)
        c_sum = round(sum(e["amount"] for e in it["entries"] if e["side"] == "C"), 2)
        if abs(d_sum - c_sum) > 0.05:
            imbalanced.append((it["code"], d_sum, c_sum))

    print(f"Gerado {out_path} com {len(items)} operações.")
    if imbalanced:
        print(f"Atenção: {len(imbalanced)} operações com D != C (ex.: {imbalanced[:5]})")


if __name__ == "__main__":
    main()
