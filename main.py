import argparse
import os
from termbase_parser import parse_termbase
from checker import check_terminology
from report import generate_markdown_report


def main():
    parser = argparse.ArgumentParser(description="LLM-based localization terminology consistency checker")
    parser.add_argument("--termbase", default="sample_data/termbase.csv", help="path to termbase CSV file")
    parser.add_argument("--target", default="sample_data/target_text.txt", help="path to target translation text file")
    parser.add_argument("--output", default="output/report.md", help="output path for the report")
    args = parser.parse_args()

    with open(args.target, "r", encoding="utf-8") as f:
        target_text = f.read()

    terms = parse_termbase(args.termbase)
    print(f"已读取 {len(terms)} 条术语")

    print("检测中...")
    results = check_terminology(terms, target_text)

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    generate_markdown_report(results, args.output)


if __name__ == "__main__":
    main()
