import json
from termbase_parser import Term
from llm_client import call_llm

SYSTEM_PROMPT = (
    "あなたはローカライズQAの専門家です。"
    "与えられた用語集と翻訳テキストを分析し、用語の不整合を特定してください。"
    "必ず指定されたJSON形式のみで回答し、説明文は不要です。"
)


def _build_prompt(terms: list[Term], target_text: str) -> str:
    numbered_lines = "\n".join(
        f"{i+1}: {line}" for i, line in enumerate(target_text.splitlines())
    )
    termbase_str = "\n".join(
        f"- 中文: {t.source_cn} → 承認済み日本語: {t.approved_jp}"
        for t in terms
    )
    return f"""以下の承認済み用語集を使って、翻訳テキストの用語不整合を検出してください。

【承認済み用語集】
{termbase_str}

【チェック対象テキスト（行番号付き）】
{numbered_lines}

チェック内容：
1. 承認済みの日本語訳と異なる表現が使われていないか
2. 同じ概念が複数の表現で混在していないか

以下のJSON形式のみで回答してください。余分なテキストは一切不要です：
{{
  "inconsistencies": [
    {{
      "source_cn": "中文原文の用語",
      "approved_jp": "承認済み日本語訳",
      "found_variants": ["テキスト中で見つかった承認外の表現（承認済みと異なるものだけ）"],
      "line_numbers": [該当する行番号の整数],
      "recommendation": "修正提案（日本語）"
    }}
  ],
  "consistent_terms": ["承認済み表現がそのまま正しく使われていた用語の approved_jp 値のリスト"],
  "not_found_terms": ["テキスト中に承認済み表現も別表現も一切出現しなかった用語の source_cn 値のリスト"],
  "summary": "検出結果の全体サマリー（日本語・1〜2文）"
}}"""


def _parse_json_response(raw: str) -> dict:
    if "```json" in raw:
        raw = raw.split("```json")[1].split("```")[0].strip()
    elif "```" in raw:
        raw = raw.split("```")[1].split("```")[0].strip()
    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(
            f"LLMのレスポンスをJSONとして解析できませんでした。\n"
            f"エラー: {e}\n"
            f"レスポンス内容:\n{raw[:500]}"
        ) from e


def check_terminology(terms: list[Term], target_text: str) -> dict:
    prompt = _build_prompt(terms, target_text)
    raw_response = call_llm(prompt, SYSTEM_PROMPT)
    return _parse_json_response(raw_response)
