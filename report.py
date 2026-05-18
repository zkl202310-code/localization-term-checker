from datetime import datetime


def generate_markdown_report(results: dict, output_path: str) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    inconsistencies = results.get("inconsistencies", [])
    consistent = results.get("consistent_terms", [])
    not_found = results.get("not_found_terms", [])
    summary = results.get("summary", "")

    lines = [
        "# 術語一貫性チェックレポート",
        f"生成日時: {now}",
        "",
        "---",
        "",
        "## サマリー",
        summary,
        "",
        f"## 不整合 — {len(inconsistencies)} 件",
        "",
    ]

    if inconsistencies:
        for i, issue in enumerate(inconsistencies, 1):
            variants = "、".join(issue.get("found_variants", []))
            lines_nums = issue.get("line_numbers", [])
            lines.extend([
                f"### [{i}] `{issue['source_cn']}` → 承認済み: `{issue['approved_jp']}`",
                f"- **発見された別表現**: {variants}",
                f"- **該当行**: {lines_nums}",
                f"- **修正提案**: {issue.get('recommendation', '')}",
                "",
            ])
    else:
        lines.append("不整合は検出されませんでした。\n")

    if consistent:
        lines += ["## 整合性 OK", ", ".join(f"`{t}`" for t in consistent), ""]

    if not_found:
        lines += ["## テキスト中に未出現", ", ".join(f"`{t}`" for t in not_found), ""]

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"レポート生成完了 → {output_path}")
