import argparse
import os
from termbase_parser import parse_termbase
from checker import check_terminology
from report import generate_markdown_report


def main():
    parser = argparse.ArgumentParser(description="ローカライズ術語一貫性チェッカー")
    parser.add_argument("--termbase", default="sample_data/termbase.csv", help="術語表CSVのパス")
    parser.add_argument("--target", default="sample_data/target_text.txt", help="チェック対象テキストのパス")
    parser.add_argument("--output", default="output/report.md", help="レポート出力先")
    args = parser.parse_args()

    with open(args.target, "r", encoding="utf-8") as f:
        target_text = f.read()

    terms = parse_termbase(args.termbase)
    print(f"術語 {len(terms)} 件を読み込みました")

    print("チェック中...")
    results = check_terminology(terms, target_text)

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    generate_markdown_report(results, args.output)


if __name__ == "__main__":
    main()
